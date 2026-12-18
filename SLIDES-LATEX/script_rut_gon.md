# Kịch bản trình bày bảo vệ KLTN, bản rút gọn (khoảng 11 phút 50 nếu nói đúng script)

---
## Phần 1: Đặt vấn đề (trang 1–5, nói thử 3 phút 16)

### Trang 1 -- Tiêu đề (~45)

> Em kính chào các thầy cô trong Hội đồng.
> Em là Nguyễn Quang Dũng.
> Hôm nay em xin trình bày khóa luận của em, với chủ đề: Nghiên cứu tái lập và đánh giá về phát hiện lỗ hổng mã nguồn bằng mô hình ngôn ngữ lớn.

### Trang 2 -- Mục lục

*(Chuyển slide, không nói.)*

### Trang 3 -- Phát hiện lỗ hổng ở cấp hàm (~65)
> Trong bối cảnh các hệ thống phần mềm ngày càng phát triển, các lỗ hổng bảo mật xuất hiện cũng nhiều hơn. Một bộ phận các lỗ hổng bảo mật nằm ngay trong mã nguồn từng hàm
> Vậy khi có bài toán đặt ra là: cho một hàm C/C++, phân loại hàm đó có lỗ hổng hay không, và có định lượng được xác suất hàm đó có lỗ hổng không.
>
> Hướng phổ biến hiện nay là học sâu, nhưng mắc hai điểm yếu:
> - tốn nhiều chi phí tài nguyên và thời gian huấn luyện,
> - và cần nhiều dữ liệu gán nhãn sạch.
>
> In-context Learning tránh được cả hai vì không cần huấn luyện, chỉ đưa ví dụ và dữ kiện vào prompt để LLM học trong ngữ cảnh.

### Trang 4 -- GRACE (~60)

> GRACE là một trong những phương pháp nổi bật của hướng nghiên cứu này, khi đã được trích dẫn hơn 300 lần trong các bài báo khác nhau.
>
> Với mỗi hàm đích, GRACE tạo 2 luồng thông tin:
> - truy xuất từ tập train đã gán nhãn một ví dụ tương đồng, gồm mã nguồn và nhãn có hay không có lỗ hổng của ví dụ,
> - dựng đồ thị thuộc tính mã nguồn của hàm đích, gọi tắt là CPG, gồm danh sách nút và danh sách cạnh,
> ghép vào prompt rồi nhờ một mô hình LLM, ở đây là GPT-4 phân loại.
>
> Bài báo công bố F1 tốt hơn các phương pháp học sâu được dùng để đối chứng, và cả 2 luồng thông tin đều có đóng góp vào kết quả chung.

### Trang 5 -- Đã có mã nguồn, vì sao vẫn cần tái lập GRACE? (~160)

> Tuy Tác giả đã công bố mã nguồn, nhưng em vẫn cần tái lập và chẩn đoán lại GRACE vì nghiên cứu còn để ngỏ ba điểm sau.
>
> **Thứ nhất**, GRACE chỉ được thử với GPT-4, một LLM đóng, nay đã ngừng cung cấp.
> Vì vậy, điều em đặt ra là liệu lợi thế của GRACE có tái lập được trên một môi trường thực nghiệm mới, với một LLM mã nguồn mở hay không.
>
> **Thứ hai**, bài báo chỉ cho thấy đóng góp của mỗi luồng thông tin vào kết quả của GRACE, chưa cho thấy thành phần nào của luồng gây tác động, chẳng hạn ví dụ tương đồng giúp LLM phân biệt tốt hơn, hay chỉ kéo dự đoán theo nhãn.
>
> **Thứ ba**, GRACE chưa định lượng được xác suất một hàm có lỗ hổng, vì chỉ lấy câu trả lời có hoặc không từ phản hồi của LLM, rồi tính các chỉ số như F1 trên các nhãn đó.
> Nhưng F1 cao chưa chắc là mô hình phân biệt tốt: trên test Devign, luôn đoán có lỗ hổng đã đạt F1 62,95%.
> Vì vậy, thay vì đọc nhãn, em lấy logit, tức điểm thô LLM tính cho các token trong bộ từ vựng trước khi phản hồi, rồi tính ra xác suất dự đoán, tức xác suất mô hình cho rằng hàm đích có lỗ hổng.
> Sắp các hàm theo xác suất này từ cao xuống thấp, ta được một bảng xếp hạng: mô hình càng tốt thì hàm có lỗ hổng càng nằm ở phía trên.
>
> Và khi prompt thay đổi, xác suất này thay đổi bao nhiêu, có chứa thông tin giúp dự đoán lỗ hổng không? Đó là câu hỏi dẫn tới cải tiến của em.


---

## Phần 2: Tái lập và chẩn đoán GRACE (trang 6–9, nói thử 2 phút 13)

### Trang 6 -- Mục lục

*(Chuyển slide, không nói.)*

### Trang 7 -- Phạm vi tái lập(~95)

> Để trả lời các câu hỏi nghiên cứu ở trên, trước hết em tái lập GRACE trên nền tảng kết hợp mô tả trong bài báo gốc và mã nguồn các tác giả công bố.
>
<!-- > Có một bước em phải tự dựng lại: mã công bố chỉ đọc dữ liệu đã xử lý sẵn, nên em tạo đồ thị CPG từ mã thô bằng công cụ Joern.
> -->
> Từ đó, em chủ động thay đổi một số điểm: 
> - thay GPT-4 bằng Qwen3-Coder, 
> - chạy đánh giá: trên toàn bộ tập test, 
> - dựa trên xác suất dự đoán từ logit thay vì đọc nhãn từ phản hồi, 
> - bằng AUROC, AP đo khả năng xếp hạng và MCC đo khả năng phân loại, kèm khoảng tin cậy, 
> - và thực hiện nhiều phép thử biến đổi hai luồng thông tin hơn, tổng cộng 15 cấu hình prompt chia làm 4 nhóm như bảng bên dưới.
>
> Mục đích của những thay đổi này là kiểm tra lợi thế của GRACE có tái lập được không, và mỗi luồng thông tin đóng góp gì vào kết quả.

### Trang 8 -- RQ1, 3: Lợi thế của đồ thị và ví dụ có tái lập được? (~90)
> Với Câu hỏi nghiên cứu 1 và 3: lợi thế của đồ thị và ví dụ có tái lập được không.
> Kết quả thực nghiệm cho thấy thêm đồ thị hay ví dụ đều không làm AUROC, tức khả năng xếp hạng của mô hình, tăng đáng kể.
> Vậy câu trả lời là không: lợi thế mà bài báo công bố cho GRACE khi có đồ thị và ví dụ không được tái lập trong điều kiện thực nghiệm này.
>
> Ví dụ tương đồng chỉ khiến LLM đoán có lỗ hổng nhiều hơn hẳn, chứ không giúp xếp hạng tốt hơn.

### Trang 9 -- RQ2, 4: Ví dụ giúp phân biệt, hay kéo dự đoán theo nhãn? (~60)

> Với RQ2 và 4, em hỏi ví dụ giúp LLM phân biệt tốt hơn, hay chỉ kéo dự đoán theo nhãn. Và như kết luận ở slide trước, ví dụ không giúp xếp hạng tốt hơn. Vậy phần mã hay phần nhãn của ví dụ làm LLM đổi dự đoán?
>
> Trong thử nghiệm giữ nguyên toàn bộ mã, chỉ đảo nhãn trong luồng ví dụ tương đồng, tức có lỗ hổng thành không có lỗ hổng và ngược lại, kết quả cho ra là 20,28% số hàm Devign và 10,69% số hàm ReVeal đổi dự đoán, trong khi gọi lại đúng prompt cũ thì không hàm nào đổi.
>
> Vậy câu trả lời là ví dụ chỉ kéo dự đoán theo nhãn: LLM phản ứng rất mạnh với nhãn của ví dụ, việc này hoàn toàn không phải là ngẫu nhiên.

<!-- ### Dự phòng -- Bộ phân loại trên mã phụ thuộc trùng lặp commit (slide đã chuyển sang nen.pdf, không nói trong bài)

> Trong khi đó, một hồi quy logistic đơn giản dự đoán trên vector CodeT5 của mã nguồn, gọi là SUP-LR, lại tốt hơn mọi cấu hình prompt của GRACE.
>
> Nhưng lợi thế này chủ yếu đến từ 65% hàm test Devign thuộc commit đã có trong train.
>
> Trên commit mới, SUP-LR giảm rõ còn GRACE thì không, nên hai nguồn thông tin này có thể bù đắp cho nhau. -->

---

## Phần 3: Phương pháp đề xuất LAVE (trang 10–16, nói thử 5 phút 45)

### Trang 10 -- Mục lục

*(Chuyển slide, không nói.)*

### Trang 11 -- Từ chẩn đoán đến ý tưởng LAVE (~80)

> Qua các kết quả tái lập và chẩn đoán trên, có thể thấy xác suất dự đoán của mô hình cho cùng một hàm thay đổi khi thông tin đưa vào prompt thay đổi có kiểm soát, đặc biệt là việc đảo nhãn ví dụ làm xác suất dự đoán dịch chuyển mạnh.
> Vậy mức thay đổi đó có giúp phân loại hàm có lỗ hổng không?
>
> Nếu có, ta có thể dùng LLM như một thiết bị đo, bằng việc đổi prompt có kiểm soát, rồi đo xác suất dự đoán thay đổi ra sao, rồi kết hợp với đặc trưng mã nguồn, để phân loại hàm
>
> Đó là ý tưởng của LAVE, bộ đánh giá lỗ hổng tăng cường bằng LLM.

### Trang 12 -- Ví dụ giả định: cùng xác suất, phản ứng khác nhau (~75)

> Để hiểu cơ chế của LAVE, chúng ta có ví dụ, giả sử hai hàm A và B được LLM chấm cùng xác suất dự đoán 0,8 với prompt gốc.
> Khi chỉ đảo nhãn của ví dụ, xác suất của hàm A gần như giữ nguyên, còn xác suất của hàm B giảm mạnh xuống 0,2.
>
> Nếu chỉ nhìn một xác suất dự đoán thì không phân biệt được hai hàm này, nhưng mức thay đổi khi thay đổi prompt thì có.
> LAVE đo mức thay đổi đó trên từng hàm và dùng nó làm đặc trưng để phân loại.

<!-- ### Dự phòng -- Khác biệt của LAVE so với GRACE (slide đã chuyển sang nen.pdf, không nói trong bài)

> LAVE khác GRACE ở cách dùng LLM.
> - GRACE đưa hàm qua một prompt duy nhất và lấy một nhãn có hoặc không.
> - LAVE đưa cùng hàm đó qua nhiều phiên bản prompt, và lấy điểm dự đoán liên tục từ mỗi phiên bản.
>
> Nhìn tổng quan các điểm dự đoán, LAVE biết được LLM phản ứng thế nào khi các thông tin được đưa thêm vào prompt thay đổi.
>
> Cuối cùng, LAVE đưa các tín hiệu này cùng đặc trưng mã nguồn vào một hồi quy logistic để phân loại. -->

### Trang 13 -- Sơ đồ tổng thể của LAVE (~165)

> Đi sâu hơn vào kiến trúc tổng thế, LAVE gồm hai nhánh song song.
>
> Nhánh thứ nhất là nhánh mã nguồn, chỉ đọc mã, không gọi LLM, và tạo ra 34 đặc trưng mã nguồn: các chỉ số tĩnh như kích thước hàm, xác suất dự đoán của các bộ phân loại đơn giản trên mã, cùng độ chắc chắn và độ bất đồng giữa chúng.
>
> Nếu chỉ dùng riêng nhánh này để phân loại, ta có mô hình đối chứng PQVE.
>
> Nhánh thứ hai là nhánh GRACE: gọi LLM 14 lượt trên các phiên bản prompt, cho ra 10 xác suất dự đoán và 3 độ nhạy với nhãn.
>
> Cộng thêm 102 tích tương tác giữa 3 độ nhạy nhãn và 34 đặc trưng mã nguồn, LAVE có 149 đầu vào, đưa vào một hồi quy logistic để ra xác suất dự đoán và so với ngưỡng để có phân loại.

### Trang 14 -- Luồng của một hàm đích qua LAVE, kèm ví dụ (~125)

> Để thấy rõ luồng hoạt động trên với một ví dụ cụ thể, ta lấy một hàm có lỗ hổng trong bộ test Devign và cho nó đi qua LAVE:
> - Ở nhánh mã nguồn, nếu chỉ dùng nhánh này như PQVE thì xác suất dự đoán là 0,437, dưới ngưỡng tau, nên đoán hàm không có lỗ hổng, tức là đoán sai.
> - Song song, ở nhánh GRACE, với cấu hình prompt gốc giữ nhãn thật của ví dụ, LLM cho xác suất dự đoán 0,016. Nhưng khi đảo nhãn ví dụ, xác suất vọt lên 0,999.
> - Cuối cùng, khi gộp hai nhánh, LAVE cho xác suất dự đoán 0,632, trên ngưỡng tau, nên đoán hàm có lỗ hổng, tức là đoán đúng.

### Trang 15 -- Tín hiệu từ LLM: 10 xác suất dự đoán và 3 độ nhạy với nhãn (~140)

> Trên nhánh GRACE, từ 10 biến ban đầu là 10 xác suất dự đoán, tương ứng với các phiên bản prompt khác nhau
>
> Ta sinh ra thêm được 3 biến nữa là 3 độ nhạy với nhãn, tức là mức thay đổi của xác suất dự đoán khi nhãn của ví dụ bị cố ý tác động, như đảo nhãn hay bỏ nhãn

> Với hàm ví dụ vừa rồi, mức thay đổi khi đảo nhãn âm rất lớn, vì xác suất sau khi đảo nhãn cao hơn hẳn xác suất gốc.
>
> Cần 3 độ nhạy này vì hồi quy logistic chỉ cộng các biến, không tự tính được hiệu, nên phải đưa độ nhạy vào như biến riêng.

### Trang 16 -- Vì sao cần tích tương tác (~110)

> Sau đó, em lấy 3 độ nhạy với nhãn nhân với 34 đặc trưng mã nguồn, được 102 tích tương tác.
>
> Vì sao cần các tích này? Hồi quy logistic chỉ cộng các biến, nên tác động của mỗi biến đến kết quả chung là cố định, không phụ thuộc biến khác, trong khi có lý do để tin rằng độ nhạy với nhãn có tương tác với các đặc trưng mã nguồn. Như ta có thể thấy ở đây, nếu không có tích, cùng một mức thay đổi q2 luôn có cùng một trọng số kappa ở mọi hàm.
> Khi thêm tích giữa q2 và một đặc trưng mã h, trọng số của q2 trở thành kappa cộng gamma nhân h, tức là thay đổi theo từng hàm.
> Ngược lại, trọng số của h cũng trở thành theta cộng gamma nhân q2, tức hai biến điều chỉnh tác động của nhau.

---

## Phần 4: Đánh giá (trang 17–20, nói thử 2 phút 37)

### Trang 17 -- Mục lục

*(Chuyển slide, không nói.)*

### Trang 18 -- Kết quả tổng quan (~90)

> Để thấy được hiệu quả của LAVE so với các phương pháp khác. Em so LAVE với bốn mô hình đối chứng: B0 chỉ có mã hàm đích trong prompt, GRACE, SUP-LR là bộ phân loại hồi quy logistic đơn giản trên vector CodeT5 của hàm, và PQVE, trên tập test Devign và ReVeal.
> Với 3 độ đo: AUROC và AP đo khả năng xếp hạng, còn MCC đo khả năng phân loại.
>
> Kết quả là LAVE có điểm cao nhất ở cả ba chỉ số, trên cả hai bộ dữ liệu.

### Trang 19 -- RQ6: Mức thay đổi xác suất dự đoán có giúp phát hiện lỗ hổng? (~95)

> Và để trả lời câu hỏi nghiên cứu số 6, về việc mức thay đổi xác suất dự đoán khi đổi prompt có giúp phát hiện lỗ hổng không, em làm thêm thực nghiệm tính hiệu số giữa LAVE và PQVE với khoảng tin cậy 95%.
>
> Kết quả là trên cả 2 bộ dữ liệu, mức cải thiện của LAVE trên phần lớn các chỉ số đều có bằng chứng rõ ràng.
>
> Điều đó chứng minh, tín hiệu từ LLM có ích cho việc phân loại hàm có lỗ hổng.

### Trang 20 -- RQ6.1: Các khối đầu vào nhận tín hiệu từ LLM đóng góp thế nào? (~110)
> Tiếp theo, với câu hỏi phụ RQ6.1, em hỏi các khối đầu vào nhận tín hiệu từ LLM đóng góp thế nào. Để trả lời, em lần lượt thêm vào PQVE: 10 xác suất dự đoán thành LAVE-44, rồi 3 độ nhạy với nhãn thành LAVE-47, rồi 102 tích tương tác thành LAVE.
>
> Xác suất dự đoán và độ nhạy với nhãn đều có bằng chứng cải thiện, còn tích tương tác thì dấu hiệu cải thiện tuy chưa rõ bằng nhưng có cải thiện ở khả năng xếp hạng trên ReVeal.
>
> Vì vậy, phần lớn lợi ích của LAVE so với PQVE đến từ các tín hiệu của LLM, và các khối đầu vào có dùng tín hiệu LLM đều có bằng chứng đóng góp vào kết quả chung
---

## Phần 5: Kết luận (trang 21–24, nói thử 1 phút 39)

### Trang 21 -- Mục lục

*(Chuyển slide, không nói.)*

### Trang 22 -- Đóng góp và kết luận (~120)

> Để kết luận lại, khóa luận của em có hai đóng góp.
>
> **Thứ nhất**, bản tái lập có đối chứng của GRACE trên một môi trường thực nghiệm mới, với một LLM mã nguồn mở.
> Qua bản tái lập này, em thấy đồ thị và ví dụ chưa giúp xếp hạng tốt hơn, nhưng LLM phản ứng rất mạnh khi đảo nhãn của ví dụ.
>
> **Thứ hai**, từ chính phản ứng đó, em đề xuất phương pháp LAVE: dùng LLM như một thiết bị đo, lấy xác suất dự đoán của LLM trên các phiên bản prompt khác nhau và mức thay đổi giữa chúng làm đặc trưng, đặc biệt là độ nhạy với nhãn trên từng hàm, và cho độ nhạy và đặc trưng mã điều chỉnh tác động của nhau qua tích tương tác.
> Trong điều kiện thực nghiệm này, LAVE tốt hơn GRACE và các phương pháp đối chứng khác, và các khối tín hiệu trong LAVE đều thể hiện được đóng góp của mình vào kết quả chung.

### Trang 23 -- Hạn chế và hướng phát triển (~85)

> Tuy vậy, nghiên cứu của em còn những hạn chế sau:
> - bộ test đã được xem trong quá trình thử nghiệm, và 65% hàm test Devign trùng commit với tập train, nên kết quả có thể lạc quan,
> - Môi trường thực nghiệm hẹp, dẫn đến kết luận mới chỉ đúng với một LLM và hai bộ dữ liệu nhỏ trên ngôn ngữ C/C++,
> - và LAVE tốn nhiều lượt gọi LLM mỗi hàm.
>
> Hướng tiếp theo của em là mở rộng sang nhiều LLM, bộ dữ liệu và ngôn ngữ khác, đồng thời giảm số lượt gọi LLM để LAVE tối ưu hơn về chi phí tài nguyên.

### Trang 24 -- Cảm ơn (~25)

> Phần trình bày của em đến đây là kết thúc.
> Em xin cảm ơn Hội đồng đã lắng nghe và kính mời các thầy cô đặt câu hỏi ạ.

---
<!-- 
## Ghi chú: slide đã sửa cho khớp script này

- Trang 5 là slide mới `04_van_de_cau_hoi`, gộp slide bỏ ngỏ và slide sáu câu hỏi: mỗi điều bỏ ngỏ nối sang các RQ nó dẫn tới (GPT-4 → RQ1; bật/tắt cả thành phần → RQ2, RQ3, RQ5; F1 trên một nhãn → RQ4, RQ6). Hai slide cũ `04_van_de`, `05_cau_hoi` không còn được nạp.
- Phần tái lập còn hai slide nội dung và slide SUP-LR. Trang 7 (`08_rq1_rq3_rq4`) đổi tiêu đề thành "Tái lập trên Qwen3-Coder: đồ thị và ví dụ không tăng AUROC" và có thêm một dòng thiết lập ngay dưới tiêu đề.
- Chuyển sang `nen.tex`: thiết lập tái lập (`06_tai_lap`), phương thức đánh giá (`07_cach_doc`), RQ5 (`11_rq5`) và đóng góp của từng tín hiệu từ LLM (`21_thanh_phan`).
- Trang 15 (`17_luong`) vẫn là sơ đồ luồng, có thêm số liệu của hàm `mov_update_dts_shift` ở ba bước: SRC-34 và PQVE, Qwen, bộ gộp LAVE.
- Chú thích màu ở trang 7 và 19 không còn nhắc tới $\delta$, vì slide phương thức đánh giá đã bỏ.
- Đợt sửa sau khi Gemini chấm: trang 8 (`10_rq2`) bỏ $\delta$; trang 11 (`13_y_tuong`) và trang 13 (`15_kien_truc`) bỏ chữ "arm", "meta-learner theo stacking"; trang 14 (`16_do_nhay`) ghi 3 độ nhạy bằng lời, công thức log-odds chuyển sang slide dự phòng N15 (`49_nen_log_odds`); trang 21 (`22_ket_luan`) ghi RQ1 bằng lời thay cho B2/B0.
- Đợt chốt script: "độ nhạy" ghi thành "độ nhạy với nhãn" ở trang 12, 13, 14, 19, trang 14 có thêm dòng giải thích và bỏ dòng "tính trên thang log-odds"; trang 15 (`17_luong`) ghi rõ đoán có/không có lỗ hổng, đổi "Qwen3-Coder" thành "Nhánh GRACE", bỏ dòng bỏ nhãn và $q_2$; trang 17 thêm B0 vào dòng kết luận; trang 19 (`20_dong_gop_khoi`) đổi "điểm và độ nhạy" thành "nhánh GRACE", bỏ màu xanh dương; trang 21 (`22_ket_luan`) viết lại RQ1–RQ4, RQ6 theo câu tổng kết; trang 22 (`23_han_che_huong`) viết lại theo đúng bốn hạn chế và hai hướng phát triển trong script.
- Bộ slide chính còn 23 trang (bản trước 28), gồm 18 slide nội dung và 5 trang mục lục. Bản trước nằm ở commit `a2a25f3`.
- Đợt sửa ngày 14/12 theo góp ý của thầy: trang 5 đổi tiêu đề thành "Đã có mã nguồn, vì sao vẫn cần tái lập GRACE?" và không còn nói GRACE chỉ đo F1; thêm trang 7 (`05_pham_vi_tai_lap`); trang 8 bỏ dòng F1, recall (tính ở ngưỡng khác với biểu đồ ngưỡng 0,5) và ghi rõ ba mức bằng chứng; thêm trang 13 (`13b_vi_du_gia_dinh`) và trang 17 (`16b_tuong_tac`); trang 16 (`16_do_nhay`) có công thức $q_1, q_2, q_3$ kèm số của hàm ví dụ; trang 21 tách lợi ích của cả LAVE với lợi ích riêng của tích tương tác; trang 23 (`22b_ket_luan_dong_gop`) thay bảng sáu câu hỏi. Chuyển sang `nen.tex`: `14_grace_vs_lave`, `22_ket_luan`; thêm `52c_kiem_tra_sau_nop` (PrimeVul, Gemma 4).

---

## Chuẩn bị hỏi đáp theo góp ý ngày 14/12

**14 lượt gọi LLM mỗi hàm có đáng không?** Đổi lại, trên Devign LAVE sửa đúng 308 ca PQVE sai nhưng làm sai thêm 234 ca, ròng 74 ca. Trên ReVeal sửa đúng 125 ca, làm sai thêm 41 ca, số cảnh báo giả giảm từ 201 xuống 108. Khóa luận chưa đo chi phí thời gian và tiền, nên em chưa kết luận về hiệu quả kinh tế. Hướng tiếp theo là bỏ bớt các cấu hình prompt ít hữu ích.

**Có cần đủ 149 biến không?** LAVE-47 (bỏ tích tương tác) đã có phần lớn lợi ích so với PQVE. Tích tương tác chỉ có bằng chứng ở AP trên ReVeal. Nếu chỉ ưu tiên MCC thì chưa đủ căn cứ để luôn chọn 149 biến thay cho 47 biến. 3 độ nhạy với nhãn thì có bằng chứng trên Devign: LAVE-47 hơn LAVE-44 cả AUROC, MCC và AP.

**65% hàm test Devign trùng commit với train thì sao?** Bộ phân loại trên mã hưởng lợi từ trùng commit, nên khoảng cách tuyệt đối với GRACE có thể bị phóng đại. LAVE và PQVE dùng cùng 34 đặc trưng mã nên phép so giữa hai mô hình công bằng hơn, nhưng em chưa so LAVE với PQVE riêng trên 955 hàm thuộc commit mới, nên chưa loại trừ được ảnh hưởng lên mức chênh.

**Tập test đã được xem khi phát triển?** Nhãn test không dùng để huấn luyện, chọn C hay chọn ngưỡng của bản cuối. Nhưng số liệu test của các thử nghiệm trước đã được xem, nên cấu hình cuối có thể gián tiếp thích nghi với test và kết quả có thể lạc quan.

**Kết quả mở rộng của Hiếu trên PrimeVul và Gemma 4?** Đó là bản 147 biến, 8 lượt gọi. Cả ba khoảng tin cậy của ΔMCC so với PQVE đều chứa 0, nên chưa xác nhận được mức tăng trong khóa luận. Vì cùng lúc đổi số lượt gọi, LLM và dữ liệu, em chưa quy được nguyên nhân cho riêng yếu tố nào. Slide dự phòng `52c_kiem_tra_sau_nop` trong `nen.pdf`. -->
