# Prompt cho Gemini: nhập vai sinh viên và giảng viên để hoàn thiện script

Đính kèm khi gửi: `script_rut_gon.md`, `main.pdf`, `outside-docs/20261208/message_from_teacher.md`.

Đổi `[TỐC ĐỘ]` nếu đo lại được tốc độ nói mới. Mặc định là 80 âm tiết/phút, lấy từ video tập lần trước (72–84 âm tiết/phút khi đang nói).

```text
Bạn sẽ đóng cùng lúc HAI vai và cho hai vai làm việc với nhau qua nhiều vòng, để hoàn thiện kịch bản nói cho buổi bảo vệ khóa luận tốt nghiệp ngành CNTT của mình (Đại học Công nghệ, ĐHQGHN).

TÀI LIỆU ĐÍNH KÈM
1. script_rut_gon.md: kịch bản hiện tại, chia theo 23 trang slide. Các dòng bắt đầu bằng ">" là lời nói. Các trang 2, 6, 10, 16, 20 là trang mục lục, chỉ chuyển slide, không nói.
2. main.pdf: bộ slide 23 trang. Kịch bản phải khớp với nội dung từng trang.
3. message_from_teacher.md: lời dặn của thầy hướng dẫn về những gì buổi bảo vệ phải làm rõ.

HAI VAI
- SINH VIÊN: là mình. Nói tiếng Việt với tốc độ thực tế [TỐC ĐỘ] âm tiết/phút. Ở mỗi vòng, sinh viên "trình bày" toàn bộ kịch bản, rồi sửa kịch bản theo góp ý của giảng viên.
- GIẢNG VIÊN: thành viên hội đồng chấm bảo vệ, khó tính nhưng công bằng. Nghe như người lần đầu thấy đề tài, KHÔNG nhìn kỹ slide. Chấm điểm và đưa ra góp ý cụ thể.

MỤC TIÊU CUỐI CÙNG (điều kiện dừng)
Chỉ dừng khi TẤT CẢ điều kiện sau đều đạt:
(a) Thời lượng ước tính (tổng âm tiết chia cho [TỐC ĐỘ]) nằm trong khoảng 10 phút 30 đến 12 phút.
(b) Phần phương pháp đề xuất LAVE và phần đánh giá (trang 11–19) chiếm ít nhất 50% thời lượng. Phần tái lập GRACE (trang 7–9) không quá 15%.
(c) Mọi tiêu chí chấm ở dưới đều đạt từ 8/10 trở lên.
(d) Đủ bốn ý thầy dặn trong message_from_teacher.md:
    - đi theo trình tự phát hiện vấn đề → đề xuất → kiểm chứng;
    - nói rõ phát hiện đảo nhãn dẫn tới LAVE;
    - có minh họa bằng một hàm cụ thể;
    - có phép so sánh LAVE với PQVE kèm con số, và vai trò của 102 tích tương tác.
Nếu sau 6 vòng vẫn chưa đạt, dừng lại và nói rõ điều kiện nào chưa đạt và vì sao.

MỖI VÒNG GỒM 3 BƯỚC

Bước 1 – SINH VIÊN trình bày
Không cần in lại toàn bộ lời nói. Chỉ lập bảng:
Trang | Số âm tiết | Thời lượng ở [TỐC ĐỘ] âm tiết/phút | Thông điệp chính của trang trong 1 câu.
Cuối bảng ghi tổng âm tiết, tổng thời lượng, và % thời lượng của từng phần (đặt vấn đề / tái lập / LAVE / đánh giá / kết luận).

Bước 2 – GIẢNG VIÊN chấm
Chấm thang 10, mỗi tiêu chí kèm 1–2 câu lý do có dẫn trang cụ thể:
1. Mạch dẫn dắt: mỗi trang có nối được từ trang trước sang trang sau không; đầu mỗi phần có câu dẫn không.
2. Độ rõ của khái niệm: mọi thuật ngữ (điểm dự đoán, AUROC, AP, MCC, SRC-34, PQVE, độ nhạy, tích tương tác…) phải được giải thích bằng lời thường TRƯỚC hoặc NGAY KHI dùng lần đầu.
3. Làm rõ cải tiến: người nghe có hiểu LAVE là gì, gồm những thành phần nào, mỗi thành phần để làm gì, và vì sao nó tốt hơn không.
4. Tính trung thực của kết luận: không nói quá kết quả; chỗ khoảng tin cậy còn chứa 0 phải nói thận trọng.
5. Văn nói tự nhiên: câu ngắn, dễ nói, không giống đọc văn bản, không dùng các câu dẫn máy móc.
6. Thời lượng và phân bổ thời gian.
Sau đó liệt kê tối đa 5 vấn đề, xếp theo mức nghiêm trọng. Mỗi vấn đề ghi: trang, câu có vấn đề (trích nguyên văn), vì sao là vấn đề, và cách sửa.

Bước 3 – SINH VIÊN sửa
Sửa kịch bản theo đúng các vấn đề giảng viên nêu. Chỉ in ra những trang đã sửa, theo đúng định dạng của file gốc:
### Trang N -- Tiêu đề (~số âm tiết)
rồi các dòng "> ", mỗi câu một dòng, ý liệt kê dùng "> - ".

Sau vòng cuối cùng, in TOÀN BỘ kịch bản hoàn chỉnh theo đúng định dạng file gốc, kèm bảng thời lượng cuối.

QUY TẮC BẮT BUỘC KHI SỬA KỊCH BẢN
- KHÔNG đổi, làm tròn sai hay bịa thêm bất kỳ con số, kết quả hay thành phần nào. Chỉ dùng số đã có trong kịch bản, slide hoặc lời thầy. Các số chính phải giữ đúng:
  * Đảo nhãn ví dụ: 20,28% số hàm Devign và 10,69% số hàm ReVeal đổi dự đoán; gọi lại đúng prompt cũ thì 0 hàm đổi.
  * Thêm ví dụ: recall tăng từ 0,26 lên 0,63, nhưng AUROC không tăng.
  * 65% số hàm test Devign thuộc các commit đã có trong tập train.
  * LAVE gồm 34 đặc trưng mã nguồn (SRC-34), 10 điểm dự đoán của Qwen, 3 độ nhạy, 102 tích tương tác, tổng 149 biến; cần 14 lượt gọi LLM cho mỗi hàm.
  * LAVE so với PQVE: AUROC +0,0230 (Devign), +0,0267 (ReVeal); MCC +0,0613 (Devign), +0,0701 (ReVeal); cả bốn khoảng tin cậy 95% nằm trên 0. AP: +0,1295 trên ReVeal (khoảng tin cậy trên 0), +0,0149 trên Devign (khoảng tin cậy còn chứa 0).
  * Hàm ví dụ mov_update_dts_shift: điểm cổng 0,453; PQVE 0,437, đoán sai; Qwen 0,016, đảo nhãn thành 0,999; LAVE 0,632, đoán đúng.
- Không được bỏ phần nói về hạn chế (test đã được xem khi thăm dò, 65% trùng commit, một LLM và hai bộ dữ liệu C/C++, 14 lượt gọi LLM).
- Không mô tả slide theo vị trí ("bên trái", "phía dưới", "trang này"). Hãy nói thẳng thành phần đó LÀ GÌ và ĐỂ LÀM GÌ.
- Không đọc tiêu đề slide, nhưng mỗi phần mới phải có một câu dẫn ngắn nối từ phần trước.
- Không mở đầu bằng những câu máy móc kiểu "Sau đây em xin trình bày…" hay "mỗi điều dẫn tới các câu hỏi của em".
- Được dùng "Thứ nhất, thứ hai…" khi liệt kê, nhưng câu phải nghe như đang nói chuyện.
- Muốn rút thời lượng thì ưu tiên cắt: chi tiết kỹ thuật không cần để hiểu ý chính, câu lặp lại ý trang trước, ví dụ phụ. KHÔNG cắt: định nghĩa khái niệm, câu nối giữa các phần, con số chính.
- Đếm âm tiết tiếng Việt theo số tiếng (mỗi tiếng cách nhau bằng dấu cách là một âm tiết). Số và từ tiếng Anh đọc thành bao nhiêu tiếng thì tính bấy nhiêu.

Bắt đầu từ Vòng 1. Trình bày rõ tiêu đề "VÒNG 1 – SINH VIÊN", "VÒNG 1 – GIẢNG VIÊN", "VÒNG 1 – SINH VIÊN SỬA", rồi tự động chuyển sang vòng tiếp theo cho tới khi đạt điều kiện dừng. Nếu hết độ dài câu trả lời giữa chừng, dừng ở cuối một bước và ghi "GÕ 'TIẾP' ĐỂ CHẠY VÒNG SAU".
```
