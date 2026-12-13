# Bảng ánh xạ Chương → Slide (Bước 1, skill `kltn-defense-slides`)

Phong cách: **trực quan tối giản** (25–40 slide chính, trung vị 20–45 từ/slide, slide sơ đồ/biểu đồ 4–15 từ). Thời lượng mục tiêu 13–14 phút. Header một dòng + đường kẻ mảnh, footer siêu mảnh, bản đồ tiến độ ở mỗi điểm chuyển phần, lớp phủ kết luận cho các kết quả chính, không dùng `\pause`.

| # | File | Loại trang | Mục đích (1 câu) | Thời lượng |
|---|---|---|---|---|
| 1 | 01_title | Bìa | Giới thiệu đề tài | 15 s |
| 2 | 02_lo_trinh | Bản đồ tiến độ (tổng) | Năm chặng của bài nói | 15 s |
| 3 | 03_boi_canh | Chia đôi nét đứt, thẻ số lớn | Bài toán, điểm yếu học sâu, điểm mạnh In-context Learning | 40 s |
| 3b | 03b_grace_tiem_nang | Bốn thẻ số liệu + dải kết luận | Vì sao GRACE là một trong những nghiên cứu nổi bật, là hướng nghiên cứu tiềm năng | 35 s |
| 4 | 04_grace | Sơ đồ 3 module + hình quy trình | Bản chất GRACE | 35 s |
| 5 | 05_grace_thuc_nghiem | Bảng ngắn | Thực nghiệm của bài báo gốc và kết quả F1 | 35 s |
| 6 | 06_khoang_trong_rq | Bảng năm khoảng trống, chi tiết | Năm khoảng trống của thực nghiệm GRACE gốc | 40 s |
| 6b | 06b_cau_hoi_rq | Dải tóm tắt khoảng trống + bảng RQ1–RQ5 | Năm câu hỏi nghiên cứu, cách trả lời từng câu | 45 s |
| 7 | 07_rq_mo_rong | Sơ đồ hai prompt + dải kết luận | Câu hỏi mở rộng RQ6 | 30 s |

Ghi chú: slide `03b` được chèn giữa 03 và 04 nên từ trang 4 trở đi, số trang trong thực tế tăng thêm 1 so với bảng này. Từ trang 8 trở đi, tên file và số trang ở bảng dưới tăng thêm 2 (ví dụ `06_thiet_lap_grace` nay là `08_thiet_lap_grace`), tức là đã kể cả slide `03b`, nên tổng số trang chính tăng thêm 1 so với bản trước.
| 6 | 06_thiet_lap_grace | Bản đồ (chặng 2) + hình | Tái lập trên Qwen3-Coder, 4 arm chính | 10 s + 35 s |
| 7 | 07_giao_thuc_kiem_dinh | Công thức + quy tắc | Đọc CI 95% với biên δ | 30 s |
| 8 | 08_rq1_tai_lap | Bảng trần → lớp phủ | RQ1 không tái lập được | 25 s + 10 s |
| 9 | 09_rq3_do_thi | Bảng ngắn | RQ3 CPG không giúp xếp hạng | 25 s |
| 10 | 10_rq4_dich_chuyen | Biểu đồ | RQ4 ví dụ chỉ dịch chuyển điểm | 25 s |
| 11 | 11_rq2_dao_nhan | Thẻ số lớn | Chỉ đảo nhãn đã đổi dự đoán | 25 s |
| 12 | 12_rq2_tach_ma_nhan | Bảng ngắn | Tác động đi qua nhãn, không qua mã | 25 s |
| 13 | 13_rq5_cap_doi_lap | Hình + chia đôi | RQ5 cặp đối lập không hơn B2 | 30 s |
| 14 | 14_suplr_commit | Biểu đồ | Mô hình chỉ dùng mã phụ thuộc commit | 30 s |
| 15 | 15_tong_ket_chandoan | Chia đôi | Cầu nối sang LAVE | 25 s |
| 16 | 16_y_tuong_lave | Bản đồ (chặng 3) + sơ đồ luồng | Từ đảo nhãn đến ý tưởng LAVE | 10 s + 35 s |
| 17 | 17_vi_du_minh_hoa | Hình 4.1 (case study) | Một hàm cụ thể qua hai nhánh | 35 s |
| 18 | 18_kien_truc_tong_quan | Sơ đồ tổng quan | Hai nhánh, 149 biến | 30 s |
| 19 | 19_nhanh_ma_nguon | Phóng to: Hình 4.3 | SRC-34 | 25 s |
| 20 | 20_nhanh_grace | Phóng to: công thức | 14 lượt → 10 điểm → 3 độ nhạy | 30 s |
| 21 | 21_bo_gop_khoa | Phóng to: luồng khóa | Hồi quy logistic, khóa trên validation | 25 s |
| 22 | 22_ket_qua_chinh | Bản đồ (chặng 4) + biểu đồ trần → lớp phủ | LAVE dẫn đầu | 10 s + 20 s + 10 s |
| 23 | 23_lave_vs_pqve | Bảng 3 hàng | Bằng chứng hiệu quả so với PQVE | 40 s |
| 24 | 24_bo_tich_tuong_tac | Bảng trần → lớp phủ | Vì sao giữ 102 tích | 30 s + 15 s |
| 25 | 25_nham_lan | Thẻ số liệu | LAVE sửa được gì so với PQVE | 25 s |
| 26 | 26_bo_nhom_tin_hieu | Biểu đồ trần → lớp phủ | Đảo nhãn là tín hiệu rõ nhất | 20 s + 10 s |
| 27 | 27_chi_phi_do_tin_cay | Ba cột nét đứt | Chi phí, chồng lấn commit, test đã xem | 45 s |
| 28 | 28_ket_luan | Bản đồ (chặng 5) + bảng RQ | Trả lời RQ1–RQ6 | 10 s + 35 s |
| 29 | 29_han_che | Ba thẻ | Ba hạn chế trung thực nhất | 25 s |
| 30 | 30_huong_phat_trien | Ba thẻ | Ba hướng tiếp theo | 25 s |
| 31 | 31_cam_on | Bìa | Cảm ơn | 10 s |
| D | 32_du_phong | Dự phòng | Đối sánh nghiên cứu liên quan, ma trận nhầm lẫn đầy đủ, Phụ lục A–C | Q&A |
| R | 33_tai_lieu_tham_khao | Nguồn | [1]–[21] | Q&A |

## Phân giỏ

- **Lên slide:** khoảng trống, RQ, sơ đồ tái lập, quy tắc đọc CI, các bảng Δ rút gọn ≤ 5 cột, Hình 4.1, sơ đồ kiến trúc và ba trang phóng to, bảng LAVE–PQVE, chuỗi PQVE → LAVE-47 → LAVE, hạn chế, hướng phát triển.
- **Chuyển vào lời nói (`script.md`):** lý do chọn Qwen3-Coder, cách làm sạch dữ liệu, cách đọc biên δ, diễn giải từng chênh lệch, lý do giữ 102 tích, các hướng phát triển phụ.
- **Đẩy sang dự phòng / Q&A:** bảng đối sánh với EnStack và mô hình trên mã, ma trận nhầm lẫn 9 cột, đối chiếu bài báo–mã nguồn–tái lập, làm sạch train, pool `B3`, nguồn trích dẫn.
