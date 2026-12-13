# Kịch bản trình bày bảo vệ KLTN (Script) -- bản đánh dấu cho slide kiểu hội nghị

> **Cách đọc bản này.** Lời dẫn giữ nguyên từng chữ như `SLIDES-LATEX/script.md`. Mỗi mục có thêm một dòng *→ Slide N* cho biết đoạn đó ứng với trang nào của bộ slide kiểu hội nghị (`SLIDES-LATEX-CONF/main.pdf`, 20 trang). <span style="color:#d0342c">Chữ màu đỏ</span> là những ý đang nói mà slide tương ứng chưa thể hiện. Màu chỉ hiện khi xem bản xem trước Markdown (Ctrl+Shift+V trong VS Code).
>
> **Slide 2 (Tóm tắt nghiên cứu)** là trang mới, chưa có lời dẫn trong script.

Lời dẫn cho 29 trang chính, gồm năm trang mục lục đầu mỗi phần, thời lượng cho phép khoảng 12 phút. Lời dẫn khoảng 1.350 từ, ở tốc độ `130–150` từ/phút là 9–10 phút nói, phần còn lại dành cho chuyển trang và chỉ vào hình. `main.pdf` kết thúc ở trang Cảm ơn. Kiến thức nền, bảng bổ sung và nguồn trích dẫn nằm trong `nen.pdf`. Không đọc lại chữ trên màn hình: mở câu bằng thông điệp của trang, rồi dẫn mắt hội đồng vào hình hoặc bảng.

Bản kịch bản trước khi refactor được lưu ở thư mục sao lưu, có thể lấy lại các đoạn diễn giải dài để trả lời câu hỏi.

---
## Phần 1: Đặt vấn đề (trang 1–6, ~2 phút)

### Trang 1 -- Tiêu đề (~45 từ)

*→ Slide 1*

> "Em kính chào các thầy cô trong Hội đồng. Em là Nguyễn Quang Dũng. Hôm nay em xin trình bày khóa luận của em , với chủ đề: Nghiên cứu tái lập và đánh giá về phát hiện lỗ hổng mã nguồn bằng mô hình ngôn ngữ lớn"

### Trang 2 -- Mục lục: Phần 1 Đặt vấn đề (~25 từ)

*→ Không còn slide (bản hội nghị bỏ các trang mục lục)*

> <span style="color:#d0342c">"Bài trình bày gồm năm phần. Phần đầu tiên là đặt vấn đề: bài toán, bài báo GRACE và các câu hỏi nghiên cứu."</span>

### Trang 3 -- Phát hiện lỗ hổng ở cấp hàm (~70 từ)

*→ Slide 3 (nửa trên)*

> <span style="color:#d0342c">"Trong bối cảnh các hệ thống phần mềm ngày càng được mở rộng, đi kèm với đó là nguy cơ xuất hiện các lỗ hổng bảo mật trong mã nguồn</span>
> "Điều đó đưa em đến bài toán: cho mã nguồn một hàm C/C++, xác định hàm đó có lỗ hổng hay không. 
> Một hướng rất phổ biến hiện nay là học sâu thì lại vô cùng tốn kém về thời gian và tài nguyên, ví dụ như một giải pháp tên là <span style="color:#d0342c">IVDetect</span> mất gần mười ngày xử lý dữ liệu và huấn luyện <span style="color:#d0342c">trên Big-Vul; và giải pháp này cũng cần rất nhiều dữ liệu gán nhãn sạch.</span> 
> Giải pháp thứ hai là In-context Learning có thể tránh được cả hai điểm yếu: không cập nhật tham số nào, <span style="color:#d0342c">chỉ đưa ví dụ và dữ kiện vào prompt."</span>

### Trang 4 -- GRACE (~70 từ)

*→ Slide 3 (nửa dưới)*

> "Và GRACE là một trong những phương pháp tiêu biểu của hướng In-context Learning này. <span style="color:#d0342c">Tên đầy đủ bằng tiếng Anh là "Empowering LLM-based software vulnerability detection with graph structure and in-context learning". Nó đã được trích dẫn bởi hơn 300 bài báo khác nhau.</span> 
> Về mặt bản chất, GRACE là một phương pháp ứng dụng In-context Learning, với mỗi hàm đích cần dự đoán, nó truy xuất một ví dụ tương đồng kèm nhãn, dựng đồ thị thuộc tính mã nguồn, đưa prompt rồi nhờ GPT-4 phân loại. 
> Theo kết quả được các tác giả công bố, GRACE có kết quả F1 tốt hơn so với các phương pháp học sâu được so sánh trên ba bộ dữ liệu. <span style="color:#d0342c">Và việc bỏ đồ thị hay bỏ ví dụ đều làm F1 giảm đã chứng minh rằng cả 2 thông tin đều đóng góp vào kết quả của mô hình"</span>

### Trang 5 -- Những điều bài báo gốc còn bỏ ngỏ (~150 từ)

*→ Slide 4 (cột trái)*

> "Tuy vậy, bài báo gốc còn bỏ ngỏ năm điều. 
> Thứ nhất, GRACE được các tác giả xây dựng trên nền tảng với GPT-4, một mô hình đóng, và không còn được Open-AI hỗ trợ truy cập. <span style="color:#d0342c">Sự phụ thuộc vào nhà cung cấp của các mô hình ngôn ngữ đóng là một trong các lý do khiến em phải đặt câu hỏi là</span> liệu giải pháp GRACE này có thể mang lại hiệu quả như các tác giả đã trình bày trên nền tảng mô hình LLM mở không.
> <span style="color:#d0342c">Thứ hai, GRACE chỉ đọc nhãn rời được LLM trả về, nên lúc đánh giá, ta không thể biết LLM nghiêng về kết luận nào với xác suất bao nhiêu, cũng không thể thấy được LLM phản ứng thế nào khi prompt thay đổi.</span> 
> Thứ ba, bài báo chỉ đánh giá mô hình dựa trên điểm F1. Tuy nhiên, điểm F1 cao chưa chắc mô hình đã tốt, vì trên Devign một bộ luôn đoán có lỗ hổng đã đạt F1 62,95%. 
> Thứ tư, bài báo chưa tách được lợi ích của ví dụ tương đồng đến từ nhãn hay từ mã nguồn ví dụ. 
> Thứ năm, với đồ thị cấu trúc mã nguồn, bài báo chỉ kiểm tra lợi ích của đồ thị so với khi không có đồ thị, chứ chưa chưa phân tích được xem LLM thật sự khai thác cấu trúc của hàm, hay chỉ cần trong prompt có một khối đồ thị là kết quả đã khác."

### Trang 6 -- Sáu câu hỏi nghiên cứu (~75 từ)

*→ Slide 4 (cột phải)*

> "Để bắt đầu đi vào nghiên cứu phương pháp GRACE này, em đã đặt ra sáu câu hỏi nghiên cứu. 
> Với những vấn đề đối với phương pháp gốc, em đặt ra những câu hỏi, như: Lợi thế của GRACE có tái lập được trên một mô hình khác, đặc biệt là một LLM mã nguồn mở không, 
> Ví dụ tương đồng tác động đến kết quả dự đoán qua mã nguồn hay qua nhãn của nó, 
> LLM có dùng đến các thông tin trong đồ thị không, 
> thông tin bổ sung bởi GRACE có giúp mô hình phân biệt tốt hơn hay chỉ làm mô hình đoán có lỗ hổng nhiều hơn
> Ngoài ra, em còn một nhóm Nghiên cứu mở rộng gồm hai câu hỏi. Thứ nhất, <span style="color:#d0342c">nếu chỉ một ví dụ tương đồng có khả năng khiến mô hình bị ảnh hưởng bởi nhãn thô, thì</span> liệu một cặp ví dụ có nhãn đối lập có giúp LLM phân biệt tốt hơn không? Và thứ hai, mức thay đổi điểm khi các thông tin được đưa vào prompt thay đổi có chứa thông tin hữu ích giúp dự đoán lỗ hổng không?

---

## Phần 2: Tái lập và chẩn đoán GRACE (trang 7–14, ~3,5 phút)

### Trang 7 -- Mục lục: Phần 2 Tái lập và chẩn đoán (~25 từ)

*→ Không còn slide*

> <span style="color:#d0342c">"Bước thứ hai là tái lập và chẩn đoán GRACE trên môi trường thực nghiệm cá nhân"</span>

### Trang 8 -- Tái lập GRACE trên Qwen3-Coder (~65 từ)

*→ Slide 5*

> <span style="color:#d0342c">"Về cơ bản, toàn bộ các thành phần và luồng hoạt động của GRACE gốc đều được em tái lập đầy đủ theo một sự kết hợp giữa bài báo và mã nguồn được các tác giả công bố</span>
> Tuy vậy, để phù hợp với quy mô thực nghiệm và điều kiện thực tế, em đã có một số điều chỉnh nhỏ. Đầu tiên là về tập dữ liệu, <span style="color:#d0342c">do sự hạn chế về tài nguyên tính toán, nên</span> các thực nghiệm chỉ được thực hiện trên 2 bộ dữ liệu Devign và ReVeal, sau khi làm sạch split train.
> Về mô hình LLM, do GPT-4 đã bị ngừng cung cấp, em dùng Qwen3-Coder mã nguồn mở.
> Về phương pháp lấy phân loại của LLM, thay vì dùng nhãn thô trả về từ phản hồi của LLM, <span style="color:#d0342c">em hướng dẫn LLM chỉ trả về token 1 nếu dự đoán có lỗ hổng và 0 nếu ngược lại,</span> rồi đọc giá trị logit của 2 token từ mô hình, từ đó tính ra điểm dự đoán mà mô hình gắn cho hàm đích. Để ra được phân loại cuối cùng, em so với một ngưỡng cố định, nếu điểm phân loại vượt ngưỡng thì kết quả cuối cùng là có lỗ hổng, còn không thì ngược lại
> Và cuối cùng, nhằm kiểm chứng các câu hỏi nghiên cứu ở phía trên , em thử nghiệm GRACE với 15 cấu hình prompt, được chia thành 4 nhóm: B0 chỉ có mã, B1 thêm CPG, B2 thêm một ví dụ, tức GRACE đầy đủ, và B3 thay ví dụ bằng cặp đối lập."

### Trang 9 -- Đánh giá: đo gì và so sánh thế nào (~230 từ)

*→ Slide 6*

> Thay vì chỉ đánh giá phương pháp dựa trên câu hỏi: Mô hình phân loại đúng hay sai, em quan tâm thêm đến một câu hỏi khác: Nếu dùng điểm dự đoán của mô hình để xếp hạng các hàm đích có xác suất có lỗ hổng từ cao đến thấp, thì mô hình xếp hạng tốt đến đâu? <span style="color:#d0342c">Xác suất để mô hình xếp các hàm thực sự có lỗ hổng cao hơn các hàm thực sự không có lỗ hổng càng lớn, thì mô hình phân loại càng tốt.</span> 
> Vì 2 câu hỏi đó, các đánh giá của em dựa trên 3 cách tính điểm: AUROC và AP thể hiện khả năng xếp hạng của mô hình, và MCC thể hiện khả năng phân loại của mô hình
> Để so sánh hai cấu hình A và B, em không chỉ đặt hai con số trên toàn bộ tập test cạnh nhau, mà tính hiệu số giữa điểm của A và điểm của B trên cùng các hàm, rồi lấy mẫu lại có ghép cặp <span style="color:#d0342c">5.000 lần</span> để có khoảng tin cậy 95% cho hiệu số đó. Khoảng tin cậy cho biết hiệu số thật có thể nằm trong vùng nào, nên em đặt nó cạnh hai mốc. Mốc 0 trả lời câu hỏi A có khác B hay không. Mốc δ là mức chênh nhỏ nhất em coi là đáng kể, trả lời câu hỏi nếu A hơn thì có hơn đáng kể không.
> Từ hai mốc đó có thế chia ra được 4 cách kết luận. Nếu cả khoảng nằm trên 0 và trung bình đạt δ thì A có lợi ích. Nếu cả khoảng nằm dưới 0 thì A bất lợi. Nếu cận trên chưa tới δ nghĩa là dù A có hơn thì cũng không đáng kể, em gọi là loại trừ lợi ích. Còn nếu khoảng vừa chứa 0 vừa vươn tới δ thì chưa đủ bằng chứng để kết luận."

### Trang 10 -- RQ1, RQ3: đồ thị và ví dụ không làm xếp hạng tốt hơn (~85 từ)

*→ Slide 7*

> "Với phương thức đánh giá được trình bày ở trên đó, em trả lời câu hỏi đầu tiên: lợi thế của GRACE có tái lập được trên Qwen không. Câu trả lời là không. Bài báo thấy bỏ đồ thị hay bỏ ví dụ đều làm F1 giảm, nhưng trên bản tái lập, gần như mọi hiệu số AUROC đều rơi vào vùng loại trừ lợi ích hoặc chưa đủ bằng chứng kết luận lợi thế. Với đồ thị thuộc tính mã nguồn, điểm số khi tái lập cũng chưa cho thấy mô hình LLM mới khai thác được cấu trúc trong đồ thị. Và ngay cả GRACE đầy đủ cũng không xếp hạng tốt hơn prompt chỉ có mã nguồn hàm đích."

### Trang 11 -- RQ4: ví dụ chỉ dịch chuyển điểm (~130 từ)

*→ Slide 8*

> "Nếu xếp hạng không tốt hơn, vậy việc thêm ví dụ thực chất có ảnh hưởng thế nào đến dự đoán của mô hình? Đó là câu hỏi thứ tư.
> Trên bản tái lập, thêm ví dụ cũng làm F1 tăng, đúng như bài báo, trên Devign tăng tới 20 điểm. Nhưng AUROC gần như đứng yên, còn MCC không tăng: trên Devign MCC còn giảm, trên ReVeal chưa đủ bằng chứng.
> Lý do nằm ở recall: recall tăng từ khoảng 0,26 lên 0,63, tức mô hình đoán có lỗ hổng nhiều hơn hẳn, <span style="color:#d0342c">trong khi precision lại giảm.</span> Biểu đồ bên trái cho thấy cùng điều đó: tỷ lệ hàm bị đoán có lỗ hổng tăng gần 19 điểm phần trăm trên cả hai bộ.
> Vậy ví dụ chỉ đẩy điểm về phía có lỗ hổng. F1 tăng theo, nhưng mô hình không phân biệt hàm có lỗ hổng với hàm không có lỗ hổng tốt hơn."

### Trang 12 -- RQ2: LLM phản ứng mạnh với nhãn của ví dụ (~85 từ)

*→ Slide 9*

> "Vậy ví dụ tương đồng đang tác động đến khả năng phân loại của mô hình qua kênh nào, qua mã hay qua nhãn? Để tách hai kênh, em thực hiện thực nghiệm giữ nguyên mã nguồn hàm đích và mã nguồn của ví dụ trong prompt, chỉ đảo nhãn của ví dụ. Khoảng một phần năm số hàm Devign và một phần mười số hàm ReVeal đổi dự đoán, trong khi gọi lại đúng prompt cũ thì không hàm nào đổi. Điều đó cho thấy mô hình LLM trong thực nghiệm hiện tại đang phản ứng rất mạnh với nhãn. Còn mã nguồn của ví dụ thì không mang lại lợi ích. Nhãn mới là kênh tác động chính."

### Trang 13 -- RQ5: cặp ví dụ đối lập (~60 từ)

*→ Slide 10*

> "Từ phát hiện trên, em đã đặt ra một câu hỏi, <span style="color:#d0342c">nếu nhãn của ví dụ có khả năng làm mô hình thiên lệch, thì</span> nếu đưa 2 ví dụ đối lập có khắc phục không? Câu trả lời cũng là không. Trên Devign, cặp đối lập loại trừ lợi ích về AUROC và còn làm MCC giảm, trên ReVeal thì chưa đủ bằng chứng."

### Trang 14 -- Bộ phân loại trên mã phụ thuộc trùng lặp commit (~150 từ)

*→ Slide 11*

> "Những kết quả vừa rồi đã cho thấy rằng, trên môi trường thực nghiệm hiện tại, không thành phần nào của GRACE giúp LLM xếp hạng tốt hơn, và AUROC của GRACE trên Devign chỉ khoảng 0,53, sát mức đoán ngẫu nhiên. Vậy thay vì phải tốn tài nguyên cho LLM, liệu một bộ phân loại đơn giản hơn có thể đạt được kết quả như GRACE không?
> GRACE vốn đã tính vector CodeT5 cho mọi hàm trong split train, nhưng chỉ dùng để tìm một ví dụ. Vì vậy em thử dùng chính các vector đó cùng toàn bộ nhãn của split train để huấn luyện nên một hồi quy logistic đơn giản, gọi là SUP-LR. Kết quả của phương pháp này đang có kết quả tốt hơn mọi cấu hình prompt được tái lập <span style="color:#d0342c">trên cả 2 bộ dữ liệu.</span>
> Đến đây, chúng ta có thể đặt ra câu hỏi rằng, tại sao lại phải dùng đến LLM, trong khi một bộ phân loại đơn giản lại có kết quả tốt hơn. Câu trả lời là không thể thay thế LLM bằng bộ phân loại này được, vì trên tập dữ liệu Devign, các mã nguồn được thu thập theo từng commit <span style="color:#d0342c">của hai dự án FFmpeg và QEMU</span>, các mã nguồn có cùng commit thì được gắn chung nhãn, và trên cả 3 split, đều có những commit mà mã nguồn của nó xuất hiện. Khi các mã nguồn được thu thập chung theo commit, các mã nguồn có ngữ nghĩa tương đồng nhau, <span style="color:#d0342c">và mô hình SUP_LR có thể học được sự tương đồng này</span>
> Điều đó được minh chứng qua việc: khi tách theo commit, phần lớn lợi thế đến từ khoảng 65% hàm test Devign thuộc commit đã có trong train. Trên các commit mới, khoảng cách với GRACE không còn đủ bằng chứng, còn GRACE thì không bị giảm. Tức là đặc trưng mã mạnh nhưng phụ thuộc vào dữ liệu train, còn LLM thì không. <span style="color:#d0342c">Hai phương pháp này có thể bù trừ cho nhau"</span>

---

## Phần 3: Phương pháp đề xuất LAVE (trang 15–20, ~3 phút)

### Trang 15 -- Mục lục: Phần 3 Phương pháp đề xuất (~20 từ)

*→ Không còn slide*

> <span style="color:#d0342c">"Từ những quan sát như trên, em xin được đề xuất phương pháp LAVE."</span>

### Trang 16 -- Từ chẩn đoán đến ý tưởng LAVE (~85 từ)

*→ Không còn slide riêng (bản hội nghị bỏ trang này, ý chính chỉ còn ở Slide 2 Tóm tắt nghiên cứu và câu RQ6 ở Slide 4)*

> <span style="color:#d0342c">Ý tưởng để em đưa ra giải pháp này xuất phát từ câu hỏi: nếu đồ thị và ví dụ chỉ làm thay đổi điểm dự đoán chứ không giúp mô hình phân biệt tốt hơn, dự đoán của mô hình chịu tác động mạnh và tất định bởi nhãn của ví dụ, thì liệu những mức thay đổi điểm dự đoán đó có ẩn chứa thông tin giúp dự đoán hàm có lỗ hổng hay không?</span>
> <span style="color:#d0342c">Điều đó gợi ý rằng thay vì dùng LLM như một bộ phân loại, ta có thể dùng nó như một thiết bị đo: xem điểm thay đổi thế nào khi prompt thay đổi có kiểm soát, rồi kết hợp với các đặc trưng mã. Đó chính là nền tảng của LAVE.</span>
> <span style="color:#d0342c">LAVE là một mô hình theo phương pháp stacking, với thành phần chính là một meta-learner hồi quy logistic, nhận đầu ra của các mô hình thuộc hai nhóm bên dưới, là các bộ phân loại trên đặc trưng mã nguồn và các lượt gọi LLM với những cấu hình prompt khác nhau, kết hợp chúng thành xác suất hàm có lỗ hổng.</span>

### Trang 17 -- Khác biệt của LAVE so với GRACE (~110 từ)

*→ Slide 12*

> "LAVE khác biệt với GRACE ở cách dùng LLM. GRACE đưa hàm qua một prompt duy nhất và lấy nhãn dự đoán. LAVE đưa cùng một hàm qua bốn nhóm prompt, <span style="color:#d0342c">đúng là các cấu hình em đã dùng khi chẩn đoán:</span> chỉ có mã hàm đích, thêm đồ thị, thêm ví dụ với nhãn thật, đảo nhãn, bỏ nhãn hay ví dụ ngẫu nhiên, và cặp ví dụ đối lập. Từ đó LAVE lấy được mười điểm liên tục thay cho một nhãn rời. Riêng hai cặp chỉ khác nhau ở nhãn của ví dụ, là đảo nhãn và bỏ nhãn, cho thêm ba độ nhạy, tức mức điểm thay đổi khi nhãn thay đổi. Cuối cùng, hồi quy logistic học cách kết hợp các tín hiệu này với đặc trưng mã."

### Trang 18 -- Kiến trúc LAVE (~120 từ)

*→ Slide 13*

> "Cụ thể, mỗi hàm đi qua hai nhánh. Nhánh mã nguồn tạo 34 đặc trưng nền, gọi là SRC-34, gồm bốn phần. 
 > Thứ nhất là 26 chỉ số tĩnh đếm trực tiếp trên mã, như kích thước hàm, số câu lệnh rẽ nhánh hay số thao tác con trỏ. 
 > Thứ hai là 6 điểm phân loại, gồm năm bộ phân loại học trên split train, ba bộ đọc vector CodeT5, một bộ đọc TF-IDF và một bộ đọc 26 chỉ số tĩnh, cùng một cổng gộp điểm của chúng. 
 > Hai phần còn lại là độ chắc chắn của cổng gộp và độ bất đồng giữa các bộ phân loại. <span style="color:#d0342c">Mục đích em đưa độ chắc chắn và độ bất đồng vào mô hình LAVE là để báo cho LAVE biết khi nào các bộ phân loại trên mã không chắc chắn hoặc không thống nhất với nhau, vì đó chính là những hàm mà tín hiệu từ LLM có thể giúp ích nhiều nhất.</span>

> Nhánh GRACE gọi mô hình LLM nhiều lượt, mỗi lượt với mỗi cấu hình prompt khác nhau. Sau đó kết quả từ những lượt gọi trên được đưa thành 10 điểm dự đoán và 3 thông số thể hiện độ nhạy của LLM với nhãn của ví dụ tương đồng. 
> Sau khi đã có đầu vào từ 2 nhánh trên, em tính thêm 102 tích tương tác giữa 3 độ nhạy và 34 đặc trưng mã nguồn, tổng cộng 149 biến đi vào một hồi quy logistic. 
> Nếu chỉ giữ nhánh mã nguồn, ta có mô hình đối chứng PQVE, và đây là mốc so sánh chính ở phần sau."

### Trang 19 -- Nhánh GRACE và tích tương tác (~110 từ)

*→ Slide 14*

> "Nhánh GRACE cho hai loại tín hiệu. Loại thứ nhất là 10 điểm dự đoán của Qwen theo bốn nhóm prompt: một điểm khi chỉ có mã, ba điểm từ nhóm đồ thị, năm điểm từ nhóm ví dụ và một điểm từ cặp đối lập. <span style="color:#d0342c">Hai điểm trung bình theo ba seed cần ba lượt mỗi điểm, nên tổng cộng là 14 lượt gọi.</span>
> Loại thứ hai là 3 độ nhạy, tính trên thang log-odds: điểm của GRACE đầy đủ, mức thay đổi khi đảo nhãn và mức thay đổi khi bỏ nhãn. <span style="color:#d0342c">Việc đưa độ nhạy vào như biến riêng theo em là có ích, dù đã có đầu vào là các điểm dự đoán của mô hình trên các cấu hình prompt khác nhau, vì hồi quy logistic chỉ cộng các điểm theo trọng số nên không tự tạo ra được hiệu, do đó không thể học được độ nhạy. Lý do là độ nhạy là hiệu giữa hai điểm trên thang log-odds, mà phép đổi từ xác suất sang log-odds là phi tuyến. Chẳng hạn, hai điểm 0,016 và 0,001 gần như bằng nhau trên thang xác suất, nhưng trên thang log-odds chúng cách nhau khoảng 2,8.</span>
> Cuối cùng, 102 tích tương tác nhân từng độ nhạy với từng đặc trưng mã. <span style="color:#d0342c">Trong hồi quy logistic, mỗi biến tác động lên kết quả theo một mức cố định. Thêm tích của hai biến là cách thường dùng để tác động của một biến thay đổi theo giá trị của biến kia, mà vẫn giữ mô hình tuyến tính và dễ diễn giải.</span> Ở đây, nhờ các tích này, cùng một mức thay đổi điểm được đọc khác nhau tùy đặc trưng mã của từng hàm.
> Toàn bộ mô hình được học trên validation, khóa lại, rồi mới chấm test đúng một lần."

### Trang 20 -- Một hàm cụ thể (~110 từ)

*→ Slide 15*

> "Để thấy LAVE hoạt động thế nào, em đưa một hàm có lỗ hổng trong test Devign đi theo luồng trên biểu đồ.
> Đầu tiên, bước tiền xử lý trích xuất CodeT5, TF-IDF, CPG và ví dụ một lần, dùng chung cho mọi bước sau. 
> Nhánh SRC-34 tính 34 đặc trưng nền. Với hàm này, cổng gộp cho 0,453, rất gần 0,5, tức các bộ phân loại trên đặc trưng mã chưa chắc chắn. PQVE, chỉ dùng nhánh này, cho 0,437, thấp hơn ngưỡng 0,46 nên đoán sai.
> Tiếp theo là vòng lặp 14 lượt gọi Qwen. Với prompt GRACE đầy đủ, điểm chỉ là 0,0156, <span style="color:#d0342c">nên GRACE bỏ sót hàm này.</span> Nhưng khi chỉ đảo nhãn của ví dụ, điểm nhảy lên 0,9992, nên độ nhạy khi đảo nhãn rất lớn, khoảng âm 11.
> Cuối cùng, bộ gộp LAVE nhận 47 biến, tạo thêm 102 tích, cho xác suất 0,632, cao hơn ngưỡng 0,42, nên dự đoán đúng."

---

## Phần 4: Đánh giá (trang 21–25, ~2 phút)

### Trang 21 -- Mục lục: Phần 4 Đánh giá (~20 từ)

*→ Không còn slide*

> <span style="color:#d0342c">"Một hàm thì chưa đủ để kết luận, vì vậy phần thứ tư sẽ giúp em đánh giá được phương pháp LAVE trên toàn bộ tập test."</span>

### Trang 22 -- Kết quả chính trên split test (~25 từ)

*→ Slide 16 (bảng chính)*

> "Trên tập test, so với GRACE, SUP-LR và PQVE, LAVE cao nhất ở cả ba chỉ số, trên cả 2 bộ dữ liệu Devign và ReVeal."

### Trang 23 -- Đóng góp của nhánh LLM: LAVE so với PQVE (~75 từ)

*→ Slide 16 (dòng LAVE − PQVE và dải kết luận)*

> "Ở những bước trước em đã trình bày về PQVE, đây là một mô hình tương tự LAVE, nhưng chỉ nhận đầu vào là những đặc trưng mã nguồn. 
> Kết quả đối chứng cho thấy điểm số của LAVE đang vượt trội so với PQVE, minh chứng ở việc các phép so sánh hiệu số đều cho kết luận có lợi cho LAVE. Điều đó đã chứng minh được rằng phần tín hiệu thêm từ LLM thật sự có ích cho việc phân loại các hàm có lỗ hổng."

### Trang 24 -- Đóng góp của các khối đầu vào (~80 từ)

*→ Slide 17 (nửa trên của bảng)*

> "Để biết mỗi khối đầu vào đóng góp bao nhiêu vào kết quả chung của phương pháp, em dựng thêm mô hình trung gian LAVE-47, tức LAVE bỏ 102 tích tương tác. Ba mô hình PQVE, LAVE-47 và LAVE tạo thành một chuỗi, mỗi bước chỉ thêm đúng một khối.
> Trên Devign, chỉ cần thêm điểm và độ nhạy từ LLM là mô hình đã tốt hơn rõ, còn thêm tích tương tác gần như không thêm gì. Trên ReVeal thì ngược lại, tách riêng từng khối thì chưa khối nào đủ bằng chứng, nhưng gộp cả hai thì LAVE tốt hơn PQVE rõ rệt.
> Như vậy, trên Devign, mức cải thiện của LAVE chủ yếu đến từ điểm và độ nhạy của LLM, còn trên ReVeal, hai khối cùng đóng góp và không tách rời được."

> *Nếu Hội đồng hỏi LAVE sửa được gì ở mức từng hàm: mở `nen.pdf`, trang "LAVE sửa được gì so với PQVE".*

### Trang 25 -- Đóng góp của từng tín hiệu từ LLM (~75 từ)

*→ Slide 17 (nửa dưới của bảng)*

> "Đi sâu hơn vào nhánh LLM, em lần lượt bỏ từng tín hiệu khỏi LAVE rồi huấn luyện lại. 
> Hai tín hiệu đóng góp đáng kể là phản ứng khi đảo nhãn và CPG trong prompt GRACE, nhưng chỉ trên ReVeal. Bỏ một trong hai, LAVE phân loại kém đi rõ rệt, còn khả năng xếp hạng chỉ giảm nhẹ. Phản ứng khi bỏ nhãn và ví dụ ngẫu nhiên thì gần như không đóng góp, cả về phân loại lẫn xếp hạng. Trên Devign, bỏ riêng từng tín hiệu đều không làm LAVE giảm đáng kể.
> <span style="color:#d0342c">Điều này khớp với RQ2: chính nhãn của ví dụ, thứ làm GRACE dao động, lại là nguồn tín hiệu có ích nhất khi được đo đúng cách."</span>

---

## Phần 5: Kết luận (trang 26–29, ~1,5 phút)

### Trang 26 -- Mục lục: Phần 5 Kết luận (~10 từ)

*→ Không còn slide*

<!-- > "Cuối cùng là phần kết luận." -->
> <span style="color:#d0342c">Và cuối cùng, em xin phép được tổng kết lại những ý chính được em rút ra trong toàn bộ quá trình nghiên cứu</span>

### Trang 27 -- Trả lời sáu câu hỏi (~80 từ)

*→ Slide 18*

<!-- > "Tóm lại, trên bản tái lập, đồ thị và ví dụ không giúp Qwen xếp hạng tốt hơn. Ví dụ chỉ dịch chuyển điểm và tác động qua nhãn, cặp đối lập cũng không giúp. Câu thứ sáu thì trả lời là có: mức thay đổi điểm khi đổi prompt là tín hiệu có ích, LAVE vượt PQVE ở AUROC và MCC trên cả hai bộ. Khóa luận có hai đóng góp: bản tái lập có đối chứng của GRACE và phương pháp LAVE." -->
> Xét trên môi trường thực nghiệm hiện tại, em nhận thấy rằng lợi ích từ các thành phần như ví dụ tương đồng và Đồ thị thuộc tính mã nguồn đến kết quả chung của GRACE đang chưa được tái lập, khi mà ví dụ tương đồng chỉ dịch chuyển điểm dự đoán chứ không giúp mô hình phân biệt tốt hơn, tác động của ví dụ đến từ nhãn chứ không đến từ mã nguồn của ví dụ, còn đồ thị thuộc tính mã nguồn chưa được LLM tận dụng để xếp hạng tốt hơn. Ngay cả cải tiến đưa cặp ví dụ đối lập cũng không thể nâng khả năng xếp hạng của phương pháp.
> Tuy vậy, từ phát hiện rằng mức thay đổi điểm dự đoán khi prompt thay đổi có chứa thông tin giúp phân loại, em đã đưa ra được cải tiến LAVE. <span style="color:#d0342c">LAVE dùng cả điểm dự đoán lẫn mức thay đổi điểm giữa các cấu hình prompt, kết hợp với đặc trưng mã nguồn.</span> Kết quả là LAVE tốt hơn PQVE, mô hình chỉ dùng đặc trưng mã nguồn, cả về AUROC lẫn MCC trên cả hai bộ dữ liệu, <span style="color:#d0342c">và phản ứng của LLM khi đảo nhãn là tín hiệu đóng góp rõ nhất, nhất là trên ReVeal.</span>

### Trang 28 -- Hạn chế và hướng phát triển (~150 từ)

*→ Slide 19*

> "Tuy vậy, nghiên cứu của em vẫn còn những hạn chế phải thừa nhận.
> Về những hạn chế của việc tái lập và thực nghiệm. Split test đã được xem trong giai đoạn thăm dò. Với bộ dữ liệu Devign, 65% hàm test thuộc commit đã có trong train, <span style="color:#d0342c">và điều đó ảnh hưởng lớn đến kết quả của các bộ phân loại trên đặc trưng mã, nên khoảng cách giữa LAVE, PQVE với GRACE trên Devign có thể lớn hơn so với khi gặp mã từ commit mới.</span> Và hạn chế thứ ba là việc điều kiện thực nghiệm tương đối hẹp, khi mới thực nghiệm được trên một LLM và trên hai bộ dữ liệu C/C++. 
    > Vì vậy, những kết luận em đưa ra chỉ đúng trong điều kiện thực nghiệm này. 
    > Để khắc phục, em sẽ chạy lại LAVE đã khóa trên một bộ dữ liệu khác PrimeVul, lặp lại với một mô hình LLM và ngôn ngữ lập trình khác để có thể mở rộng được phạm vi kết luận
> Ngoài ra, trong phương pháp đề xuất của em vẫn còn một số hạn chế. 
    > Thứ nhất là việc tiêu tốn nhiều tài nguyên LLM cho mỗi hàm 
    > các đặc trưng mã nguồn phụ thuộc split train
> Để có thể khắc phục được những hạn chế trên, em cần phải 
    > giảm số lượt gọi LLM, bằng cách lược bỏ những cấu hình prompt gần như không đóng góp, <span style="color:#d0342c">như cấu hình ví dụ không kèm nhãn và cấu hình ví dụ ngẫu nhiên,</span> và chỉ gọi LLM khi bộ phân loại trên mã chưa chắc chắn, 
    > kiểm chứng trên dữ liệu chia theo commit

### Trang 29 -- Cảm ơn (~20 từ)

*→ Slide 20*

> "Phần trình bày của em đến đây là kết thúc. Em xin cảm ơn Hội đồng đã lắng nghe và kính mời Hội đồng đặt câu hỏi."

> *Khi Hội đồng hỏi, mở `nen.pdf`: trang 1 là mục lục bấm được, trang 2–21 là Kiến thức nền N0–N17, trang 22–30 là bảng bổ sung (đối sánh nghiên cứu liên quan, ma trận nhầm lẫn, bài báo và bản tái lập, làm sạch split train, pool B3, RQ1 đầy đủ kèm CI, RQ2 tách mã và nhãn, chi phí và độ tin cậy, LAVE sửa được gì so với PQVE), trang 31–32 là nguồn trích dẫn.*
