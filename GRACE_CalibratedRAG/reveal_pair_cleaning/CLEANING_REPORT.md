# Báo cáo làm sạch tập cặp lỗi–vá ReVeal (Bước 1)

Báo cáo này ghi lại toàn bộ quy trình trích xuất lại, kiểm định ngữ nghĩa 100% trên diff mã nguồn và kiểm định đối kháng (adversarial audit) đối với tập cặp đối lập của bộ dữ liệu **ReVeal** (split `train`), phục vụ hướng thí nghiệm độc lập **Calibrated Abstract-Rule RAG** trên nhánh `exp/calibrated-rule-rag`.

## 1. Động cơ làm sạch

Trong pipeline `GRACE/B3v2`, do metadata của ReVeal không có `commit_id`, 237 cặp trong [accepted_reveal.jsonl](../../GRACE/B3v2/evidence/pairs/accepted_reveal.jsonl) được dựng bằng truy xuất tương đồng (CodeT5 whitening + `0.7 Jaccard + 0.3 AST`) rồi lọc bằng luật token heuristic (`key_difference.py` và `review_sim.py`). Kiểm tra thực tế cho thấy nguồn dữ liệu này tồn tại năm nhóm lỗi nghiêm trọng nếu dùng để chưng cất thẻ tri thức an ninh:

1. **Cặp giả từ chỉ thị `# line`:** 31 cặp (13,1% tập cũ) có mã nguồn C/C++ giống hệt nhau 100% sau khi loại bỏ các chỉ thị dòng sinh tự động `# line <N> "./asn1/h225/h225.cnf"`, nhưng vẫn bị gán nhãn `constant_changed` (CWE-131/193).
2. **Hàm kiểm thử đơn vị (unit/browser test):** 4 cặp lọt qua bộ lọc cũ (ví dụ ghép hai test case khác nhau `IN_PROC_BROWSER_TEST_F(..., SameOrigin_Http)` và `IN_PROC_BROWSER_TEST_F(..., Navigate_Both)` vì bộ tách tên hàm dừng ở macro đầu tiên).
3. **Vô hiệu hóa mã chết / vượt ngân sách chỉnh sửa:** 1 cặp chỉ bọc `#if 0 ... #endif` và 1 cặp vượt ngưỡng thay đổi tối thiểu.
4. **Nhiễu ngữ nghĩa và gán sai CWE:** Luật regex `if (!...)` gán nhầm kiểm tra quyền sở hữu (`if (!ispidowner(sid))`) hay cảnh báo chính sách (`if (!policy_exists(...))`) thành `null_check` (CWE-476); các bản tái cấu trúc API, xóa kiểm tra an toàn hoặc đổi ngưỡng bộ lọc video không liên quan bảo mật vẫn lọt qua; đồng thời nhiều bản trích xuất đa hàm bị lỗi từ parser gốc của ReVeal (chứa nối macro `##` hoặc nhiều hàm ghép liền nhau) bị nhận nhầm là bản vá đơn hàm.
5. **Bỏ sót cặp vá thật (false negatives):** Một số bản vá an ninh rõ ràng (như `len -= cut;` sửa thành `len -= cut + 1;` trong `reveal:train:18`, hay vá `strdup` thành `fstrndup`, vá lỗi injection trong `mysqldump`) bị `review_sim.py` cũ loại oan vì rơi vào nhóm `code_modified`, `argument_changed`, `statement_added` hoặc `call_added`.

## 2. Quy trình 3 giai đoạn và kết quả phễu lọc

Dữ liệu đầu vào lấy từ kho donor đã khử rò rỉ với validation/test ([reveal_new_bank.jsonl](../../GRACE/output/local_full/donor_bank/reveal_new_bank.jsonl)), gồm **17.636** hàm train (**1.522** hàm có lỗ hổng `target = 1` và **16.114** hàm không có lỗ hổng `target = 0`).

### Tổng hợp phễu lọc (từ [cleaning_stats.json](output/cleaning_stats.json))

| Giai đoạn | Số lượng vào | Loại / Chuyển trạng thái | Số lượng giữ lại | Script / Tệp ghi nhận |
|---|---:|---|---:|---|
| Nguồn ban đầu (`reveal_new_bank.jsonl`, `target = 1`) | 1.522 | — | 1.522 | [reveal_new_bank.jsonl](../../GRACE/output/local_full/donor_bank/reveal_new_bank.jsonl) |
| **Giai đoạn 1 — Lọc cấu trúc & ghép cặp toàn cục** | 1.522 | Loại **741**: không có đối ứng $\ge 0{,}85$ (435), vượt ngưỡng sửa (141), hàm test (101), khác tên hàm (31), trùng hệt sau bỏ `#line` (31), `#if 0` thuần (1), trùng `patched_id` (1) | **781** ứng viên | [step1_extract_candidates.py](scripts/step1_extract_candidates.py), [stage1_structural_audit.jsonl](output/stage1_structural_audit.jsonl) |
| **Giai đoạn 2 — Kiểm định ngữ nghĩa 100% từng cặp** | 781 | Loại **522** (refactor API FFmpeg/libvpx/QEMU/U_CALLCONV, đổi kiểu bit-depth, sửa bug phi bảo mật, đảo chiều bảo mật); chuyển **85** vào `borderline` (thiếu ngữ cảnh ngoài hàm) | **174** (`keep`, `high`) | [stage2_verdicts.jsonl](output/stage2_verdicts.jsonl), 23 tệp trong [review_batches/](output/review_batches/) |
| **Giai đoạn 3 — Kiểm định đối kháng & chuẩn hóa chéo** | 174 | Loại thêm **10** cặp lỗi ẩn; chuyển **2** cặp sang `borderline` để đồng bộ tiêu chuẩn giữa các batch; chuẩn hóa nhãn **1** cặp | **162** cặp sạch | [adversarial_overrides.json](output/adversarial_overrides.json), [step3_verify_clean_pool.py](scripts/step3_verify_clean_pool.py) |

### Chi tiết các lỗi phát hiện thêm ở Giai đoạn 3 (Kiểm định đối kháng)

Khi rà soát toàn bộ 174 cặp giữ lại kèm kiểm tra cân bằng ngoặc `{}` và truy xuất định nghĩa hàm phụ trợ trong kho donor:

1. **Loại 7 bản trích xuất hỏng đa hàm / nhân bản phiên bản:**
   - 6 cặp cùng tên `mode` (`reveal_clean_2349_10395`, `4237_11534`, `5429_17528`, `6978_16388`, `7622_17982`, `14420_16412`) thực chất bị parser gốc của ReVeal nuốt cả macro `EVP_aes_##keylen##_##mode` (`##` token pasting), chỉ thị `#include` và toàn bộ phần thân nhiều hàm trong tệp `e_aes.c` của OpenSSL (dài 21.867–33.064 ký tự, không kết thúc bằng dấu `}`).
   - 1 cặp `reveal_clean_5839_12447` (`SPL_METHOD(SplFileObject,func_name)`) bị trích xuất dính macro `FileFunction(func_name)` cùng nhiều phương thức liên tiếp (8.201 ký tự), đồng thời trùng nội dung vá với cặp đơn hàm sạch `reveal_clean_12602_6918` (`SPL_METHOD(SplFileObject,fread)`, 704 ký tự).
2. **Loại 3 cặp dương tính giả về rò rỉ bộ nhớ (`rfc822_parser_deinit`):**
   - Các cặp `reveal_clean_485_396`, `12216_16340`, `13640_7344` ban đầu được giữ với lý do thêm `rfc822_parser_deinit(&parser)` để tránh rò rỉ bộ nhớ. Khi kiểm tra trực tiếp định nghĩa hàm `rfc822_parser_deinit` tại `reveal:train:14593` trong `reveal_new_bank.jsonl`, hàm này chỉ chạy `i_assert(ctx->data <= ctx->end)` và gán `ctx->data = ctx->end = NULL`, hoàn toàn không cấp phát hay giải phóng bộ nhớ.
3. **Chuẩn hóa nhất quán giữa các batch:**
   - Chuyển `reveal_clean_11376_12451` (HarfBuzz `FLAG_SAFE`) và `reveal_clean_4445_5659` (JBIG2 đổi `int` sang `uint32_t`) sang `borderline` để thống nhất cùng các ca anh em vốn đã đặt ở `borderline` do thiếu định nghĩa macro/struct ngoài hàm.
   - Đồng bộ phân loại `reveal_clean_3975_899` (`rb_dlhandle_sym`, đổi `StringValuePtr` sang `SafeStringValuePtr`) về nhóm `auth_access_or_path_validation` (`CWE-22/285/862`) cùng với `reveal_clean_7958_226`.

## 3. Đối chiếu với 237 cặp cũ trong `accepted_reveal.jsonl`

| Trạng thái xử lý đối với 237 cặp cũ | Số cặp | Tỷ lệ |
|---|---:|---:|
| Giữ lại trong tập sạch cuối cùng (`clean_reveal_pairs.jsonl`) | 106 | 44,7% |
| Chuyển sang `borderline_reveal_pairs.jsonl` (cần ngữ cảnh ngoài hàm) | 37 | 15,6% |
| Loại ở Giai đoạn 2 (refactor, sửa bug phi bảo mật, đổi thông số, v.v.) | 53 | 22,4% |
| Loại ở Giai đoạn 1 — trùng hệt sau khi bỏ chỉ thị `#line` | 31 | 13,1% |
| Loại ở Giai đoạn 1 — hàm unit/browser test | 4 | 1,7% |
| Loại ở Giai đoạn 3 — trích xuất đa hàm hỏng (`mode` / `SplFileObject`) | 4 | 1,7% |
| Loại ở Giai đoạn 1 — `#if 0` thuần (1) và vượt ngân sách sửa (1) | 2 | 0,8% |
| **Tổng cộng đối soát** | **237** | **100,0%** |

Ngoài **106** cặp sạch giữ lại từ nguồn cũ, quy trình mới đã **khôi phục thêm 56 cặp lỗi–vá sạch** từ phần còn lại của tập train ReVeal (trước đây bị `review_sim.py` loại nhầm), nâng tổng số tập sạch cuối cùng lên **162 cặp** (gồm **147** cặp từ nhánh `debian` và **15** cặp từ nhánh `chrome`).

## 4. Phân bố tập sạch cuối cùng theo nhóm lỗ hổng (162 cặp)

| Nhóm lỗ hổng (`vuln_category`) | Mã CWE chuẩn hóa | Số cặp | Tỷ lệ |
|---|---|---:|---:|
| `input_or_type_validation` | `CWE-20/843` | 28 | 17,3% |
| `integer_overflow_signedness` | `CWE-190/195/681` | 24 | 14,8% |
| `bounds_check` | `CWE-125/787` | 21 | 13,0% |
| `buffer_size_or_unsafe_copy` | `CWE-119/120/131` | 16 | 9,9% |
| `auth_access_or_path_validation` | `CWE-22/285/862` | 15 | 9,3% |
| `infinite_loop_resource_exhaustion` | `CWE-835/400` | 13 | 8,0% |
| `null_pointer_dereference` | `CWE-476` | 11 | 6,8% |
| `use_after_free_double_free` | `CWE-416/415` | 11 | 6,8% |
| `uninitialized_memory` | `CWE-457/908` | 8 | 4,9% |
| `format_string_or_injection` | `CWE-134/78/89` | 5 | 3,1% |
| `error_return_check` | `CWE-252/703` | 4 | 2,5% |
| `off_by_one_boundary` | `CWE-193` | 3 | 1,9% |
| `memory_resource_leak` | `CWE-401/772` | 2 | 1,2% |
| `concurrency_race_or_locking` | `CWE-362/667` | 1 | 0,6% |
| **Tổng cộng** | | **162** | **100,0%** |

## 5. Kiểm định bất biến tự động (Zero-Defect Gate)

Script [step3_verify_clean_pool.py](scripts/step3_verify_clean_pool.py) chạy kiểm tra tự động sau mỗi lần tạo tệp đầu ra và đã đạt `invariants_passed = true` trên toàn bộ 162 cặp sạch:

- **100% bao phủ kiểm định:** Tất cả 781 ứng viên Giai đoạn 1 đều có phán quyết tương ứng trong Giai đoạn 2/3 (0 thiếu, 0 thừa).
- **Không rò rỉ dữ liệu đánh giá:** 100% `vulnerable_id` và `patched_id` mang tiền tố `reveal:train:`, tồn tại trong `reveal_new_bank.jsonl` với đúng nhãn (`target == 1` và `target == 0`) và khớp `SHA-256` nguyên bản từng byte.
- **Không trùng lặp:** 0 trùng `vulnerable_id`, 0 trùng `patched_id`, 0 trùng cặp `(before_raw_sha256, after_raw_sha256)`.
- **Không nhiễu định dạng và trích xuất:** 0 cặp giống nhau sau chuẩn hóa token, 0 diff chứa chỉ thị `#line` hoặc `#if 0`, 0 hàm unit test, 0 khối đa hàm lỗi (`##`, `#include`, `\ {` hoặc cụt ngoặc `}`).
- **Tính nhất quán phân loại:** 100% cặp sạch có `same_function_patch = true`, `clear_security_fix = true`, `self_contained = true`, thuộc đúng 1 trong 14 nhãn hợp lệ và có tóm tắt cơ chế sửa lỗi cụ thể.

## 6. Ví dụ minh họa

### Các cặp sạch tiêu biểu (bao gồm cả cặp khôi phục mới)
- `reveal_clean_18_8821` (`voutf`, `off_by_one_boundary` / `CWE-193`, khôi phục mới): Sửa `len -= cut;` thành `len -= cut + 1;` cho khớp với bước dịch con trỏ `ptr += cut + 1;`, tránh lệch độ dài tích lũy gây đọc tràn bộ đệm.
- `reveal_clean_15104_12110` (`tm_adopt`, `auth_access_or_path_validation` / `CWE-22/285/862`, sửa phân loại từ `null_check` cũ): Thêm kiểm tra `if (!ispidowner(sid)) return (TM_EPERM);` sau `getsid(pid)` để chặn chiếm quyền tiến trình không thuộc sở hữu.
- `reveal_clean_17123_13226` (`tipc_nl_compat_link_dump`, `buffer_size_or_unsafe_copy` / `CWE-119/120/131`, khôi phục mới): Thay `strcpy` không giới hạn bằng `nla_strlcpy(..., TIPC_MAX_LINK_NAME)`.
- `reveal_clean_6842_9968` (`mime_parser_parse`, `input_or_type_validation` / `CWE-20/843`): Từ chối khoảng trắng trước dấu `:` trong tên trường HTTP bằng `PARSE_RESULT_ERROR` để chống HTTP request smuggling.
- `reveal_clean_15552_13617` (`rds_inc_info_copy`, `uninitialized_memory` / `CWE-457/908`, khôi phục mới): Khởi tạo `minfo.flags = 0;` trước khi `rds_info_copy` sao chép struct từ stack nhân Linux ra không gian người dùng.

### Các cặp nhiễu điển hình đã bị loại bỏ
- **31 cặp ASN.1 `#line` giả** (ví dụ `reveal:train:9122 -> reveal:train:17064`): Mã nguồn C giống hệt nhau 100%, chỉ khác số dòng trong chú thích `# line 881` so với `# line 893`.
- **Hàm test ghép nhầm** (`reveal:train:2769 -> reveal:train:16411`): Hai bài kiểm thử Chrome khác nhau (`SameOrigin_Http` và `Navigate_Both`) bị ghép qua macro `IN_PROC_BROWSER_TEST_F`.
- **Trích xuất hỏng đa hàm** (`reveal:train:2349 -> reveal:train:10395`): Khối mã dài 32.962 ký tự bắt đầu từ macro `EVP_aes_##keylen##_##mode` và kéo theo nhiều hàm của OpenSSL.
- **Đảo chiều bảo mật** (`reveal_clean_6155_3381`, `reveal_clean_13174_2357`): Phía `patched` lại xóa bỏ lời gọi `slurm_add_slash_to_quotes` khi ghép chuỗi SQL.
- **Dương tính giả phụ trợ** (`reveal_clean_12216_16340`): Hàm `rfc822_parser_deinit` không giải phóng bộ nhớ mà chỉ kiểm tra `i_assert` và gán con trỏ về `NULL`.
