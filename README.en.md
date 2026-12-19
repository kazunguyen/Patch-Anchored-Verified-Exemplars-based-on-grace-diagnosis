# PAVE

**Patch-Anchored Verified Exemplars** (report name: *Similarity-Gated Clean Contrastive Demo-First RAG*)

Science project (INT3131), VNU University of Engineering and Technology. Title: *Reproducing and diagnosing GRACE, and rebuilding demonstrations from verified patches for LLM-based source code vulnerability detection*.

[Tiếng Việt](README.md) | **English**

PAVE improves GRACE for C/C++ function-level vulnerability detection with an LLM, without any extra training. It only changes how the prompt is built: the demonstration is a verified vulnerability-fix pair, placed before the target function, and used only when it is close enough to the target. The full configuration is `CB-df-gated`; the base branch is `P0-df`. This repository isolates PAVE from [grace-diagnosis-and-lave](https://github.com/kazunguyen/grace-diagnosis-and-lave) (GRACE reproduction and the LAVE method) and keeps the full commit history.

## Layout

| Folder | Role |
|---|---|
| `GRACE/` | Foundation: GRACE reproduction, prompt builder, bootstrap deltas, B3v2 pair evidence, `shared/` (locked runtime, diagnostic kit) |
| `evaluating/` | Shared evaluation code: metrics, bootstrap, model comparison, report facts |
| `GRACE_CalibratedRAG/` | PAVE code and results: pair cleaning, CAR-RAG rule cards and diagnostics, pilot, P0-df full validation and test, `clean_contrastive_df/` (CB-df, CB-df-diff, CB-df-gated) |
| `demo/` | Live demo with Ollama `qwen3.5:4b` on one test function, see [demo/README.md](demo/README.md) (Vietnamese) |
| `REPORT-LATEX-SIMILARITY-GATED-DF/` | Science-project report on PAVE (LaTeX, Vietnamese) |
| `SLIDES-LATEX-PAVE/` | Project presentation slides (xelatex) |
| `worklogs-kltn/` | GRACE experiment worklog |

## Data outside git

`GRACE/output/` is git-ignored. The files PAVE code reads (about 400 MB) are copied into this folder on the original machine and checked with `sha256sum -c PAVE_DATA.sha256`. They include `frozen_inputs/inputs.parquet` (labels, donor sources), `local_full/donor_bank/`, `local_full/*/embedding_cache/` and `research_freeze_20261101/*` except `donors.jsonl` (5.3 GB, regenerate with `GRACE/freeze_research_data.py`). A fresh clone from GitHub does not contain them.

## Test results (AUROC)

| | Devign | ReVeal |
|---|---:|---:|
| B2 (GRACE) | 0.5305 | 0.5662 |
| P0-df | 0.5714 | 0.6351 |
| PAVE (CB-df-gated) | 0.5704 | 0.6611 |

PAVE minus P0-df: Devign −0.0011 [−0.0173, +0.0146], ReVeal +0.0260 [+0.0052, +0.0482] (95% CI, paired group bootstrap, 5,000 draws).

## Origin

Split from branch `exp/calibrated-rule-rag` of grace-diagnosis-and-lave, with history from the first commit. LAVE, PQVE and the LAVE report and slides are removed from the tree but remain in history, for example `git show 156f435:LAVE/README.md`. LAVE-related scripts in `evaluating/` need LAVE outputs and do not run here.
