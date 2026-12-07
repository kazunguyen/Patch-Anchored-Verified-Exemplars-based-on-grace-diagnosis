#!/usr/bin/env python3
"""Risk-Signature Hybrid CPU Retriever for Calibrated Abstract-Rule RAG.

Combines lightweight static C/C++ risk-mechanism triggers S_mech(x, c) with
train-whitened CodeT5 prototype cosine similarity S_sem(x, c), plus an
abstention gate when no structural risk trigger matches.
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

COMMENT_RE = re.compile(r'//[^\n]*|/\*.*?\*/', re.S)
STRING_RE = re.compile(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'')

SIGNAL_PATTERNS: Dict[str, re.Pattern[str]] = {
    "array_index": re.compile(r'\[[^\]]+\]'),
    "ptr_arith": re.compile(r'[A-Za-z_]\w*\s*(?:\+=|-=|\+\+|--|\+[^;,\n]*\*)'),
    "loop_stmt": re.compile(r'\b(?:for|while)\s*\('),
    "boundary_cmp": re.compile(r'<=|>=|(?:\bsize\b|\blen\b|\blength\b|\bcount\b|\bmax\b|\boffset\b|\bindex\b)'),
    "alloc_call": re.compile(r'\b(?:m|c|re|av_|g_|k|v|qemu_)?(?:malloc|calloc|realloc|alloc|strdup|strndup)\w*\s*\('),
    "int_arith_or_shift": re.compile(r'(?:<<|>>|\*|\b(?:size_t|uint\d+_t|int\d+_t|unsigned|long|int64_t|uint64_t|guint\d*|gint\d*)\b)'),
    "copy_or_mem_op": re.compile(r'\b(?:memcpy|memmove|memset|strcpy|strncpy|strcat|strncat|strlcpy|pstrcpy|av_strlcpy|snprintf|vsnprintf|sprintf|sscanf|bcopy|copy_from_user|copy_to_user)\s*\('),
    "free_or_unref": re.compile(r'\b(?:free|g_free|av_free|av_freep|av_frame_free|av_frame_unref|av_packet_unref|kfree|vfree|qemu_free|jas_free|curl_free|xmlFree|OPENSSL_free|BIO_free|EVP_CIPHER_CTX_free|object_unref|put_)\w*\s*\('),
    "ptr_deref": re.compile(r'->|\*\s*[A-Za-z_]\w*'),
    "div_or_mod": re.compile(r'(?<![/\*])/(?![/\*])|%'),
    "format_or_sink": re.compile(r'\b(?:printf|fprintf|sprintf|snprintf|vsnprintf|vsprintf|syslog|system|popen|exec[lv][pe]?|mysql_query|sqlite3_exec)\s*\('),
    "error_return_path": re.compile(r'\bgoto\s+[A-Za-z_]\w*|\breturn\s+(?:-|NULL\b|AVERROR|ERR_|ENOMEM|EINVAL|EPERM)'),
    "local_decl": re.compile(r'\b(?:struct|int|char|uint\d+_t|int\d+_t|size_t|long|short|bool|guint\d*|gint\d*)\s+[A-Za-z_]\w*(?:\s*\[[^\]]+\])?\s*;'),
    "auth_path_perm": re.compile(r'\b(?:auth\w*|perm\w*|privilege\w*|uid|gid|pid|chroot|symlink|realpath|nofollow|login|password|token|acl|owner|capability)\b', re.I),
    "lock_concurrency": re.compile(r'\b(?:mutex|lock|unlock|spin_lock|spin_unlock|pthread_mutex|atomic_|rcu_|rwlock|cond_wait)\w*', re.I),
    "stream_offset_loop": re.compile(r'\b(?:offset|pos|remaining|bytes_left|avail|cursor|skip|advance|read_bytes|tvb_reported_length|bytestream)\b'),
}


def strip_comments_and_strings(code: str) -> str:
    no_comments = COMMENT_RE.sub(" ", code)
    return STRING_RE.sub('""', no_comments)


def extract_signals(code: str) -> Dict[str, bool]:
    cleaned = strip_comments_and_strings(code)
    return {name: bool(pat.search(cleaned)) for name, pat in SIGNAL_PATTERNS.items()}


def compute_whitening(X: np.ndarray, dim: int = 256) -> Tuple[np.ndarray, np.ndarray]:
    mu = X.mean(axis=0, keepdims=True)
    Xc = X - mu
    cov = np.cov(Xc, rowvar=False)
    eigvals, eigvecs = np.linalg.eigh(cov)
    idx = np.argsort(eigvals)[::-1][:dim]
    vals = np.maximum(eigvals[idx], 1e-8)
    W = eigvecs[:, idx] / np.sqrt(vals)
    return mu, W


def l2_norm(X: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(X, axis=1, keepdims=True)
    return X / np.maximum(norms, 1e-12)


class RuleRetriever:
    def __init__(
        self,
        rule_bank: Dict[str, Any],
        train_id_to_vec: Dict[str, np.ndarray],
        alpha: float = 0.60,
        tau_match: float = 0.35,
    ):
        self.rules: List[Dict[str, Any]] = list(rule_bank["rules"])
        self.alpha = float(alpha)
        self.tau_match = float(tau_match)

        self.rule_source_vecs: List[Tuple[List[str], np.ndarray]] = []
        for card in self.rules:
            src_ids = [str(x) for x in card["source_pair_ids"]]
            vecs = []
            kept_ids = []
            for vid in src_ids:
                if vid in train_id_to_vec:
                    vecs.append(train_id_to_vec[vid])
                    kept_ids.append(vid)
            mat = np.stack(vecs, axis=0) if vecs else np.zeros((1, 256), dtype=np.float32)
            self.rule_source_vecs.append((kept_ids, mat))

    def score_mechanism(self, signals: Dict[str, bool], card: Dict[str, Any]) -> float:
        req = card.get("required_signals") or []
        if any(not signals.get(r, False) for r in req):
            return 0.0
        triggers: Dict[str, float] = card["structural_triggers"]
        total_w = sum(float(w) for w in triggers.values())
        if total_w <= 0:
            return 0.0
        hit_w = sum(float(w) for sig, w in triggers.items() if signals.get(sig, False))
        return hit_w / total_w

    def score_semantic(
        self,
        query_vec: np.ndarray,
        rule_idx: int,
        exclude_vid: Optional[str] = None,
    ) -> float:
        src_ids, mat = self.rule_source_vecs[rule_idx]
        if exclude_vid is not None and exclude_vid in src_ids:
            keep_mask = [i for i, vid in enumerate(src_ids) if vid != exclude_vid]
            if not keep_mask:
                return 0.0
            mat = mat[keep_mask]
        sims = mat @ query_vec
        # Top-3 max mean cosine clipped to [0, 1] for stability
        k = min(3, len(sims))
        top_sims = np.sort(sims)[-k:]
        return float(np.clip(top_sims.mean(), 0.0, 1.0))

    def retrieve(
        self,
        code: str,
        query_vec: np.ndarray,
        exclude_vid: Optional[str] = None,
    ) -> Dict[str, Any]:
        signals = extract_signals(code)
        ranked: List[Tuple[float, float, float, Dict[str, Any]]] = []
        for idx, card in enumerate(self.rules):
            s_mech = self.score_mechanism(signals, card)
            s_sem = self.score_semantic(query_vec, idx, exclude_vid=exclude_vid)
            if s_mech <= 0.0:
                total = 0.0
            else:
                total = self.alpha * s_mech + (1.0 - self.alpha) * s_sem
            ranked.append((total, s_mech, s_sem, card))

        ranked.sort(key=lambda x: x[0], reverse=True)
        best_total, best_mech, best_sem, best_card = ranked[0]
        abstain = (best_mech <= 0.0) or (best_total < self.tau_match)
        return {
            "abstain": abstain,
            "rule": None if abstain else best_card,
            "best_rule_id": best_card["rule_id"],
            "best_vuln_category": best_card["vuln_category"],
            "score_total": float(best_total),
            "score_mech": float(best_mech),
            "score_sem": float(best_sem),
            "top3_categories": [c["vuln_category"] for _, _, _, c in ranked[:3]],
            "top3_rule_ids": [c["rule_id"] for _, _, _, c in ranked[:3]],
        }
