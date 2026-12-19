#!/usr/bin/env python3
"""BƯỚC 2 — Chạy GRACE live với qwen3.5:4b trên 6 cấu hình prompt.

Prompt được dựng bằng chính hàm render_arm (GRACE/shared/diagnostic_kit/src/grace_diag/probes.py) mà báo cáo
đã dùng, với tokenizer Qwen3-Coder của báo cáo, nên có thể so mã băm prompt với prompt đã chạy trong báo cáo.

  python demo/step2_run_grace.py
  python demo/step2_run_grace.py --max-prompt-chars 4000   # rút gọn prompt khi in (tệp vẫn lưu toàn văn)
  python demo/step2_run_grace.py --arms B0 B2               # chỉ chạy một số cấu hình
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import common as K
from grace_diag.probes import ANSWER, EDGE_HEAD, NODE_HEAD, QUESTION, ROLE  # noqa: E402

DEMO_EMPTY = "The following is an example, and it is .\n"  # khối ví dụ để trống, như B0/B1 của báo cáo

ARMS = ["B0", "B1", "B2", "B2-flip", "B2-nocpg", "B3"]
DESC = {
    "B0": "chỉ mã nguồn hàm đích",
    "B1": "mã nguồn + CPG (40 nút / 80 cạnh)",
    "B2": "GRACE đầy đủ: mã nguồn + CPG + 1 ví dụ truy xuất kèm nhãn thật",
    "B2-flip": "như B2 nhưng ĐẢO nhãn của ví dụ minh họa",
    "B2-nocpg": "bỏ CPG, giữ 1 ví dụ ở cuối prompt",
    "B3": "GRACE + cặp ví dụ đối lập (có lỗ hổng / đã vá) + key difference",
}


def locked_paths(ds: str, arm: str) -> Path:
    if arm == "B3":  # báo cáo dùng B3v2 (kho cặp đã duyệt lại), không phải bản ghi B3 đời đầu trong history/
        return K.GRACE / f"B3v2/evidence/results/B3/test/{ds}/output/seed_42/{ds}/test/records.jsonl"
    if arm == "B2-nocpg":
        return K.GRACE / f"B2s/B2-nocpg/kaggle_test_output/{ds}/b2_nocpg_{ds}_test/{ds}/test/records.jsonl"
    return K.GRACE / f"history/{ds}/test/{arm}/42/records.jsonl"


def locked_tau(ds: str, arm: str) -> float:
    if arm == "B2-nocpg":
        path = K.GRACE / f"B2s/B2-nocpg/validation_outputs/{ds}/b2_nocpg_{ds}_validation/{ds}/validation/thresholds.json"
        return float(json.loads(path.read_text(encoding="utf-8"))["tau"])
    if arm == "B3":
        path = K.GRACE / "B3v2/evidence/thresholds_v2.json"
        return float(json.loads(path.read_text(encoding="utf-8"))["thresholds"][f"{ds}|B3|42"])
    return float(json.loads((K.GRACE / "thresholds.json").read_text(encoding="utf-8"))["thresholds"][f"{ds}|{arm}|42"])


def load_cpg(cpg_root: Path, ds: str, tid: str):
    path = cpg_root / ds / "cpg" / "test.jsonl"
    if not path.is_file():
        K.warn(f"Không thấy tệp CPG {path}. B1/B2/B2-flip/B3 sẽ chạy với khối CPG rỗng. Dùng --cpg-root để đổi.")
        return [], [], path
    K.info(f"Đọc streaming CPG từ {path} ({path.stat().st_size / 2**20:,.2f} MB) để tìm {tid} ...")
    rec = K.find_jsonl(path, tid)
    if rec is None:
        K.warn(f"Không tìm thấy CPG của {tid} trong {path}.")
        return [], [], path
    if rec.get("graph_error"):
        K.warn(f"CPG của {tid} có lỗi khi dựng: {rec['graph_error']}")
    return rec.get("nodes") or [], rec.get("edges") or [], path


def pick_b3_pair(ds: str, code: str, bank, counter, base_spec):
    """Như GRACE/B3v2/render_prompts.py: xếp các cặp đã duyệt theo Jaccard token với hàm đích, lấy cặp đầu tiên
    vừa ngân sách token mà không cắt ví dụ hay key difference."""
    from grace_diag.contrastive_pair_builder import normalize_code_tokens
    from grace_diag.probes import render_arm
    pool = K.read_jsonl(K.GRACE / f"B3v2/evidence/pairs/accepted_{ds}.jsonl")
    q = set(normalize_code_tokens(code))
    entries = []
    for p in pool:
        v, n = bank.get(p["vulnerable_id"]), bank.get(p["patched_id"])
        if v is None or n is None:
            continue
        if counter.count(v["func"].strip()) > 1500 or counter.count(n["func"].strip()) > 1500 or \
                counter.count("Key difference: " + p["key_difference"]["text"]) > 500:
            continue
        tv, tn = set(normalize_code_tokens(v["func"])), set(normalize_code_tokens(n["func"]))
        score = sum((len(q & t) / len(q | t)) if q and t else 0.0 for t in (tv, tn)) / 2
        entries.append((score, p, v, n))
    entries.sort(key=lambda e: (-e[0], e[1]["pair_id"]))
    for rank, (score, p, v, n) in enumerate(entries):
        demos = [{**v, "function_uid": v["id"]}, {**n, "function_uid": n["id"]}]
        spec = {**base_spec, "demonstrations_pair": demos, "security_difference": p["key_difference"]["text"]}
        try:
            r = render_arm(spec, "B3", counter=counter)
        except ValueError:
            continue
        if r.evidence["truncated"]["demo"] or (r.evidence["demo"].get("diff_block") or {}).get("truncated"):
            continue
        return spec, p, score, rank, len(pool), len(entries)
    return None, None, None, None, len(pool), len(entries)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cpg-root", type=Path, default=K.DEFAULT_CPG_ROOT, help="thư mục chứa {devign,reveal}/cpg/test.jsonl")
    ap.add_argument("--max-prompt-chars", type=int, default=0, help="rút gọn prompt khi in (0 = in toàn văn)")
    ap.add_argument("--arms", nargs="+", default=ARMS, choices=ARMS)
    ap.add_argument("--pause", action="store_true", help="dừng chờ Enter giữa các cấu hình")
    args = ap.parse_args()

    from grace_diag.probes import ARMS as PROBE_ARMS, render_arm

    s = K.load_session()
    ds, tid, truth = s["dataset"], s["id"], int(s["target_label"])
    K.banner("BƯỚC 2 — CHẠY GRACE LIVE TRÊN 6 CẤU HÌNH PROMPT",
             f"Hàm test {tid} | nhãn thật {truth} | mô hình demo {K.DEMO_MODEL} | đối chiếu {K.REPORT_MODEL}")
    if not K.ollama_check():
        raise SystemExit(3)

    K.section("2.1 Chuẩn bị thành phần prompt")
    counter = K.token_counter()
    K.info(f"Tokenizer đếm ngân sách: {'xấp xỉ' if counter.approx else 'Qwen3-Coder (đúng như báo cáo)'}; "
           "ngân sách 8.192 token: mã đích 3.000, CPG 1.500, ví dụ 1.500")
    bank = K.load_bank(ds)
    K.info(f"Kho ví dụ split train của {ds}: {len(bank):,} hàm ({K.rel(Path(str(K.BANK).format(ds=ds)))})")
    nodes, edges, cpg_path = load_cpg(args.cpg_root, ds, tid)
    if nodes:
        K.ok(f"CPG của hàm đích: {len(nodes):,} nút, {len(edges):,} cạnh (Joern) — prompt chỉ lấy tiền tố đóng 40 nút / 80 cạnh")

    donor_id = s.get("donor_id_b2")
    rec_b2 = K.find_jsonl(locked_paths(ds, "B2"), tid)
    if rec_b2 and rec_b2.get("demo_ids"):
        if donor_id and donor_id != rec_b2["demo_ids"][0]:
            K.warn(f"donor_id trong inputs.parquet ({donor_id}) khác demo của bản ghi B2 ({rec_b2['demo_ids'][0]})")
        donor_id = rec_b2["demo_ids"][0]
    donor = bank[donor_id]
    K.ok(f"Ví dụ truy xuất của GRACE (B2): {donor_id}, nhãn thật {int(donor['target'])} "
         f"({K.LABEL_VI[int(donor['target'])]}), {len(donor['func']):,} ký tự")
    base = {"id": tid, "query_code": s["func"], "nodes": nodes, "edges": edges,
            "demonstrations": [{"function_uid": donor_id, "func": donor["func"], "target": int(donor["target"])}]}

    b3_spec, b3_pair, b3_score, b3_rank, n_pool, n_fit = (None,) * 6
    if "B3" in args.arms:
        b3_spec, b3_pair, b3_score, b3_rank, n_pool, n_fit = pick_b3_pair(ds, s["func"], bank, counter, base)
        if b3_pair:
            K.ok(f"Cặp đối lập B3: {b3_pair['pair_id']} ({b3_pair['vulnerable_id']} có lỗ hổng -> "
                 f"{b3_pair['patched_id']} đã vá), Jaccard {b3_score:.3f}, hạng {b3_rank + 1}/{n_fit} cặp vừa ngân sách "
                 f"(kho B3 đã duyệt: {n_pool} cặp)")
        else:
            K.warn("Không có cặp B3 nào vừa ngân sách token; bỏ qua B3.")

    arms_cfg = dict(PROBE_ARMS)
    arms_cfg["B2-nocpg"] = {"graph": "none", "demo": "retrieved", "label": "true"}

    results = []
    for i, arm in enumerate(args.arms, 1):
        K.section(f"2.{i + 1} Cấu hình {arm}: {DESC[arm]}")
        spec = b3_spec if arm == "B3" else base
        if spec is None:
            continue
        r = render_arm(spec, arm, counter=counter, arms=arms_cfg)
        ev = r.evidence
        prompt = r.prompt
        if arm in ("B0", "B1"):
            # Như báo cáo (GRACE/B0/prepare_b0.py, shared/tier1_prompt_tools/prepare_cached.py): giữ khung của B2,
            # để trống khối không dùng, nên B0/B1/B2 chỉ khác nhau đúng ở nội dung khối CPG / ví dụ.
            code_fit = counter.fit(spec["query_code"].strip(), 3000, marker="\n/* [TRUNCATED TARGET] */")
            graph = (r.prompt.split(QUESTION + "\n\n", 1)[1].rsplit("\n\n" + ANSWER, 1)[0]
                     if arm == "B1" and ev["graph"].get("rendered_nodes") else f"{NODE_HEAD}\n\n{EDGE_HEAD}\n")
            prompt = "\n\n".join([ROLE, code_fit.text, QUESTION, graph, DEMO_EMPTY, ANSWER])
        comps = ["vai trò", "mã đích", "câu hỏi"]
        if arm == "B0":
            comps.append("khung CPG trống + khung ví dụ trống (giữ khung của B2 như báo cáo)")
        if arm == "B1":
            comps_tail = "khung ví dụ trống"
        if ev["graph"].get("rendered_nodes"):
            comps.append(f"CPG {ev['graph']['rendered_nodes']} nút/{ev['graph']['rendered_edges']} cạnh")
        elif ev["graph"].get("policy") != "none":
            comps.append("CPG (rỗng: thiếu dữ liệu)")
        for d in ev["demo"].get("demos", []):
            comps.append(f"ví dụ {d['function_uid']} (nhãn thật {d['true_label']} -> hiển thị "
                         f"{K.LABEL_WORD_EN[d['displayed_label']] if d['displayed_label'] is not None else 'không'})")
        if ev["demo"].get("diff_block"):
            comps.append("key difference")
        if arm == "B1":
            comps.append(comps_tail)
        comps.append("Answer (0 or 1):")
        K.kv([("Thành phần (theo thứ tự)", " -> ".join(comps)),
              ("Số token (code/CPG/ví dụ/tổng)", f"{ev['tokens']['code']} / {ev['tokens']['graph']} / "
                                                f"{ev['tokens']['demo']} / {ev['tokens']['total']}"),
              ("Số ký tự prompt", f"{len(prompt):,}")])
        path = K.save_prompt(f"grace_{arm}", prompt)
        K.show_text(f"Prompt {arm} (toàn văn: {K.rel(path)})", prompt, args.max_prompt_chars)

        sha = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
        locked = K.find_jsonl(locked_paths(ds, arm), tid) or {}
        same_prompt = locked.get("prompt_sha256") == sha if locked.get("prompt_sha256") else None
        tau = locked_tau(ds, arm)
        K.info(f"Gọi {K.DEMO_MODEL} ... (1 token, đọc logprob của \"1\" và \"0\")")
        res = K.ollama_score(prompt)
        if not res["ok"]:
            K.fail(f"Gọi Ollama thất bại: {res['error']}")
            p = None
        else:
            p = res["p"]
            if res.get("warning"):
                K.warn(res["warning"])
        pred = K.verdict(p, tau)
        p_rep = locked.get("s")
        pred_rep = K.verdict(p_rep, tau)
        if res["ok"]:
            K.kv([("logprob(\"1\") / logprob(\"0\")", f"{res['logprob_1']:.4f} / {res['logprob_0']:.4f}"),
                  ("p = sigmoid(z1 - z0)", K.color(K.fmt_p(p), "b")),
                  ("Ngưỡng tau đã khóa (validation)", tau),
                  (f"Phân loại {K.DEMO_MODEL}", f"{pred}  -> {K.mark(pred, truth)} (nhãn thật {truth})"),
                  ("Thời gian gọi", f"{res['elapsed_s']:.1f} s ({res.get('prompt_eval_count')} token prompt)")])
        K.kv([(f"Báo cáo ({K.REPORT_MODEL})", f"p = {K.fmt_p(p_rep)} -> {pred_rep} {K.mark(pred_rep, truth)}"),
              ("Prompt trùng prompt của báo cáo", {True: K.color("CÓ (cùng SHA-256)", "grn"),
                                                  False: K.color("KHÔNG", "yel"), None: "-"}[same_prompt])])
        demos = ev["demo"].get("demos", [])
        results.append({
            "arm": arm, "description": DESC[arm],
            "demos": [{"id": d["function_uid"], "true_label": d["true_label"], "displayed_label": d["displayed_label"]}
                      for d in demos],
            "b3_pair_id": b3_pair["pair_id"] if arm == "B3" and b3_pair else None,
            "tokens": ev["tokens"], "prompt_file": K.rel(path), "prompt_sha256": sha,
            "same_prompt_as_report": same_prompt,
            "live": {k: res.get(k) for k in ("ok", "logprob_1", "logprob_0", "p", "elapsed_s", "warning", "error")},
            "tau": tau, "pred_live": pred, "p_report": p_rep, "pred_report": pred_rep, "truth": truth,
        })
        if i < len(args.arms):
            K.pause(args.pause)

    K.section("2.8 Tổng hợp 6 cấu hình GRACE")
    rows = []
    for r in results:
        demo = ", ".join(f"{d['id'].split(':')[-1]}->{K.LABEL_WORD_EN[d['displayed_label']]}"
                         for d in r["demos"]) or "-"
        rows.append([r["arm"], demo, K.fmt_p(r["live"]["p"]), r["tau"], f"{r['pred_live']} {K.mark(r['pred_live'], truth)}",
                     K.fmt_p(r["p_report"]), f"{r['pred_report']} {K.mark(r['pred_report'], truth)}", truth])
    K.table(["Arm", "Ví dụ -> nhãn hiển thị", f"p {K.DEMO_MODEL}", "tau", "Phân loại (demo)",
             "p báo cáo 30B", "Phân loại (báo cáo)", "Nhãn thật"], rows)
    out = K.save_json("grace_results.json", {"dataset": ds, "id": tid, "truth": truth, "demo_model": K.DEMO_MODEL,
                                             "report_model": K.REPORT_MODEL, "cpg_file": str(cpg_path),
                                             "cpg_nodes": len(nodes), "cpg_edges": len(edges), "arms": results})
    K.ok(f"Đã lưu kết quả: {K.rel(out)}; prompt: {K.rel(K.PROMPTS)}")


if __name__ == "__main__":
    main()
