# Refactor slide theo góp ý của thầy (10/12/2026), bản đã thực hiện

Quyết định đã chốt: LAVE là trọng tâm nhưng chẩn đoán vẫn đủ 7 trang, tối đa 24 trang chính, bỏ trang mục lục và các trang bản đồ tiến độ, Kiến thức nền tách sang tệp riêng `nen.pdf` có liên kết, giữ nguồn `[n]` và template.

Trước: 43 trang chính. Sau: **24 trang chính**, lời dẫn khoảng 1.350 từ.

## Cấu trúc tệp

- `preamble.tex`: phần khai báo dùng chung cho hai bộ slide.
- `main.tex` → `main.pdf`: 24 trang chính, kết thúc ở trang Cảm ơn.
- `nen.tex` → `nen.pdf` (31 trang): mục lục bấm được, N0–N17 (trang 2–21), bảng bổ sung (trang 22–29), nguồn trích dẫn (trang 30–31). Các trang nguồn nằm ở `nen_slides/`.
- `slides/_cu/`: các file slide cũ trước refactor, không còn được dùng.

## 24 trang chính

| # | Trang | Lấy từ (file cũ) |
|---|---|---|
| 1 | Tiêu đề (tên đề tài cỡ lớn) | 01 |
| 2 | Phát hiện lỗ hổng ở cấp hàm | 03, 03b |
| 3 | GRACE: thêm ví dụ và đồ thị vào prompt | 04, 05 |
| 4 | Cách đánh giá gốc còn bỏ ngỏ ba điều | 06 |
| 5 | Sáu câu hỏi nghiên cứu | 06b, 07 |
| 6 | Tái lập GRACE trên Qwen3-Coder | 08 |
| 7 | Cách đọc kết quả (bốn mức CI) | 09 |
| 8 | RQ1, RQ3: đồ thị và ví dụ không làm xếp hạng tốt hơn | 10, 11 |
| 9 | RQ4: ví dụ chỉ dịch chuyển điểm | 12 |
| 10 | RQ2: LLM phản ứng mạnh với nhãn của ví dụ | 13, 14 |
| 11 | RQ5: cặp ví dụ đối lập không hơn một ví dụ | 15 |
| 12 | Bộ phân loại trên mã phụ thuộc trùng lặp commit | 16 |
| 13 | Từ chẩn đoán đến ý tưởng LAVE | 17, 18 |
| 14 | **Khác biệt của LAVE so với GRACE** | mới |
| 15 | Kiến trúc LAVE | 20, 21 |
| 16 | Tín hiệu mới: độ nhạy của điểm với nhãn | 22, 23 |
| 17 | Một hàm cụ thể | 19 |
| 18 | LAVE cao nhất ở cả ba chỉ số | 24 |
| 19 | LAVE vượt PQVE ở AUROC và MCC | 25 |
| 20 | LAVE sửa được gì so với PQVE | 27 |
| 21 | Tín hiệu có ích nhất: phản ứng khi đảo nhãn | 26, 28 |
| 22 | Trả lời sáu câu hỏi | 30 |
| 23 | Hạn chế và hướng phát triển | 29, 31, 32 |
| 24 | Cảm ơn | 33 |

Không còn trang nào sau trang Cảm ơn trong `main.pdf`. Các bảng bổ sung và nguồn trích dẫn đã chuyển sang `nen.pdf`.
