#!/usr/bin/env python3
"""BƯỚC 4 — Chạy PAVE live với qwen3.5:4b trên hàm test đã chọn ở Bước 1.

  4.1  Truy xuất & cổng tương đồng (gamma = 0,25) trên kho cặp sạch, dùng chỉ mục whitening của Bước 3.
  4.2  Dựng prompt P0-df (Demo-First, 1 ví dụ thường, bỏ CPG) và CB-df-gated (PAVE đầy đủ).
  4.3  Gọi qwen3.5:4b, áp ngưỡng tau đã khóa ở Bước 3, đối chiếu với Qwen3-Coder-30B của báo cáo.
  4.4  Bảng so sánh cuối cùng với 6 cấu hình GRACE của Bước 2.

  python demo/step4_pave_test.py
  python demo/step4_pave_test.py --max-prompt-chars 4000
"""
from __future__ import annotations

import argparse
import hashlib
import json

import numpy as np

import common as K

GATE = 0.25


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--max-prompt-chars", type=int, default=0, help="rút gọn prompt khi in (0 = in toàn văn)")
    ap.add_argument("--pause", action="store_true")
    args = ap.parse_args()

    s = K.load_session()
    ds, tid, truth = s["dataset"], s["id"], int(s["target_label"])
    K.banner("BƯỚC 4 — CHẠY PAVE LIVE TRÊN HÀM TEST",
             f"Hàm test {tid} | nhãn thật {truth} | mô hình demo {K.DEMO_MODEL} | đối chiếu {K.REPORT_MODEL}")
    idx_path, thr = K.OUT / "pave_index.npz", K.load_json("pave_thresholds.json")
    if not idx_path.is_file() or thr is None:
        K.fail("Thiếu chỉ mục/ngưỡng của Bước 3. Hãy chạy: python demo/step3_pave_offline.py")
        raise SystemExit(2)
    idx = np.load(idx_path)
    if str(idx["dataset"]) != ds or thr["dataset"] != ds:
        K.fail(f"Chỉ mục/ngưỡng của Bước 3 dựng cho {idx['dataset']}, còn hàm test thuộc {ds}. Hãy chạy lại Bước 3.")
        raise SystemExit(2)
    if not K.ollama_check():
        raise SystemExit(3)

    import build_and_push_cb_full_test as CB
    counter = K.token_counter()
    clean = {r["pair_id"]: r for r in K.read_jsonl(K.CALRAG / f"{ds}_pair_cleaning/output/clean_{ds}_pairs.jsonl")}
    pair_ids = [str(x) for x in idx["clean_pair_ids"]]

    # ------------------------------------------------------------ 4.1 truy xuất và cổng
    K.section("4.1 Truy xuất cặp lỗi–vá và cổng tương đồng")
    emb = K.Path(str(K.EMB).format(ds=ds, split="test"))
    te_man = json.loads((emb / "manifest.json").read_text(encoding="utf-8"))
    row = next(i for i, r in enumerate(te_man["rows"]) if str(r["id"]) == tid)
    te_v = np.load(emb / "vectors.npy", mmap_mode="r")[row:row + 1].astype(np.float64)
    q = (te_v - idx["mu"]) @ idx["W"]
    q = (q / max(np.linalg.norm(q), 1e-12))[0]
    cos = idx["clean_mat"].astype(np.float64) @ q
    order = np.argsort(-cos)
    K.info(f"Vector CodeT5 của hàm đích -> whitening 256 chiều -> cosine tới {len(pair_ids)} cặp sạch")
    K.table(["Hạng", "Cặp sạch", "Hàm có lỗ hổng", "Nhóm điểm yếu", "cosine"],
            [[i + 1, pair_ids[j][:46], clean[pair_ids[j]]["vulnerable_id"], clean[pair_ids[j]]["vuln_category"],
              f"{cos[j]:.4f}"] for i, j in enumerate(order[:3])])
    code = s["func"]
    best, best_score, best_cos, best_j = None, -1.0, -1.0, None
    for j in order[:10]:  # như build_and_push_cb_full_test.py: xếp lại top-10 bằng 0,5 cosine + 0,5 Jaccard
        p = clean[pair_ids[j]]
        comb = 0.5 * float(cos[j]) + 0.5 * CB.jaccard_tokens(code, p["before_code"])
        if comb > best_score:
            best, best_score, best_cos, best_j = p, comb, float(cos[j]), j
    K.info(f"Xếp lại top-10 bằng 0,5 x cosine + 0,5 x Jaccard token: chọn {best['pair_id']} "
           f"(cosine {best_cos:.4f}, điểm kết hợp {best_score:.4f})")
    gate_open = best_cos >= GATE
    if gate_open:
        K.ok(K.color(f"CỔNG MỞ: cosine {best_cos:.4f} >= gamma {GATE} -> dùng cặp lỗi–vá sạch "
                     f"({best['vuln_category']}, {best['cwe_id']}) kèm diff tối giản và tóm tắt sửa lỗi", "grn", "b"))
    else:
        K.warn(K.color(f"CỔNG ĐÓNG: cosine {best_cos:.4f} < gamma {GATE} -> rơi về ví dụ thường của GRACE "
                       "theo bố cục Demo-First (prompt CB-df-gated = prompt P0-df)", "yel", "b"))
    K.pause(args.pause)

    # ------------------------------------------------------------ 4.2 dựng prompt
    bank = K.load_bank(ds)
    rec_b2 = K.find_jsonl(K.GRACE / f"history/{ds}/test/B2/42/records.jsonl", tid) or {}
    did = (rec_b2.get("demo_ids") or [s.get("donor_id_b2")])[0]
    d = bank[did]
    tfit = counter.fit(code.strip(), 3000, marker="\n/* [TRUNCATED TARGET] */")
    dfit = counter.fit(d["func"].strip(), 1500)
    ref_p0 = f"The following is a related example, and it is {CB.LABEL_WORD[int(d['target'])]}.\n{dfit.text}"
    target_block = "Target C/C++ function to audit:\n" + tfit.text
    prompt_p0 = "\n\n".join([CB.ROLE, ref_p0, target_block, CB.QUESTION, CB.ANSWER])
    if gate_open:
        bfit = counter.fit(best["before_code"].strip(), 1400)
        difit = counter.fit(CB.make_unified_diff(best), 450)
        ref_cb = (f"The following is a verified vulnerable example and its minimal security patch ({best['cwe_id']}):\n\n"
                  f"Vulnerable (1):\n{bfit.text}\n\n"
                  f"Minimal Security Patch Diff (Before -> After):\n```diff\n{difit.text}\n```\n\n"
                  f"Verified security fix: {best['verified_fix_summary']}")
        prompt_cb = "\n\n".join([CB.ROLE, ref_cb, target_block, CB.QUESTION, CB.ANSWER])
        cb_demo = best["vulnerable_id"]
    else:
        prompt_cb, cb_demo = prompt_p0, did

    stored = {
        "P0-df": K.CALRAG / f"full_test/prompts/P0-df/{ds}/test/prompts.jsonl",
        "CB-df-gated": K.CALRAG / f"clean_contrastive_df/full_test/prompts/CB-df-gated/{ds}/test/prompts.jsonl",
    }
    records = {
        "P0-df": K.CALRAG / f"full_test/results/P0-df/{ds}/output/seed_42/{ds}/test/records.jsonl",
        "CB-df-gated": K.CALRAG / f"clean_contrastive_df/full_test/results/CB-df-gated/{ds}/output/seed_42/{ds}/test/records.jsonl",
    }
    configs = [
        ("P0-df", prompt_p0, f"Demo-First, 1 ví dụ thường {did} (nhãn {int(d['target'])}), bỏ CPG", did),
        ("CB-df-gated", prompt_cb, ("PAVE: cặp lỗi–vá sạch " + best["pair_id"]) if gate_open
         else "PAVE, cổng đóng: dùng lại ví dụ thường của P0-df", cb_demo),
    ]
    results = []
    live_cache = {}
    for name, prompt, desc, demo in configs:
        K.section(f"4.{2 if name == 'P0-df' else 3} Cấu hình {name}: {desc}")
        sha = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
        st = K.find_jsonl(stored[name], tid) or {}
        same = (st.get("prompt_sha256") == sha) if st else None
        path = K.save_prompt(f"pave_{name}", prompt)
        K.kv([("Thứ tự khối", "vai trò -> VÍ DỤ (Demo-First) -> hàm đích -> câu hỏi -> Answer (0 or 1):"),
              ("Số token prompt (tokenizer báo cáo)", counter.count_chat(prompt)),
              ("Số ký tự prompt", f"{len(prompt):,}")])
        K.show_text(f"Prompt {name} (toàn văn: {K.rel(path)})", prompt, args.max_prompt_chars)
        tau = float(thr[name]["tau"])
        if prompt in live_cache:
            res = live_cache[prompt]
            K.info("Prompt CB-df-gated trùng hệt P0-df (cổng đóng) -> dùng lại kết quả vừa gọi; "
                   f"hai cấu hình chỉ khác ngưỡng tau ({thr['P0-df']['tau']} và {tau}).")
        else:
            K.info(f"Gọi {K.DEMO_MODEL} ...")
            res = K.ollama_score(prompt)
            live_cache[prompt] = res
        if not res["ok"]:
            K.fail(f"Gọi Ollama thất bại: {res['error']}")
        elif res.get("warning"):
            K.warn(res["warning"])
        p = res.get("p")
        pred = K.verdict(p, tau)
        p_rep = K.locked_score(records[name], tid)
        pred_rep = K.verdict(p_rep, tau)
        if res["ok"]:
            K.kv([("logprob(\"1\") / logprob(\"0\")", f"{res['logprob_1']:.4f} / {res['logprob_0']:.4f}"),
                  ("p = sigmoid(z1 - z0)", K.color(K.fmt_p(p), "b")),
                  ("Ngưỡng tau khóa ở Bước 3", tau),
                  (f"Phân loại {K.DEMO_MODEL}", f"{pred}  -> {K.mark(pred, truth)} (nhãn thật {truth})"),
                  ("Thời gian gọi", f"{res['elapsed_s']:.1f} s")])
        K.kv([(f"Báo cáo ({K.REPORT_MODEL})", f"p = {K.fmt_p(p_rep)} -> {pred_rep} {K.mark(pred_rep, truth)}"),
              ("Prompt trùng prompt của báo cáo", {True: K.color("CÓ (cùng SHA-256)", "grn"),
                                                  False: K.color("KHÔNG", "yel"), None: "-"}[same])])
        results.append({"arm": name, "description": desc, "demo": demo, "gate_open": gate_open if name != "P0-df" else None,
                        "prompt_file": K.rel(path), "prompt_sha256": sha, "same_prompt_as_report": same,
                        "live": {k: res.get(k) for k in ("ok", "logprob_1", "logprob_0", "p", "elapsed_s", "warning", "error")},
                        "tau": tau, "pred_live": pred, "p_report": p_rep, "pred_report": pred_rep, "truth": truth})
        K.pause(args.pause)

    # ------------------------------------------------------------ 4.4 bảng so sánh
    K.section("4.4 So sánh GRACE (Bước 2) và PAVE (Bước 4) trên cùng hàm test")
    grace = K.load_json("grace_results.json")
    rows = []
    if grace and grace.get("id") == tid:
        for r in grace["arms"]:
            rows.append([r["arm"], "GRACE", K.fmt_p(r["live"]["p"]), r["tau"], f"{r['pred_live']} {K.mark(r['pred_live'], truth)}",
                         K.fmt_p(r["p_report"]), f"{r['pred_report']} {K.mark(r['pred_report'], truth)}"])
    else:
        K.warn("Chưa có kết quả Bước 2 cho hàm test này; bảng chỉ có PAVE.")
    for r in results:
        rows.append([K.color(r["arm"], "b"), "PAVE", K.fmt_p(r["live"]["p"]), r["tau"],
                     f"{r['pred_live']} {K.mark(r['pred_live'], truth)}",
                     K.fmt_p(r["p_report"]), f"{r['pred_report']} {K.mark(r['pred_report'], truth)}"])
    K.table(["Cấu hình", "Họ", f"p {K.DEMO_MODEL}", "tau", "Phân loại (demo)", "p báo cáo 30B", "Phân loại (báo cáo)"], rows)
    K.kv([("Hàm test", tid), ("Nhãn thật", K.LABEL_VI[truth]),
          ("Cổng tương đồng", f"{'MỞ' if gate_open else 'ĐÓNG'} (cosine {best_cos:.4f}, gamma {GATE})")])
    K.info(f"Lưu ý: {K.DEMO_MODEL} là mô hình nhỏ chạy cục bộ để minh họa; số liệu của báo cáo dùng {K.REPORT_MODEL}.")
    out = K.save_json("pave_results.json", {
        "dataset": ds, "id": tid, "truth": truth, "gate": {"open": gate_open, "cosine": best_cos, "gamma": GATE,
                                                           "pair_id": best["pair_id"], "combined_score": best_score},
        "top3": [{"pair_id": pair_ids[j], "cosine": float(cos[j])} for j in order[:3]], "configs": results})
    K.ok(f"Đã lưu kết quả: {K.rel(out)}")


if __name__ == "__main__":
    main()
