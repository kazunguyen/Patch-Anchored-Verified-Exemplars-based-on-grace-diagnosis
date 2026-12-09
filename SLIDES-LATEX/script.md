# Kịch bản trình bày bảo vệ KLTN (Script)

Tài liệu này lưu lời dẫn cho từng slide, biên soạn ngắn gọn theo đúng nhịp chuyển trang (tốc độ nói học thuật khoảng `130–150` từ/phút). Khi thuyết trình không đọc lại chữ trên slide mà dẫn mắt hội đồng vào sơ đồ, con số và biểu đồ.

---

## Phần 01: Đặt vấn đề (Slides 01–04, dự kiến ~2 phút)

### Slide 01 -- Trang bìa (~50 từ)

> "Em kính chào các thầy cô trong Hội đồng. Em là Nguyễn Quang Dũng, sinh viên ngành Khoa học máy tính, lớp QH-2023-I/CQ-I-CS3. Hôm nay em xin trình bày khóa luận tốt nghiệp với đề tài Nghiên cứu tái lập và đánh giá về phát hiện lỗ hổng mã nguồn bằng mô hình ngôn ngữ lớn, dưới sự hướng dẫn của TS. Nguyễn Đại Thọ."

### Slide 02 -- Nội dung trình bày (~50 từ)

> "Bài trình bày của em gồm năm phần. Đầu tiên em nêu bối cảnh, phương pháp GRACE và sáu câu hỏi nghiên cứu. Phần hai trình bày việc tái lập và chẩn đoán GRACE. Từ kết quả đó, phần ba đề xuất phương pháp LAVE, phần bốn đánh giá thực nghiệm, cuối cùng là kết luận và hướng phát triển."

### Slide 03 -- Bối cảnh và phương pháp GRACE gốc (~80 từ)

> "Bài toán em quan tâm là phát hiện và xếp hạng lỗ hổng mã C/C++ ở cấp hàm. Các mô hình học sâu cho bài toán này tốn nhiều chi phí huấn luyện, chẳng hạn IVDetect mất gần mười ngày trên Big-Vul, đồng thời phụ thuộc vào dữ liệu gán nhãn vốn khan hiếm và nhiễu. GRACE, công bố trên tạp chí Journal of Systems and Software năm 2024, tránh huấn luyện bằng cách đưa đồ thị thuộc tính mã, gọi tắt là CPG, và một ví dụ truy xuất vào prompt của GPT-4, và báo cáo F1 vượt sáu mô hình học sâu đối chứng."

### Slide 04 -- Khoảng trống nghiên cứu và sáu câu hỏi (~90 từ)

> "Tuy vậy, GRACE gốc còn ba khoảng trống. Thứ nhất, nghiên cứu chỉ thử một LLM đóng là GPT-4, và thí nghiệm bỏ thành phần chỉ chạy trên 30% split test. Thứ hai, kết quả chỉ đo bằng F1 trên nhãn rời, nên không tách được khả năng xếp hạng khỏi việc đoán dương nhiều hơn: một bộ luôn đoán có lỗ hổng đã đạt F1 62,95% trên Devign. Thứ ba, còn thiếu các đối chứng cơ chế như prompt chỉ có mã nguồn. Từ đó em đặt năm câu hỏi chẩn đoán GRACE, và câu hỏi thứ sáu về việc khai thác chính phản ứng của LLM."

---

## Phần 02: Tái lập và chẩn đoán GRACE (Slides 05–12, dự kiến ~3,5–4 phút)

### Slide 05 -- Tái lập GRACE trên Qwen3-Coder (~75 từ)

> "Bước sang phần hai, để kiểm định nhóm câu hỏi RQ1 đến RQ5, em tái lập GRACE trên hai bộ dữ liệu Devign và ReVeal sau khi làm sạch tập huấn luyện để tránh trùng lặp với kiểm thử. Thay cho GPT-4 đã ngừng API, em dùng mô hình mở Qwen3-Coder-30B-A3B và trích trực tiếp hiệu logit tại token trả lời để thu được điểm xác suất liên tục trên toàn bộ 15 cấu hình prompt, gọi là arm. Bốn arm chính là B0 chỉ có mã nguồn, B1 thêm CPG, B2 thêm một ví dụ, tức GRACE đầy đủ, và B3 thay ví dụ bằng cặp đối lập."

### Slide 06 -- Giao thức kiểm định: Bootstrap ghép cặp và biên delta (~70 từ)

> "Vì các hàm cùng commit hay cùng tệp không độc lập, em áp dụng bootstrap ghép cặp 5.000 lượt theo nhóm để ước lượng khoảng tin cậy 95% cho hiệu số giữa hai cấu hình. AUROC và AP đo khả năng xếp hạng hàm có lỗ hổng lên trên, không phụ thuộc ngưỡng, còn MCC đo chất lượng phân loại tại ngưỡng khóa trên validation. Em đặt trước biên lợi ích đáng kể là 0,02 cho AUROC và 0,03 cho MCC: khi cận trên khoảng tin cậy nhỏ hơn biên này, ta đủ bằng chứng loại trừ lợi ích đáng kể thay vì chỉ nói chưa kết luận được."

### Slide 07 -- RQ1: Không tái lập được lợi thế của GRACE (~80 từ)

> "Kết quả câu hỏi RQ1 cho thấy một sự đối lập rõ rệt. Trong bài báo gốc, việc giữ đủ đồ thị và ví dụ giúp F1 tăng dương đều đặn. Nhưng trên bản tái lập đo bằng AUROC, bảy trên tám phép so sánh loại trừ lợi ích đáng kể từ 0,02 trở lên, kể cả khi so với prompt chỉ đưa mã nguồn B0. Ngay cả khi xét lại F1 trên Devign, B2 vẫn thấp hơn bộ phân loại luôn đoán có lỗ hổng."

### Slide 08 -- RQ3 & RQ4: Đồ thị không tăng xếp hạng, ví dụ chỉ dịch chuyển điểm (~80 từ)

> "Tách riêng đồ thị CPG ở câu hỏi RQ3 cũng không đem lại cải thiện xếp hạng nào. Câu trả lời cho nghịch lý F1 nằm ở biểu đồ cột bên phải của RQ4: khi thêm một ví dụ vào prompt, tỷ lệ dự đoán có lỗ hổng tại ngưỡng 0,5 tăng gần 19 điểm phần trăm trên cả hai bộ dữ liệu. Tức là ví dụ chỉ đẩy điểm số dịch chuyển sang vùng dương chứ không giúp mô hình phân biệt lỗi tốt hơn."

### Slide 09 -- RQ2: LLM phản ứng theo nhãn ví dụ, không theo mã ví dụ (~80 từ)

> "Câu hỏi RQ2 bóc tách nguồn tác động của ví dụ truy xuất. Chỉ riêng việc đảo nhãn hiển thị ở arm B2-flip đã khiến 20,28% hàm trên Devign và 10,69% trên ReVeal đổi nhãn dự đoán, trong khi gọi lại cùng một prompt hoàn toàn tất định với 0 mẫu thay đổi. Bảng dưới cho thấy giữ mã bỏ nhãn không tăng AUROC, còn bỏ mã chỉ giữ nhãn lại cải thiện và trên ReVeal vượt cả GRACE đầy đủ."

### Slide 10 -- RQ5: Thử nghiệm cặp ví dụ đối lập (B3) (~75 từ)

> "Nhằm khử thiên lệch một nhãn, em thử nghiệm cặp ví dụ đối lập đã vá kèm phần mô tả khác biệt bảo mật ở nhóm B3. Kết quả cho thấy B3 không cải thiện AUROC trên Devign và làm MCC giảm, còn trên ReVeal chưa đủ bằng chứng. Đáng chú ý, việc đảo nhãn và đổi thứ tự cặp gây ra tỷ lệ đổi dự đoán gần tương đương nhau, nên không có bằng chứng mô hình học được cặp tương phản."

### Slide 11 -- Đối chứng SUP-LR và tác động trùng lặp commit (~80 từ)

> "Ở biểu đồ đối chứng bên trái, một bộ hồi quy logistic đơn giản trên vector mã nguồn CodeT5, gọi là SUP-LR, đạt AUROC vượt xa GRACE trên toàn tập. Tuy nhiên khi tách theo mã commit trên Devign, lợi thế này chủ yếu đến từ 65% hàm trùng commit với tập huấn luyện. Sang 35% hàm thuộc commit hoàn toàn mới, AUROC của SUP-LR giảm mạnh xuống 0,588 và không còn vượt rõ B2 nữa."

### Slide 12 -- Tổng kết Phần 02: Cầu nối sang Phương pháp LAVE (~65 từ)

> "Từ chuỗi kết quả chẩn đoán này, em rút ra hai điểm cốt lõi: chỉnh sửa prompt đơn lẻ không cứu được xếp hạng của GRACE, còn mô hình chỉ dùng mã lại dễ suy giảm trên commit mới. Ngược lại, điểm logit của Qwen phản ứng tất định và mạnh trước biến đổi prompt. Đó chính là cơ sở để phần ba đề xuất phương pháp kết hợp LAVE."

---

## Phần 03: Phương pháp đề xuất LAVE (Slides 13–15, dự kiến ~2,5 phút)

### Slide 13 -- Từ kết quả chẩn đoán đến ý tưởng LAVE (~85 từ)

> "Ba kết luận ở phần hai dẫn tới câu hỏi RQ6. Thêm đồ thị và ví dụ không giúp Qwen phân biệt hàm có lỗ hổng tốt hơn. Nhưng chỉ cần đảo nhãn của ví dụ, giữ nguyên mã nguồn, dự đoán của Qwen đã đổi ở 20,28% hàm Devign và 10,69% hàm ReVeal. Từ quan sát này, em đề xuất khai thác cả điểm dự đoán của LLM lẫn mức thay đổi của điểm khi thông tin trong prompt thay đổi, gộp cùng đặc trưng mã nguồn. Đó là LAVE."

### Slide 14 -- Ý tưởng LAVE qua một hàm cụ thể (Hình 4.1) (~85 từ)

> "Trước khi vào công thức, em minh họa bằng một hàm có lỗ hổng trong tập test Devign. Các bộ phân loại trên mã không thống nhất, xác suất cổng chỉ 0,453, nên PQVE dự đoán sai. GRACE với prompt đầy đủ cho điểm 0,0156, cũng bỏ sót. Nhưng chỉ đảo nhãn ví dụ, điểm nhảy lên 0,9992. LAVE đọc được cú nhảy này qua các độ nhạy, cho xác suất 0,632, vượt ngưỡng 0,42 và dự đoán đúng."

### Slide 15 -- Kiến trúc mô hình cải tiến: hai nhánh, 149 biến, hồi quy logistic (~85 từ)

> "Về kiến trúc, mỗi hàm đi qua hai nhánh độc lập. Nhánh mã nguồn tạo 34 đặc trưng nền SRC-34 từ chỉ số tĩnh và các bộ phân loại đã khóa. Nhánh GRACE gọi Qwen 14 lượt, rút gọn thành 10 điểm, rồi tính ba độ nhạy trên thang log-odds khi đảo hoặc bỏ nhãn ví dụ. Độ nhạy được nhân với SRC-34 thành 102 biến tương tác. Tổng 149 biến đi vào hồi quy logistic, huấn luyện trên validation và khóa trước khi chấm test. Bỏ nhánh GRACE thì còn mô hình đối chứng PQVE."

---

## Phần 04: Đánh giá thực nghiệm (Slides 16–21, dự kiến ~4 phút)

### Slide 16 -- Kết quả chính trên split test (~50 từ)

> "Bước sang phần bốn, biểu đồ cho thấy trên split test của cả Devign và ReVeal, LAVE đạt AP, AUROC và MCC cao nhất, AUROC 0,7353 và 0,8107. Ngưỡng của mọi mô hình đều được khóa trên validation. Tuy vậy, phép so sánh quyết định là ở slide tiếp theo."

### Slide 17 -- Bằng chứng hiệu quả: LAVE so với PQVE (~90 từ)

> "Phép so sánh quan trọng nhất là LAVE với PQVE, vì cả hai dùng cùng 34 đặc trưng nền của mã nguồn, LAVE chỉ thêm tín hiệu từ Qwen và các tích tương tác. Trên Devign, AUROC tăng 0,0230 và MCC tăng 0,0613. Trên ReVeal, AUROC tăng 0,0267 và MCC tăng 0,0701. Cả bốn khoảng tin cậy 95% đều nằm trên 0. Với AP, mức tăng 0,1295 trên ReVeal có khoảng tin cậy hỗ trợ, còn trên Devign tăng 0,0149 nhưng khoảng tin cậy vẫn chứa 0, nên em chưa khẳng định."

### Slide 18 -- Khi bỏ 102 tích tương tác: PQVE, LAVE-47, LAVE (~90 từ)

> "Để tách đóng góp, em đặt ba mô hình cạnh nhau: PQVE 34 đặc trưng, LAVE-47 thêm 10 điểm và 3 độ nhạy của Qwen, và LAVE đầy đủ thêm 102 tích tương tác. LAVE-47 đã tốt hơn PQVE về MCC trên Devign và AP trên cả hai bộ. Nhưng chỉ LAVE đầy đủ vượt PQVE ở cả AUROC lẫn MCC trên cả hai bộ. Các tích không tốn thêm lượt gọi LLM nào. Em cũng thừa nhận chúng chủ yếu giúp ReVeal, AP tăng 0,0794, còn trên Devign gần như không thêm."

### Slide 19a -- Ma trận nhầm lẫn: LAVE sửa được gì so với PQVE (~75 từ)

> "Xét ở mức từng hàm tại ngưỡng đã khóa, LAVE tác động khác nhau trên hai bộ. Trên Devign, LAVE chủ yếu tăng phát hiện: sửa 308 ca sai của PQVE, làm sai thêm 234, ròng tăng 74 ca đúng và F1 lên 0,656. Trên ReVeal, nơi hàm lỗi chỉ chiếm khoảng 10%, LAVE chủ yếu xóa cảnh báo giả, số báo giả giảm từ 201 xuống 108 và Precision tăng từ 0,36 lên 0,49."

### Slide 19b -- Phân tích đóng góp của các thành phần: đảo nhãn rõ nhất (~80 từ)

> "Để biết lợi ích đến từ đâu, em bỏ lần lượt từng khối và từng nhóm tín hiệu. Không khối nào riêng lẻ đạt biên ở cả AUROC lẫn MCC, nên lợi ích của LAVE là cộng dồn. Trong các tín hiệu GRACE, phản ứng khi nhãn ví dụ bị đảo đóng góp rõ nhất: trên ReVeal, bỏ nó làm MCC giảm 0,043, vượt biên. Ngược lại, xóa nhãn và ví dụ ngẫu nhiên gần như không đóng góp về xếp hạng."

### Slide 21 -- Chi phí và độ tin cậy: ba câu hỏi cần trả lời thẳng (~95 từ)

> "Em xin chủ động trả lời ba câu hỏi. Về chi phí, LAVE cần 14 lượt gọi Qwen, gấp 14 lần GRACE, nhưng mỗi lượt chỉ đọc logit token đầu và chạy song song được, và bốn lượt gần như không đóng góp có thể bỏ. Về chồng lấn, 65% hàm test Devign thuộc commit đã có trong train. Việc LAVE và PQVE cùng đặc trưng nền làm phép so sánh công bằng hơn, nhưng chưa đủ để khẳng định chồng lấn không ảnh hưởng mức chênh. Cuối cùng, test đã được xem khi thăm dò, nên kết quả có thể lạc quan."

---

## Phần 05: Kết luận và hướng phát triển (Slides 22–24, dự kiến ~2 phút)

### Slide 22 -- Kết luận và hạn chế (~85 từ)

> "Tóm lại, năm câu hỏi đầu cho thấy trên bản tái lập, đồ thị và ví dụ không giúp LLM xếp hạng tốt hơn, ví dụ chỉ dịch chuyển điểm và LLM phản ứng theo nhãn ví dụ. Câu hỏi thứ sáu trả lời có: LAVE biến chính phản ứng đó thành tín hiệu và vượt PQVE trên cả hai bộ dữ liệu. Em cũng nhận thức các hạn chế, quan trọng nhất là split test đã được xem trong giai đoạn thăm dò, mới thử một LLM, và chi phí 14 lượt gọi cho mỗi hàm."

### Slide 23 -- Hướng phát triển (~70 từ)

> "Từ các hạn chế đó, em đề xuất năm hướng. Ưu tiên trước nhất là chạy lại LAVE đã khóa trên dữ liệu chưa từng xem như PrimeVul, rồi lặp lại trên nhiều LLM. Để giảm chi phí, có thể bỏ bốn lượt gọi gần như không đóng góp hoặc chỉ gọi LLM cho các hàm mà bộ phân loại trên mã chưa chắc chắn. Xa hơn là mở rộng sang ngôn ngữ khác và định vị dòng gây lỗi."

### Slide 24 -- Cảm ơn (~20 từ)

> "Phần trình bày của em đến đây là kết thúc. Em xin chân thành cảm ơn Hội đồng đã lắng nghe và kính mời Hội đồng đặt câu hỏi."

> *Slide 25–27 (Phụ lục A, B, C) chỉ mở khi Hội đồng hỏi về khác biệt giữa bài báo và mã nguồn GRACE (A), quy trình làm sạch train (B) hoặc pool cặp đối lập B3 (C).*
