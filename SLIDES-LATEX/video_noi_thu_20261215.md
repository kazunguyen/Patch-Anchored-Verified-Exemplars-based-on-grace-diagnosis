# Bài nói thử 2026-12-15 (video 14:03, bản chép lời `transcript.txt`)

Đối chiếu với `script_rut_gon.md` (bộ slide chính 24 trang, bỏ qua mục "Dự phòng" và phần "Ghi chú" trở xuống). Bản chép lời do Whisper tạo nên có nhiều lỗi nhận dạng (tên người, "LaVe", "bqv", "Grace", "M1", "lực gọi", "nhăn", "lụa vào mặt"...). Các lỗi này không được tính là lỗi nói. Chỉ ghi lỗi khi nghĩa rõ ràng khác script, hoặc ghi "chưa chắc, có thể do nhận dạng".

## Tóm tắt

- **Tổng thời lượng nói:** khoảng 14 phút (00:01 đến 14:01, gần như nói liên tục, không có khoảng im lặng đáng kể). Mục tiêu 10 đến 12 phút, vượt khoảng 2 phút. Nếu bỏ phần nói lại ở Trang 22 và vài câu lặp khác, còn khoảng 12 phút 40 giây, vẫn cần cắt thêm khoảng 40 đến 60 giây.
- **Điểm tổng: 6/10** (trung bình các tiêu chí bên dưới, làm tròn).
- **Lỗi quan trọng nhất:** Trang 22 nói lại phần kết luận ba lần, và Trang 9 nói quá mức ("không phải là một sự ngẫu nhiên").

## A. Ghép trang và thời lượng

| Trang | Nội dung | Khoảng nói | Giây | Kết quả đối chiếu |
| :--- | :--- | :---: | :---: | :--- |
| 1 | Tiêu đề | 00:01 đến 00:14 | 13 | Lệch nhẹ (tiêu đề "bảo mật") |
| 2 | Mục lục | chuyển slide | 0 | Không nói |
| 3 | Phát hiện lỗ hổng ở cấp hàm | 00:14 đến 00:42 | 28 | Khớp script |
| 4 | GRACE | 00:42 đến 01:19 | 37 | Khớp script |
| 5 | Đã có mã nguồn, vì sao vẫn cần tái lập | 01:19 đến 03:02 | 103 | Mất một ý, một số làm tròn |
| 6 | Mục lục | chuyển slide | 0 | Không nói |
| 7 | Phạm vi tái lập | 03:02 đến 03:50 | 48 | Khớp, có nói thêm 95% |
| 8 | Tái lập trên Qwen3-Coder | 03:51 đến 04:10 | 19 | Khớp, có một câu thừa và lặp |
| 9 | RQ2: LLM phản ứng với nhãn | 04:10 đến 04:43 | 33 | Nói quá mức ở câu kết |
| 10 | Mục lục | chuyển slide | 0 | Không nói |
| 11 | Từ chẩn đoán đến ý tưởng LAVE | 04:43 đến 05:30 | 47 | Khớp script |
| 12 | Ví dụ giả định | 05:31 đến 06:07 | 36 | Khớp, thiếu từ "chỉ" |
| 13 | Sơ đồ tổng thể LAVE | 06:07 đến 07:04 | 57 | Thiếu một ý về đặc trưng |
| 14 | Luồng một hàm qua LAVE | 07:04 đến 07:50 | 46 | Khớp script (đủ số liệu) |
| 15 | Tín hiệu từ LLM | 07:50 đến 08:33 | 43 | Có một câu sai hoặc chưa rõ |
| 16 | Vì sao cần tích tương tác | 08:33 đến 09:25 | 52 | Khớp, có lặp |
| 17 | Mục lục | chuyển slide | 0 | Không nói |
| 18 | Kết quả chính trên split test | 09:26 đến 10:03 | 37 | Khớp, tên SUP-LR chưa rõ |
| 19 | Đóng góp của nhánh LLM | 10:03 đến 10:23 | 20 | Khớp script |
| 20 | Đóng góp của các khối đầu vào | 10:23 đến 11:05 | 42 | Nói mạnh hơn một chút |
| 21 | Mục lục | chuyển slide | 0 | Không nói |
| 22 | Đóng góp và kết luận | 11:05 đến 13:06 | 121 | Nội dung đủ, nói lại ba lần |
| 23 | Hạn chế và hướng phát triển | 13:06 đến 13:54 | 48 | Đủ ý, có vài chỗ nối từ đổi nghĩa |
| 24 | Cảm ơn | 13:54 đến 14:01 | 7 | Khớp script |

Tổng các khoảng nói: 837 giây (13 phút 57 giây), cộng thêm khoảng 3 giây đầu video.

## B. Đối chiếu từng trang

### Trang 1 -- Tiêu đề (00:01 đến 00:14, 13 giây)

- Bỏ sót: không.
- Nói khác script: "phát hiện lỗ hổng **bảo mật** bằng mô hình ngôn ngữ lớn" thay vì "phát hiện lỗ hổng **mã nguồn**" [00:01 đến 00:14]. Cách nói này cũng xuất hiện trong bản nói thử 13/12, nên có khả năng là thói quen thật chứ không phải lỗi nhận dạng. Cần kiểm tra tên đề tài trên slide trang 1 để nói thống nhất.
- Nói khác nhẹ: "Xin chào các thầy cô" thay "Em kính chào các thầy cô" [00:01].
- Nói thêm nhẹ: "xin phép được trình bày" [00:01 đến 00:14].
- Tên người "Nguyễn Vâng Dũng" là lỗi nhận dạng, không tính.

### Trang 2 -- Mục lục

Chuyển slide, không nói. Khớp.

### Trang 3 -- Phát hiện lỗ hổng ở cấp hàm (00:14 đến 00:42, 28 giây)

Khớp script. Đủ ba ý: bài toán phân loại hàm C/C++, học sâu có hai điểm yếu (chi phí huấn luyện, cần dữ liệu gán nhãn sạch), In-context Learning tránh được cả hai. Tên "In-context Learning" bị nhận dạng sai, không tính.

### Trang 4 -- GRACE (00:42 đến 01:19, 37 giây)

Khớp script. Đủ: trích dẫn hơn 300 lần, truy xuất ví dụ kèm nhãn, dựng CPG, ghép vào prompt, GPT-4 phân loại, F1 tốt hơn các phương pháp học sâu đối chứng. Ý "ở đây là GPT-4" bị nhận dạng thành "dịp tìm hồn" nhưng nghĩa khớp.

### Trang 5 -- Đã có mã nguồn, vì sao vẫn cần tái lập GRACE? (01:19 đến 03:02, 103 giây)

- **Bỏ sót hoặc chưa chắc:** script nói "luôn đoán có lỗ hổng đã đạt F1 62,95%" (trên Devign). Trong chép lời ở [02:21 đến 02:32] chỉ thấy "một bộ phân [loại] ... đã đạt được ... lên đến 63%", không thấy cụm "luôn đoán có lỗ hổng". Chưa chắc, có thể do nhận dạng. Đây là ý làm lập luận F1 thuyết phục, nên cần nghe lại.
- **Số liệu làm tròn:** nói "63%" thay cho "62,95%" [02:25 đến 02:32]. Không sai nghĩa, nhưng nên đọc đúng 62,95% để khớp slide, vì hội đồng có thể hỏi lại.
- **Nói khác script:** "mình lo em vẫn cần tái lập" [01:19 đến 01:26] thay cho "vì sao em vẫn cần tái lập". Câu này mang nghĩa lo lắng, không phải nêu lý do. Mức nhẹ.
- **Chưa chắc:** "chỉ bật, chưa rõ" [01:48 đến 01:55] thay cho "chỉ bật hoặc tắt cả một thành phần". Không nghe thấy "hoặc tắt". Có thể do nhận dạng.
- **Lặp:** "Rồi đổi thành xác suất" nói hai lần [02:40 đến 02:48].
- Ý tùy chọn (ví von hai người cùng chọn đáp án A) không dùng. Đây là phần tùy chọn, không trừ điểm.

### Trang 6 -- Mục lục

Chuyển slide, không nói. Khớp.

### Trang 7 -- Phạm vi tái lập (03:02 đến 03:50, 48 giây)

- Khớp: giữ khung prompt và ví dụ kèm nhãn thật, tự dựng lại đồ thị CPG từ mã thô, thay GPT-4 bằng Qwen3-Coder, đọc điểm dự đoán từ logit, chạy trên toàn bộ tập test, đánh giá AUROC, AP, MCC, các phép thử đảo nhãn, bỏ nhãn, mục đích kiểm tra lại vai trò đồ thị và ví dụ.
- Nói thêm nhưng đúng: "kèm khoảng tin cậy 95%" [03:30 đến 03:42]. Script trang này chỉ nói "khoảng tin cậy". Nội dung đúng với trang 19.
- Chưa chắc: tên công cụ "Joern" [03:14 đến 03:19] không nghe rõ trong chép lời. Có thể do nhận dạng.
- Mức nhẹ: "gọi lại" thay cho "gọi lại prompt gốc" [03:30 đến 03:42].

### Trang 8 -- Tái lập trên Qwen3-Coder (03:51 đến 04:10, 19 giây)

- Khớp kết luận chính: thêm đồ thị hay ví dụ không làm AUROC tăng đáng kể; thêm ví dụ chỉ khiến LLM đoán có lỗ hổng nhiều hơn, không giúp xếp hạng tốt hơn [04:02 đến 04:10]. Không còn nhắc F1 và recall, đúng với script mới.
- **Nói thêm, chưa chắc:** "Và qua hết các phép đo, em loại trừ được." [03:59 đến 04:02]. Câu này không có trong script và nội dung không rõ. Nếu nói thật thì đây là khẳng định mạnh về việc "loại trừ", mà script không đưa ra. Cần nghe lại.
- **Lặp:** câu kết quả được nói hai lần, [03:51 đến 03:59] và [04:02 đến 04:10].

### Trang 9 -- RQ2: LLM phản ứng mạnh với nhãn của ví dụ (04:10 đến 04:43, 33 giây)

- Khớp số liệu: 20,28% số hàm Devign và 10,69% số hàm ReVeal đổi dự đoán, gọi lại đúng prompt cũ thì không hàm nào đổi.
- **Nói quá mức:** [04:32 đến 04:43] "Vậy chúng ta có thể kết luận là LLM đang phản ứng rất mạnh với nhãn của ví dụ, đây **không phải là một sự ngẫu nhiên**." Script chỉ nói "Vậy LLM phản ứng rất mạnh với nhãn của ví dụ." Trang này không có kiểm định thống kê nào, nên cụm "không phải là một sự ngẫu nhiên" là khẳng định mạnh, dễ bị hỏi vặn.
- Nói khác nhẹ: "phần nào đang làm LLM đổi dự đoán" [04:10 đến 04:21] thay cho "phần mã hay phần nhãn". Mất phần đối chiếu hai lựa chọn.

### Trang 10 -- Mục lục

Chuyển slide, không nói. Phần SUP-LR trong mục "Dự phòng" không được nói. Khớp.

### Trang 11 -- Từ chẩn đoán đến ý tưởng LAVE (04:43 đến 05:30, 47 giây)

Khớp script. Đủ: điểm dự đoán thay đổi khi prompt thay đổi, câu hỏi mức thay đổi có giúp phân loại không, LLM như thiết bị đo, định nghĩa LAVE là bộ đánh giá lỗ hổng tăng cường bằng LLM.
- Mức nhẹ: mở đầu "Trong khi đó" [04:43] không có vế đối lập, nối câu chưa đúng nghĩa.

### Trang 12 -- Ví dụ giả định (05:31 đến 06:07, 36 giây)

Khớp số liệu (điểm 0,8, giảm còn 0,2) và logic.
- Mức nhẹ: "Nhưng khi đào nhãn có ví dụ" [05:41 đến 05:49] thay cho "Khi chỉ đảo nhãn". Mất từ "chỉ", tức là mất ý chỉ đảo nhãn, không đổi gì khác.

### Trang 13 -- Sơ đồ tổng thể của LAVE (06:07 đến 07:04, 57 giây)

- Khớp: hai nhánh song song, nhánh mã nguồn không gọi LLM, 34 đặc trưng, PQVE là mô hình đối chứng (được nói đầy đủ ở [06:24 đến 06:33]), nhánh GRACE gọi 14 lượt LLM, 10 điểm và 3 độ nhạy, 102 tích tương tác, 149 đầu vào, hồi quy logistic, ngưỡng.
- **Bỏ sót, chưa chắc:** cụm "cùng độ chắc chắn và độ bất đồng giữa chúng" của nhánh mã nguồn [06:18 đến 06:24] không thấy trong chép lời. Cần nghe lại.
- **Vấp số:** "cho ra 14, 10 điểm dự đoán" [06:40 đến 06:45]. Nói "14" rồi tự sửa "10". Nên nói thẳng 10.

### Trang 14 -- Luồng của một hàm đích qua LAVE (07:04 đến 07:50, 46 giây)

Khớp script. Đủ mọi số: PQVE 0,437 dưới ngưỡng 0,46, đoán sai; GRACE 0,016 khi giữ nhãn thật, 0,999 khi đảo nhãn; LAVE 0,632 trên ngưỡng 0,42, đoán đúng. Ý "hàm có lỗ hổng trong bộ test Devign" cũng được nói đủ. Không có lỗi.

### Trang 15 -- Tín hiệu từ LLM: 10 điểm và 3 độ nhạy với nhãn (07:50 đến 08:33, 43 giây)

- Khớp: hai loại biến, 10 điểm theo phiên bản prompt, 3 độ nhạy là mức thay đổi khi nhãn bị cố ý thay đổi, q1 là điểm gốc, q2 và q3 là mức thay đổi khi đảo nhãn và bỏ nhãn, q2 âm rất lớn với hàm ví dụ.
- **Chưa chắc, sai nghĩa nếu đúng:** "vì điểm sau khi đảo nhãn cao hơn **đảo nhãn**" [08:19 đến 08:27]. Script là "cao hơn **điểm gốc**". Đây là chỗ dễ nhầm và cần nghe lại trước buổi bảo vệ.
- **Nói thêm, không rõ nghĩa:** "Ba độ nhảy này, tính lại [từ] điểm đã có, [...] LLM" [08:27 đến 08:33]. Câu này không có trong script và không hiểu được. Có thể là lỗi nhận dạng. Nếu đúng là nói thêm về việc không cần gọi thêm LLM thì cần nói rõ hơn.

### Trang 16 -- Vì sao cần tích tương tác (08:33 đến 09:25, 52 giây)

Khớp ý chính: 3 độ nhạy nhân 34 đặc trưng cho 102 tích, hồi quy logistic chỉ cộng các biến có trọng số, nếu không có tích thì q2 luôn có cùng một trọng số, với tích thì trọng số thay đổi theo từng hàm, ví dụ độ bất đồng.
- **Lặp:** "Nếu không có tích..." nói hai lần [08:40 đến 08:58].
- Công thức "κ cộng γ nhân h" được nói bằng lời, bị nhận dạng nhiều, nhưng nghĩa khớp.

### Trang 17 -- Mục lục

Chuyển slide, không nói. Khớp.

### Trang 18 -- Kết quả chính trên split test (09:26 đến 10:03, 37 giây)

- Khớp: bốn mô hình đối chứng (B0 chỉ có mã hàm đích, GRACE, SUP-LR, PQVE), trên tập test Devign và ReVeal, ba chỉ số (AUROC và AP đo xếp hạng, MCC đo phân loại), LAVE cao nhất ở cả ba chỉ số trên cả hai bộ.
- **Chưa chắc:** tên "SUP-LR" không nghe rõ [09:41 đến 09:51], chỉ thấy phần mô tả "bộ phân loại hồi quy logistic đơn giản trên vector CodeT5". Có thể do nhận dạng. Nên đảm bảo nói tên SUP-LR khi đọc.

### Trang 19 -- Đóng góp của nhánh LLM: LAVE so với PQVE (10:03 đến 10:23, 20 giây)

Khớp script: so sánh LAVE với PQVE kèm khoảng tin cậy 95%, phần lớn mức cải thiện có bằng chứng rõ, tín hiệu từ LLM giúp LAVE phân loại tốt hơn PQVE. Không có lỗi.

### Trang 20 -- Đóng góp của các khối đầu vào (10:23 đến 11:05, 42 giây)

- Khớp: PQVE, thêm 10 điểm thành LAVE-44, thêm 3 độ nhạy thành LAVE-47, thêm 102 tích thành LAVE, tích tương tác có dấu hiệu chưa rõ bằng nhưng có cải thiện ở khả năng xếp hạng trên ReVeal, phần lớn lợi ích đến từ tín hiệu LLM.
- **Nói mạnh hơn script:** "đều có bằng chứng cải thiện **rõ ràng**" [10:43 đến 10:48]. Script không có "rõ ràng". Mức nhẹ, nhưng với một khối đã có bằng chứng, nên nói như script.
- **Lặp:** "Đều có bằng chứng cải thiện" nói lại [10:48 đến 10:53].

### Trang 21 -- Mục lục

Chuyển slide, không nói. Khớp.

### Trang 22 -- Đóng góp và kết luận (11:05 đến 13:06, 121 giây)

- **Lặp ba lần, mất khoảng 1 phút:**
  - Lần 1 [11:05 đến 11:19]: mở bằng "Và để kết luận lại thì qua về tái lập GRACE..." (câu mở chưa hoàn chỉnh), đi thẳng vào nội dung đóng góp thứ nhất.
  - Lần 2 [11:19 đến 12:08]: "Tóm lại ... có hai đóng góp", rồi nói lại đóng góp thứ nhất và đóng góp thứ hai, nhắc "Thứ hai" hai lần ([11:29] và [11:46]).
  - Lần 3 [12:08 đến 13:06]: "để kết luận lại thì khóa luận của em có hai đóng góp", nói lại đủ hai đóng góp một lần nữa.
- **Nội dung đủ:** bản tái lập có đối chứng của GRACE với LLM mã nguồn mở, đồ thị và ví dụ chưa giúp xếp hạng tốt hơn, LLM phản ứng mạnh khi đảo nhãn; LAVE dùng LLM như thiết bị đo, điểm dự đoán trên các phiên bản prompt làm đặc trưng, độ nhạy với nhãn và tích tương tác; "trong điều kiện thực nghiệm này" LAVE tốt hơn GRACE và các phương pháp đối chứng.
- **Chưa chắc:** "vì độ nhãn có ví dụ" [12:25 đến 12:30] thay cho "khi đảo nhãn của ví dụ". Có thể do nhận dạng; nếu nói thật thì "độ nhãn" không phải thuật ngữ đúng.

### Trang 23 -- Hạn chế và hướng phát triển (13:06 đến 13:54, 48 giây)

- Đủ ba hạn chế: bộ test đã được xem, 65% hàm test Devign trùng commit với train, môi trường thực nghiệm hẹp (một LLM, hai bộ dữ liệu C/C++), LAVE tốn nhiều lượt gọi LLM mỗi hàm [13:30 đến 13:34]. Hướng phát triển đủ hai ý.
- **Nối từ đổi nghĩa, chưa chắc:**
  - "Vì vậy thì nghiên cứu em còn những hạn chế" [13:06 đến 13:10] thay cho "Tuy vậy". "Vì vậy" và "Tuy vậy" trái nghĩa nhau. Có thể do nhận dạng.
  - "65% ... trùng ..., nhưng kết quả có thể lạc quan" [13:14 đến 13:20] thay cho "nên kết quả có thể lạc quan". Nối từ đổi nghĩa, cần nghe lại.
- **Chưa chắc:** "hiệu quả tài chính" [13:46 đến 13:54] thay cho "chi phí tài nguyên". Có thể do nhận dạng.

### Trang 24 -- Cảm ơn (13:54 đến 14:01, 7 giây)

Khớp script. Đủ hai câu: kết thúc phần trình bày và cảm ơn hội đồng, mời đặt câu hỏi.

## C. Tổng hợp

### 1. Thời lượng

- Tổng thời lượng nói: khoảng 14 phút (00:01 đến 14:01).
- So với mục tiêu 10 đến 12 phút: vượt khoảng 2 phút.
- Phần vượt chủ yếu đến từ: Trang 22 nói lại ba lần (khoảng 60 giây dư), Trang 8, 16, 20 lặp câu (khoảng 20 giây), và một số đoạn nói thêm.
- Sau khi bỏ phần lặp, còn khoảng 12 phút 40 giây. Cần cắt thêm khoảng 40 đến 60 giây để về mục tiêu. Gợi ý: cắt câu nói lại ở Trang 22, bỏ câu lặp ở Trang 8 và 16.

### 2. Chấm điểm (thang 10)

| Tiêu chí | Điểm | Giải thích |
| :--- | :---: | :--- |
| (1) Độ chính xác nội dung so với script | 7 | Số liệu và tên mô hình chính xác (0,437, 0,46, 0,016, 0,999, 0,632, 0,42, 20,28%, 10,69%, 65%, 14 lượt, 149 đầu vào, AUROC/AP/MCC đúng vai trò). Trừ điểm vì: nói quá mức ở Trang 9 ("không phải là một sự ngẫu nhiên"), "rõ ràng" ở Trang 20, 63% làm tròn ở Trang 5, và một số câu chưa chắc ở Trang 8, 15 (có thể sai nghĩa). |
| (2) Đầy đủ ý | 8 | Hầu hết ý đều có: 3 điểm bỏ ngỏ, RQ2, LAVE, tích tương tác, kết quả, đóng góp, hạn chế. Thiếu hoặc chưa rõ: "độ chắc chắn và độ bất đồng" (Trang 13), "luôn đoán có lỗ hổng" (Trang 5), tên SUP-LR (Trang 18). |
| (3) Mạch lạc và chuyển tiếp | 5 | Trang 22 đi vòng ba lần, Trang 9 và 11 có mở đầu không đúng nghĩa ("Trong khi đó"), Trang 23 có nối từ đổi nghĩa ("Vì vậy", "nhưng"). Phần đầu và phần kết (Trang 1 đến 5, Trang 24) mạch lạc. |
| (4) Thời lượng và nhịp độ | 4 | Khoảng 14 phút, vượt 2 phút so với mục tiêu tối đa. Nhịp đều, nhưng các đoạn lặp làm kéo dài. |
| (5) Độ tự nhiên | 5 | Có nhiều câu lặp và tự sửa (Trang 8, 13, 16, 20, 22), nhiều từ đệm ("thì", "là"). Lưu ý các lỗi nhận dạng có thể làm tăng số câu lặp trong chép lời. |

**Điểm tổng: 6/10** (trung bình 5,8, làm tròn).

### 3. Năm lỗi quan trọng nhất cần sửa trước buổi bảo vệ (theo mức độ nghiêm trọng)

1. **Trang 22, [11:05 đến 13:06]: nói lại phần kết luận ba lần.** Mất khoảng 60 giây và làm bài kết thúc rối. Cách nói đúng: một câu mở "Để kết luận lại, khóa luận của em có hai đóng góp.", rồi đọc đúng hai đóng góp theo script, không nhắc lại.

2. **Trang 9, [04:32 đến 04:43]: nói quá mức.** Đã nói "có thể kết luận ... đây không phải là một sự ngẫu nhiên". Trang này không có kiểm định thống kê, nên dễ bị hỏi vặn. Cách nói đúng theo script: "Vậy LLM phản ứng rất mạnh với nhãn của ví dụ."

3. **Trang 5, [02:21 đến 02:32]: ý "luôn đoán có lỗ hổng" có thể đã mất, và số 63% thay cho 62,95%.** Chưa chắc, cần nghe lại. Nếu nói thật thì cách nói đúng là: "Trên bộ test Devign, một bộ phân loại luôn đoán có lỗ hổng đã đạt F1 lên đến 62,95%."

4. **Trang 15, [08:19 đến 08:27]: "điểm sau khi đảo nhãn cao hơn đảo nhãn".** Chưa chắc, có thể do nhận dạng. Nếu nói thật thì sai nghĩa. Cách nói đúng theo script: "q2 âm rất lớn, vì điểm sau khi đảo nhãn cao hơn hẳn điểm gốc."

5. **Trang 1, [00:01 đến 00:14]: tên đề tài đọc là "lỗ hổng bảo mật" thay vì "lỗ hổng mã nguồn".** Cách nói này lặp lại ở cả hai bản nói thử, nên có khả năng là thói quen thật. Cần kiểm tra slide và thống nhất với tên đề tài đã nộp. Nếu tên đúng là "mã nguồn" thì cách nói đúng là "phát hiện lỗ hổng mã nguồn bằng mô hình ngôn ngữ lớn".

Các lỗi cần nghe lại (chưa chắc, nhưng có thể quan trọng): "em loại trừ được" (Trang 8, [03:59 đến 04:02]), "tính lại ... điểm đã có" (Trang 15, [08:27 đến 08:33]), "cùng độ chắc chắn và độ bất đồng" (Trang 13, [06:18 đến 06:24]), "tên SUP-LR" (Trang 18, [09:41 đến 09:51]), "vì độ nhãn có ví dụ" (Trang 22, [12:25 đến 12:30]).

### 4. Thói quen nói cần cải thiện

Các thói quen dưới đây xuất hiện nhiều lần trong bản chép lời. Số đếm là đếm thô trên văn bản chép lời, có thể sai do nhận dạng:

- **Từ đệm "thì" và "là":** "thì" xuất hiện khoảng 42 lần và "là" khoảng 64 lần. Hay gặp ở các cụm "Vậy thì", "Và thì", "Nếu có thì", "thì em thấy". Nên giảm bớt "thì" đầu câu, nói thẳng vào ý.
- **Nói lại câu:** Trang 8 (kết quả nói hai lần), Trang 9 (câu kết), Trang 13 (vấp số 14 rồi 10), Trang 16 ("Nếu không có tích" hai lần), Trang 20 ("Đều có bằng chứng cải thiện" hai lần), Trang 22 (ba lần). Khi vấp, dừng một nhịp rồi nói lại đúng một lần.
- **Mở đầu câu không đúng nghĩa:** "Trong khi đó" ở Trang 11, "Vì vậy" thay cho "Tuy vậy" ở Trang 23. Chọn từ nối đúng với quan hệ logic trước khi nói.
- **Khẳng định mạnh hơn script:** "có thể kết luận", "không phải là một sự ngẫu nhiên", "rõ ràng". Với hội đồng, nên dùng đúng mức bằng chứng: "cho thấy", "có bằng chứng".
- **Nói thêm câu không có trong script:** "em loại trừ được" (Trang 8), câu về "tính lại" (Trang 15). Nếu là câu chuẩn bị sẵn thì đưa vào script, nếu không thì bỏ.

## D. Điểm mạnh cần giữ

- Số liệu hầu hết chính xác, đặc biệt Trang 14 (luồng ví dụ) và Trang 9 (20,28% và 10,69%).
- Vai trò AUROC, AP, MCC và tên Devign, ReVeal không bị nhầm.
- Trang 13 đã nói đủ PQVE, khác với bản nói thử 13/12.
- Trang 23 đã nói đủ ba hạn chế, gồm cả số lượt gọi LLM, khác với bản 13/12.
- Trang 24 và các trang mục lục đúng quy ước chuyển slide, không đọc nhầm.
