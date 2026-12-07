# Báo cáo làm sạch tập cặp lỗi–vá Devign (Bước 1b)

Báo cáo này ghi lại quy trình trích xuất, kiểm định ngữ nghĩa từng diff và kiểm định đối kháng (Zero-Defect Gate) đối với tập cặp lỗi–vá của bộ dữ liệu **Devign** (split `train`) trong `GRACE_CalibratedRAG/devign_pair_cleaning/`.

## 1. Phạm vi và Quy trình 3 Giai đoạn

1. **Nguồn đầu vào (`7.280` cặp):** Hợp nhất `219` cặp B3v2 cũ ([devign_pairs.jsonl](../../GRACE/output/b3v2/pairs/devign_pairs.jsonl)) và `7.061` bản ghi `PAIR_EXTRACTED_REVIEW_REQUIRED` khôi phục từ commit GitHub gốc ([devign_patched_candidates.jsonl](../../GRACE/output/b3v2/recovery/devign_patched_candidates.jsonl)).
2. **Giai đoạn 1 — Lọc cấu trúc & rò rỉ ([step1_extract_candidates.py](scripts/step1_extract_candidates.py)):**
   - Loại `192` cặp: `94` hàm kiểm thử (`test_harness`), `57` cặp trùng mã nguồn với tập `validation`/`test` (`validation_or_test_code_overlap`), và `41` bản trích xuất macro `##`/`#include`/đa hàm lỗi.
   - Giữ lại **`7.088` ứng viên** trong `output/stage1_candidates.jsonl` (bao gồm `90/91` ID của `accepted_devign.jsonl` cũ; 1 cặp cũ bị loại vì là hàm kiểm thử).
3. **Giai đoạn 2 — Kiểm định ngữ nghĩa trực tiếp từng diff ([stage2_verdicts.jsonl](output/stage2_verdicts.jsonl)):**
   - Chốt phạm vi kiểm định tại **`1.536` cặp đầu tiên** gồm toàn bộ `215/215` cặp B3v2 cũ và `1.321` cặp commit recovery đầu tiên (`361 keep`, `1.123 reject`, `52 borderline`). `5.552` cặp còn lại vượt ngân sách token kiểm định thủ công được ghi nhận ở trạng thái `not_reviewed_beyond_budget`.
   - Đối soát `90` cặp `accepted_devign.jsonl` qua Giai đoạn 1: giữ `21`, chuyển `borderline` `10`, loại `59` (các thay đổi phi bảo mật/refactor API/xử lý lỗi thông thường).
4. **Giai đoạn 3 — Kiểm định đối kháng & Zero-Defect Gate ([step3_verify_clean_pool.py](scripts/step3_verify_clean_pool.py)):**
   - Loại thêm `13` cặp: `9` cặp trùng `vulnerable_id` giữa tập commit-recovery và tập B3v2 cũ, `3` cặp chứa `#if 0`/macro continuation, `1` cặp trùng `validation`/`test` sau khi chuẩn hóa bỏ chú thích (`commit_c11d3634b07b4aa71f75478aa1bcb63b0c22e030_devign_train_5063`).
   - Chuyển `23` cặp trích xuất cụt / mất cân bằng ngoặc `{}` sang `borderline`.
   - **Đầu ra cuối cùng (`invariants_passed = true` trong [cleaning_stats.json](output/cleaning_stats.json)):** **`325` cặp sạch** ([clean_devign_pairs.jsonl](output/clean_devign_pairs.jsonl)), `75` cặp `borderline`, `1.136` cặp `rejected`.

## 2. Phân bố 325 cặp sạch theo 14 nhóm CWE

| Nhóm lỗ hổng (`vuln_category`) | Mã CWE chuẩn hóa | Số cặp |
|---|---|---:|
| `bounds_check` | `CWE-125/787` | 91 |
| `input_or_type_validation` | `CWE-20/843` | 39 |
| `integer_overflow_signedness` | `CWE-190/195/681` | 39 |
| `memory_resource_leak` | `CWE-401/772` | 34 |
| `null_pointer_dereference` | `CWE-476` | 31 |
| `uninitialized_memory` | `CWE-457/908` | 23 |
| `buffer_size_or_unsafe_copy` | `CWE-119/120/131` | 18 |
| `use_after_free_double_free` | `CWE-416/415` | 11 |
| `auth_access_or_path_validation` | `CWE-22/285/862` | 9 |
| `error_return_check` | `CWE-252/703` | 8 |
| `infinite_loop_resource_exhaustion` | `CWE-835/400` | 8 |
| `off_by_one_boundary` | `CWE-193` | 7 |
| `concurrency_race_or_locking` | `CWE-362/667` | 6 |
| `format_string_or_injection` | `CWE-134/78/89` | 1 |
| **Tổng cộng** | | **325** |
