#!/usr/bin/env python3
"""BƯỚC 3 — Pha chuẩn bị (offline) của PAVE trên toàn bộ split train và split validation.

PAVE không huấn luyện tham số của LLM. Pha chuẩn bị gồm ba việc, chạy trên đúng bộ dữ liệu của hàm test:
  3.1  Làm sạch kho cặp lỗi–vá từ split train (phễu 3 giai đoạn + bộ luật tất định của Phụ lục A).
  3.2  Tính phép whitening 256 chiều trên toàn bộ split train và dựng chỉ mục truy xuất cho kho cặp sạch.
  3.3  Khóa ngưỡng quyết định tau (argmax MCC) trên toàn bộ split validation.

  python demo/step3_pave_offline.py              # bộ dữ liệu lấy từ phiên demo (Bước 1)
  python demo/step3_pave_offline.py --dataset reveal
  python demo/step3_pave_offline.py --skip-rules # bỏ phần chạy lại bộ luật Phụ lục A cho nhanh
"""
from __future__ import annotations

import argparse
import json
import time
from collections import Counter
from random import SystemRandom

import numpy as np

import common as K

GATE = 0.25
EXPECTED_POOL = {"devign": 325, "reveal": 162}


def step31(ds: str, run_rules: bool, max_chars: int) -> None:
    K.section("3.1 Làm sạch kho cặp lỗi–vá từ toàn bộ split train")
    clean_dir = K.CALRAG / f"{ds}_pair_cleaning/output"
    stats = json.loads((clean_dir / "cleaning_stats.json").read_text(encoding="utf-8"))["funnel"]
    cands = {c["pair_id"]: c for c in K.read_jsonl(clean_dir / "stage1_candidates.jsonl")}
    ai = {v["pair_id"]: v for v in K.read_jsonl(clean_dir / "stage2_verdicts.jsonl")}
    official = K.read_jsonl(clean_dir / f"clean_{ds}_pairs.jsonl")
    bank = K.load_bank(ds)

    # Giai đoạn 1 đã chạy bằng mã (step1_extract_candidates.py); ở đây kiểm tra lại các bất biến của nó.
    bad = [p for p, c in cands.items() if int(bank.get(c["vulnerable_id"], {}).get("target", -1)) != 1]
    K.info(f"Giai đoạn 1 (mã {K.rel(K.CALRAG / f'{ds}_pair_cleaning/scripts/step1_extract_candidates.py')}): "
           f"{len(cands):,} ứng viên; mọi hàm có lỗ hổng đều thuộc split train và mang nhãn 1: "
           + (K.color("ĐÚNG", "grn") if not bad else K.color(f"SAI ({len(bad)})", "red")))

    K.info("Giai đoạn 2: kiểm định ngữ nghĩa từng diff (phán quyết đã lưu: stage2_verdicts.jsonl)")
    ver = Counter(v["verdict"] for v in ai.values())
    K.info("Giai đoạn 3: kiểm định đối kháng + Zero-Defect Gate, chạy lại bằng mã ngay bây giờ ...")
    t0 = time.time()
    from stage3_rules import callee_definitions, stage3_devign, stage3_reveal, tokenize_clean
    ai_keeps = {p: v for p, v in ai.items() if v["verdict"] == "keep"}
    if ds == "reveal":
        defs = callee_definitions(list(bank.values()))
        ov = stage3_reveal(ai_keeps, cands, defs)
    else:
        forbidden = set()
        for split in ("validation", "test"):
            for r in K.read_jsonl(K.FREEZE / ds / f"{split}_raw.jsonl"):
                if isinstance(r.get("func"), str) and r["func"].strip():
                    forbidden.add(tokenize_clean(r["func"]))
        ov = stage3_devign(ai_keeps, cands, forbidden)
    pool = {p for p in ai_keeps if ov.get(p, {}).get("verdict", "keep") == "keep"}
    off_ids = {r["pair_id"] for r in official}
    K.ok(f"Giai đoạn 3 chạy xong trong {time.time() - t0:.1f} s: loại {sum(o['verdict'] == 'reject' for o in ov.values())}, "
         f"chuyển borderline {sum(o['verdict'] == 'borderline' for o in ov.values())}")

    first = stats.get("total_input_pairs", stats.get("total_reveal_train_vulnerable_donors"))
    rows = [
        ["Ứng viên ban đầu (split train)", f"{first:,}", "-"],
        ["Sau Giai đoạn 1: lọc cấu trúc & chống rò rỉ", f"{stats['stage1_candidates']:,}", f"{len(cands):,}"],
        ["Được kiểm định ở Giai đoạn 2", f"{stats.get('stage2_reviewed_pairs', stats['stage1_candidates']):,}", f"{len(ai):,}"],
        ["Giữ sau Giai đoạn 2", f"{stats['stage2_keep_before_adversarial']:,}", f"{ver['keep']:,}"],
        ["Cặp sạch sau Giai đoạn 3 + Zero-Defect Gate", K.color(f"{stats['final_clean_pairs']:,}", "b"),
         K.color(f"{len(pool):,}", "b")],
    ]
    K.table(["Phễu lọc " + ds, "Báo cáo (cleaning_stats.json)", "Chạy lại trong demo"], rows)
    same = pool == off_ids and len(off_ids) == EXPECTED_POOL[ds]
    (K.ok if same else K.warn)(f"Kho cặp sạch chạy lại {'TRÙNG KHỚP' if same else 'KHÁC'} kho chính thức "
                               f"clean_{ds}_pairs.jsonl ({len(off_ids)} cặp, kỳ vọng {EXPECTED_POOL[ds]})")

    rule_summary = None
    if run_rules:
        K.info("Phụ lục A: thay Giai đoạn 2 bằng bộ luật tất định (semantic_rules.py), chạy trên mọi ứng viên ...")
        from semantic_rules import review
        from stage2_rules import commit_message
        t0 = time.time()
        man = {r["id"]: r for r in K.read_jsonl(K.FREEZE / ds / "train_manifest.jsonl")} if ds == "devign" else {}
        rule2 = {}
        for i, (p, c) in enumerate(cands.items(), 1):
            msg = None
            if ds == "devign":
                m = man.get(c["vulnerable_id"], {})
                commit = c.get("commit_id") or m.get("commit_id")
                msg = (commit_message(m.get("project", ""), commit) if commit else None) or ""
            rule2[p] = review(c["before_code"], c["after_code"], commit_message=msg).as_dict()
            if i % 2000 == 0:
                K.info(f"  ... {i:,}/{len(cands):,} ứng viên")
        rkeeps = {p: v for p, v in rule2.items() if v["verdict"] == "keep"}
        rov = stage3_reveal(rkeeps, cands, defs) if ds == "reveal" else stage3_devign(rkeeps, cands, forbidden)
        rpool = {p for p in rkeeps if rov.get(p, {}).get("verdict", "keep") == "keep"}
        reviewed = [p for p in cands if p in ai]
        agree = sum(rule2[p]["verdict"] == ai[p]["verdict"] for p in reviewed)
        ov_rule = stage3_reveal(ai_keeps, cands, defs) if ds == "reveal" else None
        K.table(["Bộ luật Phụ lục A (" + ds + ")", "Giá trị"], [
            ["Thời gian chạy", f"{time.time() - t0:.1f} s"],
            ["Giai đoạn 2 bằng luật: giữ / borderline / loại",
             " / ".join(str(Counter(v["verdict"] for v in rule2.values())[k]) for k in ("keep", "borderline", "reject"))],
            ["Khớp phán quyết đã lưu trên các cặp đã kiểm định", f"{agree}/{len(reviewed)} ({agree / len(reviewed):.1%})"],
            ["Kho khi cả Giai đoạn 2 và 3 đều bằng luật", f"{len(rpool)} cặp, {len(rpool & off_ids)} trùng kho chính thức"],
        ] + ([["Giai đoạn 3 thủ công tái lập bằng luật A1–A5", f"{len(ov_rule)} quyết định, kho = kho chính thức: "
               f"{'CÓ' if {p for p in ai_keeps if ov_rule.get(p, {}).get('verdict', 'keep') == 'keep'} == off_ids else 'KHÔNG'}"]]
             if ov_rule is not None else []))
        rule_summary = {"rule_pool": len(rpool), "overlap_official": len(rpool & off_ids), "agreement": agree,
                        "n_reviewed": len(reviewed)}

    # Ví dụ cặp sạch tiêu biểu (chọn ngẫu nhiên trong các cặp ngắn)
    from build_and_push_cb_full_test import make_unified_diff
    short = [r for r in official if sum(1 for l in r["before_code"].splitlines() if l.strip()) <= 25]
    ex = SystemRandom().choice(short or official)
    K.info(f"Ví dụ một cặp sạch: {ex['pair_id']} | {ex['vuln_category']} ({ex['cwe_id']}) | "
           f"{ex['vulnerable_id']} -> {ex.get('patched_id') or 'bản vá từ commit'}")
    K.show_text("Hàm có lỗ hổng", "\n".join(l for l in ex["before_code"].strip().splitlines() if l.strip()), max_chars)
    K.show_text("Diff bản vá tối giản", make_unified_diff(ex), max_chars)
    K.kv([("Tóm tắt sửa lỗi đã xác minh", ex["verified_fix_summary"])])
    return {"official_pool": len(off_ids), "rerun_pool": len(pool), "same_as_official": same,
            "funnel_report": stats, "rules": rule_summary, "example_pair": ex["pair_id"]}


def step32(ds: str) -> dict:
    K.section("3.2 Whitening 256 chiều trên toàn bộ split train và chỉ mục kho cặp sạch")
    t0 = time.time()
    emb = K.Path(str(K.EMB).format(ds=ds, split="train"))
    tr_man = json.loads((emb / "manifest.json").read_text(encoding="utf-8"))
    tr_v = np.load(emb / "vectors.npy")
    K.info(f"Vector CodeT5 của split train: {tr_v.shape[0]:,} hàm x {tr_v.shape[1]} chiều")
    mu = tr_v.mean(axis=0, keepdims=True)
    cov = np.cov(tr_v - mu, rowvar=False)
    evals, evecs = np.linalg.eigh(cov)
    idx = np.argsort(evals)[::-1][:256]
    W = evecs[:, idx] / np.sqrt(np.maximum(evals[idx], 1e-8))
    norm = lambda x: x / np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-12)
    tr_w = norm((tr_v - mu) @ W)
    tr_map = {str(r["id"]): i for i, r in enumerate(tr_man["rows"])}
    clean = K.read_jsonl(K.CALRAG / f"{ds}_pair_cleaning/output/clean_{ds}_pairs.jsonl")
    clean_mat = np.stack([tr_w[tr_map[str(p["vulnerable_id"])]] for p in clean]).astype(np.float32)
    explained = float(evals[idx].sum() / evals.sum())
    np.savez(K.OUT / "pave_index.npz", dataset=ds, mu=mu.astype(np.float64), W=W.astype(np.float64),
             clean_mat=clean_mat, clean_pair_ids=np.array([p["pair_id"] for p in clean]),
             clean_vulnerable_ids=np.array([p["vulnerable_id"] for p in clean]))
    K.table(["Chỉ mục truy xuất " + ds, "Giá trị"], [
        ["Trung bình mu", f"{mu.shape[1]} chiều"],
        ["Ma trận hiệp phương sai", f"{cov.shape[0]} x {cov.shape[1]}"],
        ["Số chiều giữ lại sau whitening", f"256 (giữ {explained:.1%} phương sai)"],
        ["Split train đã whitening + chuẩn hóa L2", f"{tr_w.shape[0]:,} x {tr_w.shape[1]}"],
        ["Ma trận kho cặp sạch (theo hàm có lỗ hổng)", f"{clean_mat.shape[0]} x {clean_mat.shape[1]}"],
        ["Thời gian", f"{time.time() - t0:.1f} s"],
    ])
    K.ok(f"Đã lưu chỉ mục: {K.rel(K.OUT / 'pave_index.npz')}")
    return {"train_n": int(tr_v.shape[0]), "dim_in": int(tr_v.shape[1]), "dim_out": 256,
            "explained_variance": explained, "pool": int(clean_mat.shape[0])}


def step33(ds: str) -> dict:
    K.section("3.3 Khóa ngưỡng tau = argmax MCC trên toàn bộ split validation")
    import pandas as pd
    from sklearn.metrics import average_precision_score, matthews_corrcoef, roc_auc_score
    lab = pd.read_parquet(K.INPUTS)
    sub = lab[(lab.dataset == ds) & (lab.split == "validation")].sort_values("id")
    ids = [str(i) for i in sub["id"]]
    y = sub["target_label"].astype(int).to_numpy()
    K.info(f"Split validation {ds}: {len(ids):,} hàm, {int(y.sum()):,} hàm có lỗ hổng")
    files = {
        "P0-df": (K.CALRAG / f"full_validation/results/P0-df/{ds}/output/seed_42/{ds}/validation/records.jsonl",
                  K.CALRAG / "full_validation/output/thresholds_calrag.json"),
        "CB-df-gated": (K.CALRAG / f"clean_contrastive_df/full_validation/results/CB-df-gated/{ds}/output/seed_42/{ds}/validation/records.jsonl",
                        K.CALRAG / "clean_contrastive_df/full_validation/output/thresholds_cb.json"),
    }
    out, rows = {}, []
    for arm, (rec_path, thr_path) in files.items():
        recs = {str(r["id"]): float(r["s"]) for r in K.read_jsonl(rec_path)}
        s = np.array([recs[i] for i in ids])
        best_mcc, best_tau = -1.0, 0.5
        for k in range(1, 100):  # đúng vòng quét của evaluate_and_lock_thresholds.py
            tau = k / 100.0
            m = float(matthews_corrcoef(y, (s >= tau).astype(np.int8)))
            if m > best_mcc:
                best_mcc, best_tau = m, tau
        locked = json.loads(thr_path.read_text(encoding="utf-8"))["thresholds"][f"{ds}|{arm}|42"]
        match = abs(locked["tau"] - best_tau) < 1e-9
        auroc, ap = float(roc_auc_score(y, s)), float(average_precision_score(y, s))
        rows.append([arm, f"{len(recs):,}", f"{auroc:.4f}", f"{ap:.4f}", f"{best_mcc:.4f}", K.color(f"{best_tau:.2f}", "b"),
                     f"{locked['tau']:.2f}", K.color("KHỚP", "grn", "b") if match else K.color("LỆCH", "red", "b")])
        out[arm] = {"tau": best_tau, "val_max_mcc": best_mcc, "auroc": auroc, "ap": ap, "locked_tau": locked["tau"],
                    "match": match, "records": K.rel(rec_path), "locked_file": K.rel(thr_path)}
    K.table(["Cấu hình", "Bản ghi", "AUROC", "AP", "MCC lớn nhất", "tau khóa (demo)", "tau báo cáo", "Đối chiếu"], rows)
    out["gate_gamma"] = GATE
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dataset", choices=("devign", "reveal"), help="mặc định: bộ dữ liệu của hàm test ở Bước 1")
    ap.add_argument("--skip-rules", action="store_true", help="không chạy lại bộ luật Phụ lục A")
    ap.add_argument("--max-code-chars", type=int, default=0)
    ap.add_argument("--pause", action="store_true")
    args = ap.parse_args()
    ds = args.dataset or K.load_session()["dataset"]
    K.banner("BƯỚC 3 — PHA CHUẨN BỊ (OFFLINE) CỦA PAVE",
             f"Bộ dữ liệu {ds}: không huấn luyện LLM; chỉ dựng kho cặp sạch, chỉ mục truy xuất và ngưỡng quyết định")
    K.OUT.mkdir(parents=True, exist_ok=True)
    r1 = step31(ds, not args.skip_rules, args.max_code_chars)
    K.pause(args.pause)
    r2 = step32(ds)
    K.pause(args.pause)
    r3 = step33(ds)
    out = K.save_json("pave_thresholds.json", {"dataset": ds, **r3})
    K.save_json("pave_offline_summary.json", {"dataset": ds, "cleaning": r1, "index": r2})
    K.ok(f"Đã lưu ngưỡng: {K.rel(out)}")
    if all(r3[a]["match"] for a in ("P0-df", "CB-df-gated")):
        K.ok("Ngưỡng tau khóa lại trong demo khớp 100% với thresholds_calrag.json và thresholds_cb.json")
    else:
        K.fail("Ngưỡng tau khóa lại KHÔNG khớp tệp của báo cáo")


if __name__ == "__main__":
    main()
