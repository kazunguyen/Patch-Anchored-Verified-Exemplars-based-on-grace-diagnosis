#!/usr/bin/env python3
"""Distill dataset-separate Abstract Security-Pattern / Rule Banks from clean train pairs.

Strict discipline:
- Devign rule bank is distilled SOLELY from clean_devign_pairs.jsonl (train).
- ReVeal rule bank is distilled SOLELY from clean_reveal_pairs.jsonl (train).
- Zero project-specific identifiers or function names in rule text or abstract_diff.
- Every rendered card stays strictly under 180 tokens.
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List

os.environ["HF_HUB_OFFLINE"] = "1"

REPO = Path(__file__).resolve().parents[3]
CALRAG = REPO / "GRACE_CalibratedRAG"
RULE_DIR = Path(__file__).resolve().parents[1]
OUT_DIR = RULE_DIR / "output"

sys.path.insert(0, str(REPO / "GRACE/shared/diagnostic_kit/src"))
from grace_diag.token_budget import TokenCounter  # noqa: E402

TOKENIZER_REPO = "Qwen/Qwen3-Coder-30B-A3B-Instruct"
TOKENIZER_REV = "b2cff646eb4bb1d68355c01b18ae02e7cf42d120"

FORBIDDEN_PROJ_TOKENS = re.compile(
    r'\b(?:qemu|ffmpeg|libav\w*|avcodec|avformat|tvb_\w*|proto_\w*|wireshark|'
    r'jasper|jas_\w*|curlx_\w*|splfileobject|rfc822|openssl|ossl_\w*|'
    r'nvd\w*|virtio\w*|slirp\w*|tcg_\w*|hevc\w*|h264\w*)\b',
    re.I,
)

# 20 canonical mechanism rule templates mapped to the 14 CWE categories.
# Sub-patterns split large CWE categories by structural mechanism so each card
# aligns cleanly with static C/C++ triggers and anonymized C contrast diffs.
CARD_TEMPLATES: List[Dict[str, Any]] = [
    {
        "sub_id": "bounds_array_index",
        "vuln_category": "bounds_check",
        "cwe_id": "CWE-125/787",
        "pattern_title": "Unchecked Array or Buffer Index Bounds",
        "risk_trigger": "Indexing an array or pointer buffer using a caller- or input-derived index/offset variable.",
        "vulnerable_condition": "The index or offset is used to read or write memory without verifying both lower bound (>= 0) and upper bound (< capacity).",
        "safe_guard": "Validate index >= 0 && index < capacity (or remaining >= need) before any array or pointer indexing.",
        "abstract_diff": (
            "- val = buf[idx];\n"
            "+ if (idx < 0 || idx >= buf_len) return ERR_BOUNDS;\n"
            "+ val = buf[idx];"
        ),
        "structural_triggers": {"array_index": 2.0, "boundary_cmp": 1.5, "ptr_arith": 1.0},
        "required_signals": ["array_index"],
        "keywords": ("index", "array", "table", "slot", "element", "offset", "subscripts", "oob", "out-of-bounds"),
    },
    {
        "sub_id": "bounds_remaining_length",
        "vuln_category": "bounds_check",
        "cwe_id": "CWE-125/787",
        "pattern_title": "Packet or Stream Remaining-Length Bounds Check",
        "risk_trigger": "Parsing sequential fields from a byte stream or buffer while advancing a cursor/offset.",
        "vulnerable_condition": "Bytes are read or skipped without checking that remaining_bytes >= required_size after advancing the cursor.",
        "safe_guard": "Check remaining >= field_len before reading and subtract consumed header bytes from remaining length.",
        "abstract_diff": (
            "- ptr += hdr_len;\n"
            "- parse_payload(ptr, total_len);\n"
            "+ if (total_len < hdr_len) return ERR_TRUNC;\n"
            "+ parse_payload(ptr + hdr_len, total_len - hdr_len);"
        ),
        "structural_triggers": {"stream_offset_loop": 2.0, "ptr_arith": 1.5, "boundary_cmp": 1.5},
        "required_signals": [],
        "keywords": ("packet", "stream", "remaining", "header", "payload", "slice", "chunk", "parse", "bytes_left", "length"),
    },
    {
        "sub_id": "off_by_one_cmp",
        "vuln_category": "off_by_one_boundary",
        "cwe_id": "CWE-193",
        "pattern_title": "Off-by-One Boundary Comparison or Loop Limit",
        "risk_trigger": "Comparing an index, length, or loop counter with >=, <=, > or < against a buffer/array limit.",
        "vulnerable_condition": "Using > instead of >= (or <= instead of <) allows access at index == capacity or writes 1 byte past end.",
        "safe_guard": "Use strict exclusive upper bound (< capacity / >= capacity reject) and account for NUL terminator or +1 stride.",
        "abstract_diff": (
            "- if (idx > MAX_LEN) return ERR;\n"
            "+ if (idx >= MAX_LEN) return ERR;\n"
            "  arr[idx] = val;"
        ),
        "structural_triggers": {"boundary_cmp": 2.0, "array_index": 1.5, "loop_stmt": 1.0},
        "required_signals": ["boundary_cmp"],
        "keywords": (),
    },
    {
        "sub_id": "buffer_unsafe_copy",
        "vuln_category": "buffer_size_or_unsafe_copy",
        "cwe_id": "CWE-119/120/131",
        "pattern_title": "Unbounded String or Memory Copy into Fixed Buffer",
        "risk_trigger": "Calling strcpy, strcat, sprintf, strncpy, memcpy, or writing into a fixed-size destination buffer.",
        "vulnerable_condition": "Copy length comes from source length or unvalidated input instead of destination capacity, or strncpy lacks NUL termination.",
        "safe_guard": "Replace unbounded copy with bounded copy using sizeof(dst) - 1, verify src_len < dst_cap, and enforce NUL termination.",
        "abstract_diff": (
            "- strcpy(dst, src);\n"
            "+ if (strlen(src) >= sizeof(dst)) return ERR;\n"
            "+ memcpy(dst, src, strlen(src) + 1);"
        ),
        "structural_triggers": {"copy_or_mem_op": 2.5, "array_index": 1.0, "boundary_cmp": 1.0},
        "required_signals": ["copy_or_mem_op"],
        "keywords": (),
    },
    {
        "sub_id": "null_ptr_deref",
        "vuln_category": "null_pointer_dereference",
        "cwe_id": "CWE-476",
        "pattern_title": "Missing NULL Pointer Check Before Dereference",
        "risk_trigger": "Pointer returned by lookup, allocation, or optional struct field is dereferenced via -> or *ptr.",
        "vulnerable_condition": "The pointer can be NULL on failure or missing-resource paths and is dereferenced before checking.",
        "safe_guard": "Check if (!ptr) return error immediately after retrieval/allocation and before any member access.",
        "abstract_diff": (
            "  obj = lookup_entry(id);\n"
            "+ if (!obj) return ERR_NOT_FOUND;\n"
            "  return obj->state;"
        ),
        "structural_triggers": {"ptr_deref": 2.0, "error_return_path": 1.0},
        "required_signals": ["ptr_deref"],
        "keywords": (),
    },
    {
        "sub_id": "int_overflow_alloc",
        "vuln_category": "integer_overflow_signedness",
        "cwe_id": "CWE-190/195/681",
        "pattern_title": "Integer Overflow in Size or Allocation Arithmetic",
        "risk_trigger": "Multiplying, adding, or shifting integer sizes before allocation or bounds checks.",
        "vulnerable_condition": "Arithmetic wraps around in 32-bit/signed type, yielding a small allocation followed by a large copy.",
        "safe_guard": "Check count > SIZE_MAX / elem_size or widen to size_t/uint64_t before arithmetic.",
        "abstract_diff": (
            "- buf = malloc(cnt * sz);\n"
            "+ if (cnt > SIZE_MAX / sz) return NULL;\n"
            "+ buf = malloc(cnt * sz);"
        ),
        "structural_triggers": {"int_arith_or_shift": 2.0, "alloc_call": 1.5, "boundary_cmp": 1.0},
        "required_signals": ["int_arith_or_shift"],
        "keywords": ("alloc", "malloc", "overflow", "multiply", "wrap", "width", "size_t", "uint"),
    },
    {
        "sub_id": "int_signedness_conv",
        "vuln_category": "integer_overflow_signedness",
        "cwe_id": "CWE-190/195/681",
        "pattern_title": "Negative Signed Integer Bypassing Unsigned Bounds Check",
        "risk_trigger": "Signed integer (int, int32_t) representing length, offset, or count is compared only against an upper bound or cast to unsigned.",
        "vulnerable_condition": "A negative signed value passes len < max_len or turns into a huge size_t when cast to unsigned.",
        "safe_guard": "Check len < 0 explicitly before comparison or cast, and use unsigned/64-bit types consistently for sizes.",
        "abstract_diff": (
            "- if (len > buf_size) return ERR;\n"
            "+ if (len < 0 || (size_t)len > buf_size) return ERR;"
        ),
        "structural_triggers": {"int_arith_or_shift": 1.5, "boundary_cmp": 1.5, "ptr_arith": 1.0},
        "required_signals": ["int_arith_or_shift"],
        "keywords": ("signed", "negative", "cast", "shift", "int64", "clamp", "underflow"),
    },
    {
        "sub_id": "uaf_clear_after_free",
        "vuln_category": "use_after_free_double_free",
        "cwe_id": "CWE-416/415",
        "pattern_title": "Dangling Pointer Use-After-Free or Double-Free",
        "risk_trigger": "Freeing or unreferencing a heap object/pointer inside error handling, cleanup, or reinitialization paths.",
        "vulnerable_condition": "Pointer remains non-NULL or still linked in a list/struct after free, allowing later dereference or a second free.",
        "safe_guard": "Set ptr = NULL immediately after free, detach from container before freeing, or transfer ownership cleanly.",
        "abstract_diff": (
            "  free(ctx->buf);\n"
            "+ ctx->buf = NULL;"
        ),
        "structural_triggers": {"free_or_unref": 2.5, "ptr_deref": 1.0, "error_return_path": 1.0},
        "required_signals": ["free_or_unref"],
        "keywords": (),
    },
    {
        "sub_id": "mem_leak_error_path",
        "vuln_category": "memory_resource_leak",
        "cwe_id": "CWE-401/772",
        "pattern_title": "Memory or Resource Leak on Early Return / Error Path",
        "risk_trigger": "Function allocates memory, opens a handle, or acquires a reference, then has early return or loop-continue exits.",
        "vulnerable_condition": "An error branch or overwrite path returns without freeing the previously allocated object or resource.",
        "safe_guard": "Release all local/temporary allocations on every error return (e.g., via unified goto cleanup) and before overwriting pointers.",
        "abstract_diff": (
            "  tmp = alloc_item();\n"
            "  if (!init_item(tmp)) {\n"
            "+     free(tmp);\n"
            "      return ERR;\n"
            "  }"
        ),
        "structural_triggers": {"free_or_unref": 1.5, "alloc_call": 1.5, "error_return_path": 1.5},
        "required_signals": [],
        "keywords": (),
    },
    {
        "sub_id": "uninit_stack_or_struct",
        "vuln_category": "uninitialized_memory",
        "cwe_id": "CWE-457/908",
        "pattern_title": "Uninitialized Stack Variable or Struct Padding Disclosure",
        "risk_trigger": "Declaring local structs, arrays, or output scalars on stack before conditional branches or copying to user/caller.",
        "vulnerable_condition": "Some fields or branches leave stack memory uninitialized before being read or copied out.",
        "safe_guard": "Zero-initialize struct/buffer with = {0} or memset(..., 0, sizeof(...)) at declaration or after allocation.",
        "abstract_diff": (
            "- struct info out;\n"
            "+ struct info out = {0};\n"
            "  copy_to_caller(&out);"
        ),
        "structural_triggers": {"local_decl": 2.0, "copy_or_mem_op": 1.0},
        "required_signals": ["local_decl"],
        "keywords": (),
    },
    {
        "sub_id": "infinite_loop_no_progress",
        "vuln_category": "infinite_loop_resource_exhaustion",
        "cwe_id": "CWE-835/400",
        "pattern_title": "Infinite Loop or Unbounded Resource Exhaustion on Zero Progress",
        "risk_trigger": "While/for loop advancing an offset/cursor or allocating/iterating based on untrusted count/timeout.",
        "vulnerable_condition": "Loop step can become zero/negative or iteration count is uncapped, causing non-termination or DoS.",
        "safe_guard": "Enforce strict forward progress (saved_pos != pos) and cap iteration counts/timeouts to safe maximums.",
        "abstract_diff": (
            "  while (pos < len) {\n"
            "+     size_t prev = pos;\n"
            "      pos = step(buf, pos);\n"
            "+     if (pos <= prev) break;\n"
            "  }"
        ),
        "structural_triggers": {"loop_stmt": 2.0, "stream_offset_loop": 1.5, "boundary_cmp": 1.0},
        "required_signals": ["loop_stmt"],
        "keywords": (),
    },
    {
        "sub_id": "error_return_ignored",
        "vuln_category": "error_return_check",
        "cwe_id": "CWE-252/703",
        "pattern_title": "Unchecked Return Status of Critical Call or Allocation",
        "risk_trigger": "Calling a fallible helper, parser, allocator, or I/O primitive and continuing execution.",
        "vulnerable_condition": "Return code (< 0, false, NULL) is ignored, letting subsequent code operate on invalid or uninitialized state.",
        "safe_guard": "Capture the return status and abort/clean up immediately whenever the call indicates failure.",
        "abstract_diff": (
            "- setup_buffer(ctx);\n"
            "+ if (setup_buffer(ctx) < 0) return ERR_FAIL;\n"
            "  process_buffer(ctx);"
        ),
        "structural_triggers": {"error_return_path": 2.0, "alloc_call": 1.0, "ptr_deref": 1.0},
        "required_signals": [],
        "keywords": (),
    },
    {
        "sub_id": "input_div_zero_or_range",
        "vuln_category": "input_or_type_validation",
        "cwe_id": "CWE-20/843",
        "pattern_title": "Missing Zero/Range/Domain Validation on Input Parameters",
        "risk_trigger": "Using external/header parameters directly in division (/ or %), switch/type dispatch, or format dimensions.",
        "vulnerable_condition": "Zero divisor, invalid enum/type tag, or out-of-domain parameter triggers crash, division by zero, or type confusion.",
        "safe_guard": "Reject zero divisors and invalid enum/range/type combinations at function entry before computation.",
        "abstract_diff": (
            "+ if (denom == 0 || fmt_type >= FMT_MAX) return ERR_INVAL;\n"
            "  ratio = total / denom;"
        ),
        "structural_triggers": {"div_or_mod": 1.8, "boundary_cmp": 1.5, "int_arith_or_shift": 1.0},
        "required_signals": [],
        "keywords": ("zero", "div", "type", "enum", "format", "tag", "invalid", "parameter", "range"),
    },
    {
        "sub_id": "input_state_validation",
        "vuln_category": "input_or_type_validation",
        "cwe_id": "CWE-20/843",
        "pattern_title": "Missing State or Protocol Precondition Validation",
        "risk_trigger": "Processing protocol messages, state transitions, or nested containers without validating state invariants.",
        "vulnerable_condition": "Malformed state, mismatched header/tag, or missing precondition allows invalid state transition or memory corruption.",
        "safe_guard": "Assert or return error when required object state, tag, or protocol invariant does not hold.",
        "abstract_diff": (
            "+ if (!ctx->initialized || msg->kind != EXPECTED_KIND)\n"
            "+     return ERR_STATE;\n"
            "  handle_msg(ctx, msg);"
        ),
        "structural_triggers": {"ptr_deref": 1.5, "error_return_path": 1.5, "boundary_cmp": 1.0},
        "required_signals": [],
        "keywords": (),
    },
    {
        "sub_id": "auth_access_path",
        "vuln_category": "auth_access_or_path_validation",
        "cwe_id": "CWE-22/285/862",
        "pattern_title": "Missing Authorization, Ownership, or Path Traversal Check",
        "risk_trigger": "Opening filesystem paths, switching sessions/privileges, or acting on user-supplied IDs/paths.",
        "vulnerable_condition": "Missing authentication/ownership check or symlink/.. traversal allows unauthorized access outside sandbox.",
        "safe_guard": "Verify caller authentication/permission and reject '..' or symlink escapes (O_NOFOLLOW) before resource access.",
        "abstract_diff": (
            "+ if (!session->authenticated || has_dotdot(path))\n"
            "+     return ERR_PERM;\n"
            "  open_resource(path);"
        ),
        "structural_triggers": {"auth_path_perm": 2.5, "error_return_path": 1.0},
        "required_signals": ["auth_path_perm"],
        "keywords": (),
    },
    {
        "sub_id": "format_string_injection",
        "vuln_category": "format_string_or_injection",
        "cwe_id": "CWE-134/78/89",
        "pattern_title": "Uncontrolled Format String or Command/Query Injection",
        "risk_trigger": "Passing variable string directly to printf-family format argument or concatenating into shell/SQL query.",
        "vulnerable_condition": "Untrusted string containing '%' specifiers or metacharacters is interpreted as format/command syntax.",
        "safe_guard": "Use a constant format literal (\"%s\", input) or escape/parameterize untrusted strings before sink calls.",
        "abstract_diff": (
            "- snprintf(out, sizeof(out), user_str);\n"
            "+ snprintf(out, sizeof(out), \"%s\", user_str);"
        ),
        "structural_triggers": {"format_or_sink": 2.5, "copy_or_mem_op": 1.0},
        "required_signals": ["format_or_sink"],
        "keywords": (),
    },
    {
        "sub_id": "concurrency_locking",
        "vuln_category": "concurrency_race_or_locking",
        "cwe_id": "CWE-362/667",
        "pattern_title": "Missing Lock or Race Condition on Shared State",
        "risk_trigger": "Reading/modifying shared queues, reference counts, or child/device state across concurrent threads or signals.",
        "vulnerable_condition": "Shared state is accessed or checked outside the protecting mutex/lock, causing TOCTOU or data race.",
        "safe_guard": "Acquire the protecting lock before reading/updating shared state and validate invariants inside the critical section.",
        "abstract_diff": (
            "+ lock(&obj->mutex);\n"
            "  update_shared_state(obj);\n"
            "+ unlock(&obj->mutex);"
        ),
        "structural_triggers": {"lock_concurrency": 2.5, "ptr_deref": 1.0},
        "required_signals": ["lock_concurrency"],
        "keywords": (),
    },
]


def assign_template(pair: Dict[str, Any]) -> Dict[str, Any]:
    cat = pair["vuln_category"]
    candidates = [t for t in CARD_TEMPLATES if t["vuln_category"] == cat]
    assert candidates, f"No template for {cat}"
    if len(candidates) == 1:
        return candidates[0]
    text = (pair.get("verified_fix_summary", "") + " " + pair.get("before_code", "")[:400]).lower()
    best = candidates[-1]
    best_hits = -1
    for t in candidates:
        hits = sum(1 for kw in t["keywords"] if kw in text)
        if hits > best_hits:
            best_hits = hits
            best = t
    return best


def render_card_preview(card: Dict[str, Any]) -> str:
    return (
        f"Security Check Rule ({card['cwe_id']} - {card['pattern_title']}):\n"
        f"- Risk trigger: {card['risk_trigger']}\n"
        f"- Vulnerable (1) if: {card['vulnerable_condition']}\n"
        f"- Non-vulnerable (0) if: {card['safe_guard']}\n"
        f"- Minimal Contrast (Before -> After):\n"
        f"```c\n{card['abstract_diff']}\n```"
    )


def build_bank(dataset: str, pairs_path: Path, counter: TokenCounter) -> Dict[str, Any]:
    grouped: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for line in pairs_path.open(encoding="utf-8"):
        if not line.strip():
            continue
        p = json.loads(line)
        assert p["vulnerable_id"].startswith(f"{dataset}:train:"), f"Cross-dataset or non-train leakage: {p['vulnerable_id']}"
        tpl = assign_template(p)
        grouped[tpl["sub_id"]].append(p)

    rules: List[Dict[str, Any]] = []
    for tpl in CARD_TEMPLATES:
        items = grouped.get(tpl["sub_id"], [])
        if not items:
            continue
        card = {
            "rule_id": f"{dataset}_{tpl['sub_id']}",
            "dataset": dataset,
            "vuln_category": tpl["vuln_category"],
            "cwe_id": tpl["cwe_id"],
            "pattern_title": tpl["pattern_title"],
            "risk_trigger": tpl["risk_trigger"],
            "vulnerable_condition": tpl["vulnerable_condition"],
            "safe_guard": tpl["safe_guard"],
            "abstract_diff": tpl["abstract_diff"],
            "structural_triggers": tpl["structural_triggers"],
            "required_signals": tpl["required_signals"],
            "source_pair_ids": [p["vulnerable_id"] for p in items],
            "n_support_pairs": len(items),
        }
        preview = render_card_preview(card)
        assert not FORBIDDEN_PROJ_TOKENS.search(preview), f"Project token leaked in {card['rule_id']}"
        n_tok = counter.count(preview)
        assert n_tok < 180, f"Card {card['rule_id']} exceeds 180 tokens: {n_tok}"
        card["preview_tokens"] = n_tok
        rules.append(card)

    return {
        "dataset": dataset,
        "source_clean_pairs_path": str(pairs_path.relative_to(REPO)).replace("\\", "/"),
        "total_support_pairs": sum(r["n_support_pairs"] for r in rules),
        "n_rules": len(rules),
        "rules": rules,
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    counter = TokenCounter(TOKENIZER_REPO, revision=TOKENIZER_REV)
    assert not counter.approx and counter.tok.chat_template, "Exact pinned tokenizer required"

    devign_bank = build_bank("devign", CALRAG / "devign_pair_cleaning/output/clean_devign_pairs.jsonl", counter)
    reveal_bank = build_bank("reveal", CALRAG / "reveal_pair_cleaning/output/clean_reveal_pairs.jsonl", counter)

    (OUT_DIR / "devign_rule_bank.json").write_text(json.dumps(devign_bank, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT_DIR / "reveal_rule_bank.json").write_text(json.dumps(reveal_bank, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"devign_rule_bank: {devign_bank['n_rules']} rules covering {devign_bank['total_support_pairs']} train pairs")
    print(f"reveal_rule_bank: {reveal_bank['n_rules']} rules covering {reveal_bank['total_support_pairs']} train pairs")


if __name__ == "__main__":
    main()
