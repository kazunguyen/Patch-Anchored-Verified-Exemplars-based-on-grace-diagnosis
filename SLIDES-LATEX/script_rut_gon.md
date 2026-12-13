# Kịch bản trình bày bảo vệ KLTN, bản rút gọn (khoảng 10–11 phút)

Bản dài vẫn giữ nguyên ở `script.md` để tra khi hội đồng hỏi.

Cả bài khoảng 1.215 âm tiết. Nói ở tốc độ khoảng 115 âm tiết mỗi phút thì cả bài mất khoảng 10 phút 30. Ở tốc độ đo được trong video tập (khoảng 80 âm tiết mỗi phút) thì mất khoảng 15 phút, nên cần tập nói nhanh hơn và không dừng ở trang mục lục. Số âm tiết của từng trang ghi trong ngoặc. Trang mục lục chỉ chuyển slide, không nói.

---
## Phần 1: Đặt vấn đề (trang 1–6, khoảng 2 phút 45)

### Trang 1 -- Tiêu đề (~45)

> "Em kính chào các thầy cô trong Hội đồng. Em là Nguyễn Quang Dũng. Hôm nay em xin trình bày khóa luận của em, với chủ đề: Nghiên cứu tái lập và đánh giá về phát hiện lỗ hổng mã nguồn bằng mô hình ngôn ngữ lớn."

### Trang 2 -- Mục lục

*(Chuyển slide, không nói.)*

### Trang 3 -- Phát hiện lỗ hổng ở cấp hàm (~100)

> "Khi các hệ thống phần mềm ngày càng phát triển, các lỗ hổng bảo mật trong mã nguồn cũng xuất hiện ngày càng nhiều. Vậy bài toán đặt ra là: cho một hàm mã nguồn, ví dụ C/C++, làm thế nào để phân loại hàm đó có lỗ hổng hay không. Một hướng phổ biến hiện nay là học sâu, nhưng đang mắc hai điểm yếu: tốn nhiều chi phí huấn luyện và cần nhiều dữ liệu gán nhãn sạch. In-context Learning tránh được cả hai: không cập nhật tham số, chỉ đưa ví dụ và dữ kiện vào prompt."

### Trang 4 -- GRACE (~60)

> "GRACE là một trong những phương pháp tiêu biểu của hướng này, đã được trích dẫn hơn 300 lần. Với mỗi hàm đích, GRACE truy xuất một ví dụ tương đồng kèm nhãn, dựng đồ thị thuộc tính mã nguồn, ghép vào prompt rồi nhờ GPT-4 phân loại, và công bố F1 tốt hơn các phương pháp học sâu."

### Trang 5 -- Những điều bài báo gốc còn bỏ ngỏ (~65)

> "Tuy vậy, bài báo còn bỏ ngỏ ba điều. Thứ nhất, GRACE chỉ chạy trên GPT-4, nay đã ngừng cung cấp. Thứ hai, GRACE chỉ đọc nhãn rời, nên không thấy LLM phản ứng thế nào khi prompt thay đổi. Thứ ba, bài báo chỉ đo bằng F1, trong khi một bộ luôn đoán có lỗ hổng đã đạt F1 khoảng 63% trên Devign."

### Trang 6 -- Sáu câu hỏi nghiên cứu (~45)

> "Từ đó em đặt sáu câu hỏi nghiên cứu. Bốn câu đầu chẩn đoán GRACE trên LLM mở, câu thứ năm thử cặp ví dụ đối lập, và câu thứ sáu hỏi mức thay đổi điểm khi prompt thay đổi có giúp dự đoán lỗ hổng không."

---

## Phần 2: Tái lập và chẩn đoán GRACE (trang 7–13, khoảng 2 phút 40)

### Trang 7 -- Mục lục

*(Chuyển slide, không nói.)*

### Trang 8 -- Tái lập GRACE trên Qwen3-Coder (~60)

> "Em tái lập GRACE trên Devign và ReVeal với ba khác biệt. Thứ nhất, thay GPT-4 bằng Qwen3-Coder mã nguồn mở. Thứ hai, đọc logit của token 0 và 1 để có điểm dự đoán liên tục thay cho nhãn thô. Thứ ba, thêm các cấu hình đối chứng như đảo nhãn, bỏ nhãn hay dùng ví dụ ngẫu nhiên."

### Trang 9 -- Đánh giá: đo gì và so sánh thế nào (~30)

> "Thay cho F1, em dùng AUROC, AP và MCC, kèm khoảng tin cậy 95% từ bootstrap ghép cặp. Khoảng tin cậy nằm hẳn trên 0 mới coi là tốt hơn thật."

### Trang 10 -- RQ1, RQ3, RQ4: đồ thị và ví dụ chỉ dịch chuyển điểm (~60)

> "Kết quả là lợi ích của GRACE không tái lập được trên Qwen: đồ thị và ví dụ đều không làm AUROC tăng. Thêm ví dụ vẫn làm F1 tăng như bài báo, nhưng là vì mô hình đoán có lỗ hổng nhiều hơn, recall tăng từ 0,26 lên 0,63, chứ không phân biệt tốt hơn. Ví dụ chỉ dịch chuyển điểm."

### Trang 11 -- RQ2: LLM phản ứng mạnh với nhãn của ví dụ (~60)

> "Vậy ví dụ tác động qua kênh nào? Em giữ nguyên mọi thứ, chỉ đảo nhãn của ví dụ. Khoảng 20% số hàm Devign và 11% số hàm ReVeal đổi dự đoán, trong khi gọi lại đúng prompt cũ thì không hàm nào đổi. Vậy LLM phản ứng rất mạnh với nhãn, và đây là phát hiện dẫn tới LAVE."

### Trang 12 -- RQ5: cặp ví dụ đối lập (~35)

> "Một hướng làm mới cho module ví dụ tương đồng mà em áp dụng là cặp ví dụ đối lập, nhưng cặp đối lập cũng không giúp mô hình xếp hạng tốt hơn."

### Trang 13 -- Bộ phân loại trên mã phụ thuộc trùng lặp commit (~60)

> "Trong khi đó, một hồi quy logistic đơn giản trên vector CodeT5, gọi là SUP-LR, lại tốt hơn mọi cấu hình prompt. Nhưng lợi thế này chủ yếu đến từ 65% hàm test Devign thuộc commit đã có trong train. Trên commit mới, SUP-LR giảm rõ còn GRACE thì không, nên hai nguồn có thể bù cho nhau."

---

## Phần 3: Phương pháp đề xuất LAVE (trang 14–19, khoảng 2 phút 20)

### Trang 14 -- Mục lục

*(Chuyển slide, không nói.)*

### Trang 15 -- Từ chẩn đoán đến ý tưởng LAVE (~60)

> "Nếu điểm của LLM thay đổi mạnh và tất định khi prompt thay đổi, thì mức thay đổi đó có mang thông tin về hàm không? Nếu có, ta dùng LLM như một thiết bị đo: đổi prompt có kiểm soát, đo điểm thay đổi ra sao, rồi kết hợp với đặc trưng mã. Đó là ý tưởng của LAVE."

### Trang 16 -- Khác biệt của LAVE so với GRACE (~55)

> "LAVE khác GRACE ở cách dùng LLM. GRACE đưa hàm qua một prompt và lấy một nhãn. LAVE đưa cùng hàm qua mười cấu hình prompt đã dùng khi chẩn đoán, lấy mười điểm liên tục, rồi tính thêm ba độ nhạy, tức mức điểm thay đổi khi đảo nhãn hoặc bỏ nhãn của ví dụ."

### Trang 17 -- Kiến trúc LAVE (~55)

> "Mỗi hàm đi qua hai nhánh. Nhánh mã nguồn tạo 34 đặc trưng, gồm chỉ số tĩnh, điểm của các bộ phân loại học trên train, cùng độ chắc chắn và độ bất đồng của chúng, để LAVE biết khi nào nên dựa vào LLM. Chỉ giữ nhánh này thì ta có mô hình đối chứng PQVE."

### Trang 18 -- Độ nhạy và tích tương tác (~60)

> "Độ nhạy tính trên thang log-odds để chênh lệch gần hai đầu thang không bị nén. Ba độ nhạy nhân với 34 đặc trưng mã thành 102 tích tương tác, để cùng một mức thay đổi được đọc khác nhau tùy hàm. Tổng cộng 149 biến đi vào hồi quy logistic, học trên validation, khóa lại rồi mới chấm test."

### Trang 19 -- Luồng của một hàm đích qua LAVE (~35)

> "Tóm lại, một hàm đích đi song song qua hai nhánh: nhánh mã nguồn tính 34 đặc trưng, nhánh GRACE gọi Qwen 14 lượt. Bộ gộp nhận tất cả và cho ra xác suất có lỗ hổng."

---

## Phần 4: Đánh giá (trang 20–24, khoảng 1 phút 25)

### Trang 20 -- Mục lục

*(Chuyển slide, không nói.)*

### Trang 21 -- Kết quả chính trên split test (~25)

> "Trên tập test, so với GRACE, SUP-LR và PQVE, LAVE cao nhất ở cả ba chỉ số, trên cả hai bộ dữ liệu Devign và ReVeal."

### Trang 22 -- Đóng góp của nhánh LLM: LAVE so với PQVE (~55)

> "Phép so sánh quan trọng nhất là với PQVE, vì hai mô hình chỉ khác nhau ở tín hiệu LLM. LAVE tăng AUROC khoảng 0,02 đến 0,03 và MCC khoảng 0,06 đến 0,07 trên cả hai bộ, khoảng tin cậy đều nằm trên 0. Vậy tín hiệu từ LLM thật sự có ích."

### Trang 23 -- Đóng góp của các khối đầu vào (~45)

> "Tách theo từng khối, trên Devign chỉ cần thêm điểm và độ nhạy từ LLM là mô hình đã tốt hơn rõ, còn tích tương tác gần như không thêm gì. Trên ReVeal thì phải có cả hai khối, LAVE mới vượt PQVE rõ rệt."

### Trang 24 -- Đóng góp của từng tín hiệu từ LLM (~40)

> "Khi bỏ từng tín hiệu, đảo nhãn và đồ thị trong prompt GRACE đóng góp rõ, nhưng chỉ trên ReVeal. Điều này khớp với RQ2: chính nhãn của ví dụ, thứ làm GRACE dao động, lại là tín hiệu có ích nhất."

---

## Phần 5: Kết luận (trang 25–28, khoảng 1 phút 25)

### Trang 25 -- Mục lục

*(Chuyển slide, không nói.)*

### Trang 26 -- Trả lời sáu câu hỏi (~60)

> "Tóm lại, khóa luận có hai đóng góp. Thứ nhất, bản tái lập có đối chứng cho thấy trên Qwen, đồ thị và ví dụ không giúp xếp hạng tốt hơn, còn LLM phản ứng mạnh với nhãn. Thứ hai, từ phản ứng đó, em đề xuất LAVE, tốt hơn PQVE cả về AUROC lẫn MCC trên hai bộ dữ liệu."

### Trang 27 -- Hạn chế và hướng phát triển (~70)

> "Nghiên cứu còn những hạn chế: split test đã được xem khi thăm dò, 65% hàm test Devign trùng commit với train, kết luận mới đúng với một LLM và hai bộ dữ liệu C/C++, và LAVE tốn 14 lượt gọi LLM mỗi hàm. Hướng tiếp theo là chạy LAVE đã khóa trên PrimeVul, thử LLM khác, và chỉ gọi LLM khi bộ phân loại trên mã chưa chắc chắn."

### Trang 28 -- Cảm ơn (~25)

> "Phần trình bày của em đến đây là kết thúc. Em xin cảm ơn Hội đồng đã lắng nghe và kính mời Hội đồng đặt câu hỏi."

---

## Ghi chú: slide đã sửa cho khớp script này

- Trang 5 (`04_van_de`) chỉ còn ba điều bỏ ngỏ.
- Trang 10 là slide mới `08_rq1_rq3_rq4`, gộp hai slide RQ1/RQ3 và RQ4 cũ. Hai slide cũ chuyển sang `nen.tex`.
- Trang 19 là slide mới `17_luong`, chỉ còn sơ đồ luồng, không có số liệu. Slide ví dụ `mov_update_dts_shift` (`17_vi_du`) chuyển sang `nen.tex`.
- Giữ nguyên: năm trang mục lục (chỉ chuyển slide), trang 9 (biểu đồ bốn mức kết luận vẫn cần, vì trang 23–24 tô màu theo các mức đó) và trang 12 (RQ5, bảng hai dòng khớp với câu nói).
- Bộ slide chính còn 28 trang (cũ: 29).
