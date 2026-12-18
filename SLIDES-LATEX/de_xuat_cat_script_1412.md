# Đề xuất cắt script ngày 14/12 (chưa áp dụng)

Script hiện có khoảng 2.300 từ lời nói, tương đương khoảng 15:00 nếu nói trôi (154 từ/phút) và khoảng 16:00 nếu tính cả chỗ vấp (144 từ/phút), theo tốc độ buổi nói thử ngày 13/12.

Nguyên tắc: giữ các phần thầy yêu cầu thêm để làm rõ cải tiến (vì sao tái lập, phạm vi tái lập, ba mức bằng chứng, ví dụ giả định, công thức độ nhạy, vì sao cần tích tương tác, tách lợi ích của cả LAVE với lợi ích riêng của tích tương tác, slide kết luận). Chỉ cắt câu dẫn, câu lặp ý và chi tiết đã có trên slide.

Số từ tiết kiệm là ước lượng.

---

## Mức 1: không đụng vào phần thầy thêm (khoảng −330 từ)

### Trang 3 (−19)

Cũ:
> Đầu tiên, trong bối cảnh các hệ thống phần mềm ngày càng mở rộng, các lỗ hổng bảo mật cũng xuất hiện ngày càng nhiều hơn.
>
> Bài toán đặt ra ở đây là: cho một hàm C/C++, phân loại hàm đó có lỗ hổng hay không.

Mới:
> Đầu tiên, bài toán đặt ra ở đây là: cho một hàm C/C++, phân loại hàm đó có lỗ hổng hay không.

### Trang 4 (−5)

Cũ: `GRACE là phương pháp tiêu biểu của hướng này, đã được trích dẫn hơn 300 lần ở các bài báo khác nhau.`

Mới: `GRACE là phương pháp tiêu biểu của hướng này, được trích dẫn hơn 300 lần.`

### Trang 5 (−28)

Cũ:
> Thực ra, trước khi trả lời, LLM tính cho mỗi token trong bộ từ vựng một điểm thô gọi là logit.
> Tính toán từ logit của token 0 và 1, quy ước tương đương với không có lỗ hổng và có lỗ hổng này, em có điểm dự đoán, tức xác suất mà mô hình dự đoán hàm đích có lỗ hổng.

Mới:
> Vì vậy, thay vì đọc nhãn, em lấy điểm dự đoán từ logit, tức điểm thô LLM tính trước khi trả lời, rồi đổi thành xác suất hàm có lỗ hổng.

### Trang 7 (−6)

Cũ: `Mục đích là giữ đúng khung GRACE để kiểm tra lại vai trò của đồ thị và ví dụ trong điều kiện mới.`

Mới: `Mục đích là kiểm tra lại vai trò của đồ thị và ví dụ trong điều kiện mới.`

### Trang 9 (−22)

Cũ:
> Nếu xét riêng với luồng thông tin từ ví dụ minh họa, thành phần nào trong luồng này đang ảnh hưởng đến kết quả của LLM?
> Một ví dụ gồm hai phần: mã của ví dụ và nhãn của nó.

Mới:
> Vậy trong ví dụ, phần mã hay phần nhãn làm LLM đổi dự đoán?

### Trang 10, SUP-LR: chuyển cả slide sang nen.pdf (−69)

Bỏ cả đoạn lời nói trang 10. Ý "đặc trưng mã mạnh hơn GRACE" được nói gọn ở trang 12 (xem dưới). Ý trùng commit vẫn còn ở hạn chế (trang 24) và trong phần hỏi đáp. Bản v3 của thầy cũng để SUP-LR ở phần dự phòng.

### Trang 12 (−33, đã tính câu bù cho SUP-LR)

Cũ:
> Như em vừa chứng minh, chỉ cần đảo nhãn của ví dụ, điểm dự đoán của LLM đã có sự thay đổi mạnh.
>
> Vậy mức thay đổi điểm đó có mang lại thông tin giúp phân loại hàm có lỗ hổng hay không?
>
> Nếu câu trả lời là có, ta có thể dùng LLM như một thiết bị đo:
> - đổi prompt một cách có kiểm soát,
> - đo xem điểm dự đoán thay đổi ra sao,
> - rồi kết hợp với đặc trưng mã nguồn để ra phân loại cuối cùng.
>
> Đó là ý tưởng của phương pháp LAVE, tức bộ đánh giá lỗ hổng được tăng cường bằng LLM.

Mới:
> Chỉ cần đảo nhãn của ví dụ, điểm dự đoán của LLM đã thay đổi mạnh.
> Vậy mức thay đổi đó có giúp phân loại hàm có lỗ hổng không?
>
> Nếu có, ta có thể dùng LLM như một thiết bị đo: đổi prompt có kiểm soát, đo điểm dự đoán thay đổi ra sao, rồi kết hợp với đặc trưng mã nguồn, vốn đã mạnh hơn GRACE, để phân loại.
>
> Đó là ý tưởng của LAVE, bộ đánh giá lỗ hổng tăng cường bằng LLM.

### Trang 13 (−10)

Cũ:
> Để thấy ý tưởng này rõ hơn, em lấy một ví dụ giả định.
> Hai hàm A và B được LLM chấm cùng điểm dự đoán 0,8 với prompt gốc.

Mới:
> Ví dụ, giả sử hai hàm A và B được LLM chấm cùng điểm dự đoán 0,8 với prompt gốc.

### Trang 14 (−41)

Cũ:
> Nhánh thứ nhất là nhánh mã nguồn, chỉ đọc mã, không gọi LLM, và tạo ra 34 đặc trưng mã nguồn, gồm:
> - 26 chỉ số tĩnh đếm trên mã, như kích thước hàm hay số thao tác con trỏ,
> - 6 điểm dự đoán từ các bộ phân loại đơn giản trên mã,
> - và 2 số đo độ chắc chắn và độ bất đồng, cho biết các bộ phân loại đó đáng tin đến đâu trên hàm này.

Mới:
> Nhánh thứ nhất là nhánh mã nguồn, chỉ đọc mã, không gọi LLM, và tạo ra 34 đặc trưng: các chỉ số tĩnh như kích thước hàm, điểm của các bộ phân loại đơn giản trên mã, cùng độ chắc chắn và độ bất đồng giữa chúng.

Cũ: `Cộng thêm 102 tích tương tác mà em sẽ giải thích ngay sau đây, LAVE có 149 đầu vào, chuẩn hóa về cùng một thang đo, rồi tính ra điểm dự đoán và so với ngưỡng để phân loại.`

Mới: `Cộng thêm 102 tích tương tác, LAVE có 149 đầu vào, đưa vào một hồi quy logistic để ra điểm dự đoán và so với ngưỡng.`

### Trang 16 (−25)

Bỏ câu: `Em đo riêng các độ nhạy này vì ở phần chẩn đoán, chính nhãn là thứ làm điểm dự đoán của LLM thay đổi mạnh nhất.` (lý do này đã nói ở trang 12 và 13)

### Trang 17 (−17)

Bỏ câu cuối: `Các tích này giúp LAVE học được tương tác giữa độ nhạy với nhãn và đặc trưng mã nguồn.` (lặp ý câu kappa cộng gamma nhân h)

### Trang 20 (−12)

Cũ: `Để thấy được đóng góp của các tín hiệu từ LLM vào kết quả chung của LAVE, em so sánh hiệu số giữa LAVE và PQVE, kèm khoảng tin cậy 95%.`

Mới: `Để thấy đóng góp của tín hiệu từ LLM, em so LAVE với PQVE, kèm khoảng tin cậy 95%.`

### Trang 21 (−10)

Cũ: `Để thấy đóng góp của từng khối, em so sánh bốn mô hình, mỗi mô hình thêm đúng một khối so với mô hình trước: PQVE chỉ có đặc trưng mã nguồn, LAVE-44 thêm 10 điểm dự đoán, LAVE-47 thêm 3 độ nhạy với nhãn, và LAVE thêm 102 tích tương tác.`

Mới: `Để thấy đóng góp của từng khối, em lần lượt thêm vào PQVE: 10 điểm dự đoán thành LAVE-44, rồi 3 độ nhạy với nhãn thành LAVE-47, rồi 102 tích tương tác thành LAVE.`

### Trang 23 (−8)

Cũ: `So với PQVE, LAVE tăng AUROC và MCC trên cả Devign và ReVeal, với cả bốn khoảng tin cậy nằm trên 0. Riêng tích tương tác mới có bằng chứng ở AP trên ReVeal.`

Mới: `So với PQVE, LAVE tăng rõ AUROC và MCC trên cả hai bộ dữ liệu, riêng tích tương tác mới có bằng chứng ở AP trên ReVeal.`

### Trang 24 (−27)

Cũ: `- bộ test đã được xem khi thử nhiều hướng khác nhau, và 65% hàm test Devign trùng commit với tập train, nên khó đánh giá hiệu quả thực tế của các bộ phân loại trên đặc trưng mã,`

Mới: `- bộ test đã được xem trong quá trình thử nghiệm, và 65% hàm test Devign trùng commit với tập train, nên kết quả có thể lạc quan,`

Cũ: `Hướng tiếp theo của em là mở rộng thực nghiệm sang nhiều LLM và bộ dữ liệu trên các ngôn ngữ lập trình khác, đồng thời giảm số lượt gọi LLM, chỉ giữ những cấu hình prompt hữu ích nhất.`

Mới: `Hướng tiếp theo của em là mở rộng sang nhiều LLM, bộ dữ liệu và ngôn ngữ khác, đồng thời giảm số lượt gọi LLM.`

**Sau mức 1:** khoảng 1.970 từ, tức khoảng 12:50 nói trôi, 13:40 kể cả vấp.

---

## Mức 2: rút gọn nhẹ phần thầy thêm, giữ nguyên ý (khoảng −50 từ nữa)

- Trang 16: `Em tính các độ nhạy trên thang log-odds, vì ở hai đầu thang, các xác suất như 0,001 và 0,016 trông gần như bằng nhau, còn log-odds tách chúng ra rõ ràng.` → `Em tính trên thang log-odds để tách rõ các xác suất rất gần 0 hoặc gần 1.` (−15)
- Trang 7: bỏ chữ "mã nguồn mở" và "thay vì mẫu 30%" trong câu liệt kê thay đổi, các mục khác giữ (−8). Slide vẫn ghi đủ.
- Trang 9: bỏ vế `và đây là phát hiện rất quan trọng` (−7).
- Trang 19: `Tiếp đến với phần đánh giá cải tiến, em so LAVE với 4 mô hình đối chứng: B0 chỉ có mã nguồn hàm đích, GRACE, SUP-LR và PQVE, trên tập test của Devign và ReVeal.` → `Em so LAVE với bốn mô hình đối chứng: B0 chỉ có mã hàm đích, GRACE, SUP-LR và PQVE, trên tập test Devign và ReVeal.` (−11)
- Trang 20: bỏ câu `LAVE hơn PQVE ở cả ba chỉ số, trên cả hai bộ dữ liệu.` vì câu sau đã nói rõ từng chỉ số (−10).

**Sau mức 2:** khoảng 1.920 từ, tức khoảng 12:30 nói trôi, 13:20 kể cả vấp.

Muốn xuống dưới 12:00 thì phải cắt vào chính các ý thầy thêm (ví dụ bỏ ví dụ h ở trang 17, hoặc rút trang 7 còn một câu). Em không đề xuất.

---

## Slide cần đổi theo

1. **Trang 10 (`12_suplr`)**: bỏ khỏi `main.tex`, chuyển vào `nen.tex`. Bộ chính còn 24 trang, các trang sau lùi một số.
2. **Trang 24 (`23_han_che_huong`)**, gạch đầu dòng 1: đổi thành `Bộ test đã được xem khi thử nghiệm. 65\% hàm test Devign trùng commit với train, nên kết quả có thể lạc quan` cho khớp lời nói.
3. **Trang 19 (`18_ket_qua`)**: không phải đổi. Nếu bỏ trang SUP-LR, đây là lần đầu lời nói nhắc tới SUP-LR, nên khi nói thêm nửa câu "SUP-LR, bộ phân loại đơn giản trên vector CodeT5 của mã" (khoảng +8 từ, đã trừ vào ước lượng).
4. **Trang 14 (`15_kien_truc`)**: giữ nguyên. Sơ đồ vẫn ghi 26 chỉ số tĩnh, 6 điểm phân loại, độ chắc chắn, độ bất đồng, lời nói chỉ gom lại.
5. Các trang còn lại: lời nói rút gọn nhưng không mất ý nào đang có trên slide.
