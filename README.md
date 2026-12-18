# PAVE

**Patch-Anchored Verified Exemplars** (tên trong báo cáo: *Similarity-Gated Clean Contrastive Demo-First RAG*)

**Tiếng Việt** | [English](README.en.md)

PAVE cải tiến GRACE trong phát hiện lỗ hổng hàm C/C++ bằng LLM mà không huấn luyện thêm gì, chỉ đổi cách dựng prompt: ví dụ minh họa là cặp lỗi–vá đã kiểm chứng, đặt trước hàm đích, và chỉ dùng khi đủ giống hàm đích. Cấu hình đầy đủ là `CB-df-gated`, nhánh nền là `P0-df`. Thư mục này tách riêng phần của PAVE khỏi kho khóa luận gốc [grace-diagnosis-and-lave](https://github.com/kazunguyen/grace-diagnosis-and-lave) và giữ nguyên lịch sử commit.

## Cấu trúc

| Thư mục | Vai trò |
|---|---|
| `GRACE/` | Nền tảng: bản tái lập GRACE, prompt builder, đo hiệu số bootstrap, bằng chứng cặp B3v2, `shared/` (runtime khóa, bộ chẩn đoán) |
| `evaluating/` | Mã đánh giá dùng chung: chỉ số, bootstrap, so sánh mô hình, số liệu cho báo cáo |
| `GRACE_CalibratedRAG/` | Mã và kết quả của PAVE (xem bên dưới) |
| `REPORT-LATEX-SIMILARITY-GATED-DF/` | Báo cáo LaTeX về PAVE |
| `SLIDES-LATEX-PAVE/` | Khung slide (xelatex, build được, nội dung cần dàn lại) |
| `worklogs-kltn/` | Nhật ký thực nghiệm GRACE |

### `GRACE_CalibratedRAG/`

Mỗi thư mục con có `scripts/` và `output/`.

1. `devign_pair_cleaning/`, `reveal_pair_cleaning/`: làm sạch kho cặp lỗi–vá (162 cặp ReVeal, 325 cặp Devign).
2. `rule_rag/`, `diagnostics_rq2_rq4/`: nhánh thẻ quy tắc CAR-RAG và chẩn đoán đảo dấu nhãn, kết quả âm tính trên Devign.
3. `pilot/`: Pilot 500 hàm mỗi bộ dữ liệu, chọn ra P0-df.
4. `full_validation/`, `full_test/`: P0-df trên toàn split validation (khóa ngưỡng) và split test.
5. `clean_contrastive_df/`: CB-df, CB-df-diff, CB-df-gated. Chạy theo thứ tự `build_and_push_cb_*` rồi `evaluate_cb_*` cho pilot, full_val, full_test, sau đó `bootstrap_cb_*`.

## Dữ liệu cần có ngoài git

`GRACE/.gitignore` loại `GRACE/output/` khỏi git. Các tệp mà mã PAVE đọc (khoảng 400 MB) đã được chép sẵn vào thư mục này trên máy gốc và kiểm tra bằng:

```
sha256sum -c PAVE_DATA.sha256
```

Gồm `frozen_inputs/inputs.parquet` (nhãn, ví dụ nguồn), `local_full/donor_bank/`, `local_full/*/embedding_cache/` và `research_freeze_20261101/*` (trừ `donors.jsonl`, 5,3 GB, chỉ cần khi chạy lại khâu dựng cặp ứng viên, sinh lại bằng `GRACE/freeze_research_data.py`). Clone mới từ GitHub sẽ không có các tệp này.

## Chạy LLM

Qwen3-Coder-30B-A3B-Instruct (Q4_K_M) chạy trên Kaggle 2 × Tesla T4. Hợp đồng runtime nằm ở `GRACE/shared/kaggle_workflow/inference_runtime_lock.json`. Mỗi bước có script `build_and_push_*` dựng bundle và đẩy lên Kaggle, `evaluate_*` chấm lại từ bản ghi dự đoán.

## Kết quả chính (split test)

| | Devign AUROC | ReVeal AUROC |
|---|---:|---:|
| B2 (GRACE) | 0,5305 | 0,5662 |
| P0-df | 0,5714 | 0,6351 |
| PAVE (CB-df-gated) | 0,5704 | 0,6611 |

PAVE so với P0-df: Devign −0,0011 [−0,0173; +0,0146], ReVeal +0,0260 [+0,0052; +0,0482] (CI 95%, bootstrap ghép cặp theo nhóm, 5.000 lượt). Chi tiết và hạn chế nằm trong báo cáo.

## Nguồn gốc

Tách từ nhánh `exp/calibrated-rule-rag` của kho khóa luận, đủ lịch sử từ commit đầu tiên. Phần LAVE, PQVE, báo cáo và slide của khóa luận gốc đã bị gỡ khỏi cây thư mục nhưng vẫn xem được trong lịch sử, ví dụ `git show 156f435:LAVE/README.md`. Các tập lệnh trong `evaluating/` liên quan đến LAVE cần kết quả LAVE nên không chạy được ở đây.
