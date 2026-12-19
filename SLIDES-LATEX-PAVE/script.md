# Kịch bản trình bày Dự án khoa học (INT3131): PAVE (khoảng 13 phút)

Bộ slide chính [main.pdf](main.pdf) gồm `24` trang (`19` trang nội dung và `5` trang mục lục chuyển phần). Slide dự phòng cho hỏi đáp nằm trong [nen.pdf](nen.pdf) (`6` trang).

Các phần giống với bài báo cáo khóa luận tốt nghiệp (Trang 1, 3, 4, 5, 7, 8, 9) được chép lại từ kịch bản đã bảo vệ (`script_rut_gon.md` của KLTN), chỉ chỉnh câu chào/gọi tên học phần và ý thứ 3 của Trang 5 cho khớp với PAVE.

Tốc độ nói tham chiếu: khoảng `150` tiếng/phút (đo theo nhịp đọc thực tế của `script_rut_gon.md`). Các trang mục lục chuyển phần (Trang 2, 6, 12, 18, 21) chỉ chuyển slide, không nói.

| Phần | Slide | Nội dung | Số tiếng | Thời lượng (~150 tiếng/phút) |
| :--- | :--- | :--- | ---: | :--- |
| 1. Đặt vấn đề | 1–5 | Bài toán, GRACE, lý do tái lập và RQ | 650 | ~4 phút 20 giây |
| 2. Tái lập và chẩn đoán | 6–11 | Phạm vi, RQ1–RQ5, chiều nhãn và nhiễu cặp | 536 | ~3 phút 34 giây |
| 3. Phương pháp PAVE | 12–17 | Ý tưởng, kiến trúc, Demo-First, kho sạch, ví dụ thật | 347 | ~2 phút 19 giây |
| 4. Đánh giá | 18–20 | RQ6 trên tập test và trên hàm xa tập train | 196 | ~1 phút 18 giây |
| 5. Kết luận | 21–24 | Đóng góp, hạn chế, hướng phát triển, cảm ơn | 191 | ~1 phút 16 giây |
| **Tổng cộng** | **24** | **19 slide nội dung + 5 slide mục lục** | **1.920** | **~12 phút 48 giây** (cả chuyển slide ~13 phút 30 giây) |

---

## Phần 1: Đặt vấn đề (trang 1–5)

### Trang 1 -- Tiêu đề *(chép và chỉnh từ script KLTN)*

> Em kính chào các thầy cô.
> Em là Nguyễn Quang Dũng.
> Hôm nay em xin trình bày dự án khoa học của em, với chủ đề: Tái lập, chẩn đoán GRACE và dựng lại ví dụ minh họa từ bản vá đã kiểm chứng cho phát hiện lỗ hổng mã nguồn bằng mô hình ngôn ngữ lớn.

### Trang 2 -- Mục lục: Đặt vấn đề

*(Chuyển slide, không nói.)*

### Trang 3 -- Phát hiện lỗ hổng ở cấp hàm *(chép nguyên từ script KLTN)*

> Trong bối cảnh các hệ thống phần mềm ngày càng phát triển, các lỗ hổng bảo mật xuất hiện cũng nhiều hơn. Một bộ phận các lỗ hổng bảo mật nằm ngay trong mã nguồn từng hàm
> Vậy khi có bài toán đặt ra là: cho một hàm C/C++, phân loại hàm đó có lỗ hổng hay không, và có định lượng được xác suất hàm đó có lỗ hổng không.
>
> Hướng phổ biến hiện nay là học sâu, nhưng mắc hai điểm yếu:
> - tốn nhiều chi phí tài nguyên và thời gian huấn luyện,
> - và cần nhiều dữ liệu gán nhãn sạch.
>
> In-context Learning tránh được cả hai vì không cần huấn luyện, chỉ đưa ví dụ và dữ kiện vào prompt để LLM học trong ngữ cảnh.

### Trang 4 -- GRACE *(chép nguyên từ script KLTN)*

> GRACE là một trong những phương pháp nổi bật của hướng nghiên cứu này, khi đã được trích dẫn hơn 300 lần trong các bài báo khác nhau.
>
> Với mỗi hàm đích, GRACE tạo 2 luồng thông tin:
> - truy xuất từ tập train đã gán nhãn một ví dụ tương đồng, gồm mã nguồn và nhãn có hay không có lỗ hổng của ví dụ,
> - dựng đồ thị thuộc tính mã nguồn của hàm đích, gọi tắt là CPG, gồm danh sách nút và danh sách cạnh,
> ghép vào prompt rồi nhờ một mô hình LLM, ở đây là GPT-4 phân loại.
>
> Bài báo công bố F1 tốt hơn các phương pháp học sâu được dùng để đối chứng, và cả 2 luồng thông tin đều có đóng góp vào kết quả chung.

### Trang 5 -- Đã có mã nguồn, vì sao vẫn cần tái lập GRACE? *(chép điểm 1, 2 và phần xác suất/xếp hạng từ script KLTN; chỉnh điểm 3 cho PAVE)*

> Tuy tác giả đã công bố mã nguồn, nhưng em vẫn cần tái lập và chẩn đoán lại GRACE vì nghiên cứu còn để ngỏ ba điểm sau.
>
> **Thứ nhất**, GRACE chỉ được thử với GPT-4, một LLM đóng, nay đã ngừng cung cấp.
> Vì vậy, điều em đặt ra là liệu lợi thế của GRACE có tái lập được trên một môi trường thực nghiệm mới, với một LLM mã nguồn mở hay không.
>
> **Thứ hai**, bài báo chỉ cho thấy đóng góp của mỗi luồng thông tin vào kết quả của GRACE, chưa cho thấy thành phần nào của luồng gây tác động, chẳng hạn ví dụ tương đồng giúp LLM phân biệt tốt hơn, hay chỉ kéo dự đoán theo nhãn.
>
> **Thứ ba**, GRACE chỉ thử một cách đặt ví dụ vào prompt: ví dụ luôn ở cuối prompt, và không kiểm tra ví dụ có đúng không.
> Vì vậy, em đặt ra câu hỏi RQ6: dựng lại vị trí, chất lượng và điều kiện dùng ví dụ có giúp LLM phân biệt tốt hơn hay không. Đó là câu hỏi dẫn tới cải tiến của em.
>
> Ngoài ra, GRACE chưa định lượng được xác suất một hàm có lỗ hổng, vì chỉ lấy câu trả lời có hoặc không từ phản hồi của LLM, rồi tính các chỉ số như F1 trên các nhãn đó.
> Nhưng F1 cao chưa chắc là mô hình phân biệt tốt: trên test Devign, luôn đoán có lỗ hổng đã đạt F1 62,95%.
> Vì vậy, thay vì đọc nhãn, em lấy logit, tức điểm thô LLM tính cho các token trong bộ từ vựng trước khi phản hồi, rồi tính ra xác suất dự đoán, tức xác suất mô hình cho rằng hàm đích có lỗ hổng.
> Sắp các hàm theo xác suất này từ cao xuống thấp, ta được một bảng xếp hạng: mô hình càng tốt thì hàm có lỗ hổng càng nằm ở phía trên.

---

## Phần 2: Tái lập và chẩn đoán (trang 6–11)

### Trang 6 -- Mục lục: Tái lập và chẩn đoán

*(Chuyển slide, không nói.)*

### Trang 7 -- Phạm vi tái lập *(chép nguyên từ script KLTN)*

> Để trả lời các câu hỏi nghiên cứu ở trên, trước hết em tái lập GRACE trên nền tảng kết hợp mô tả trong bài báo gốc và mã nguồn các tác giả công bố.
>
> Từ đó, em chủ động thay đổi một số điểm:
> - thay GPT-4 bằng Qwen3-Coder,
> - chạy đánh giá: trên toàn bộ tập test,
> - dựa trên xác suất dự đoán từ logit thay vì đọc nhãn từ phản hồi,
> - bằng AUROC, AP đo khả năng xếp hạng và MCC đo khả năng phân loại, kèm khoảng tin cậy,
> - và thực hiện nhiều phép thử biến đổi hai luồng thông tin hơn, tổng cộng 15 cấu hình prompt chia làm 4 nhóm như bảng bên dưới.
>
> Mục đích của những thay đổi này là kiểm tra lợi thế của GRACE có tái lập được không, và mỗi luồng thông tin đóng góp gì vào kết quả.

### Trang 8 -- RQ1, 3: Lợi thế của đồ thị và ví dụ có tái lập được? *(chép nguyên từ script KLTN)*

> Với Câu hỏi nghiên cứu 1 và 3: lợi thế của đồ thị và ví dụ có tái lập được không.
> Kết quả thực nghiệm cho thấy thêm đồ thị hay ví dụ đều không làm AUROC, tức khả năng xếp hạng của mô hình, tăng đáng kể.
> Vậy câu trả lời là không: lợi thế mà bài báo công bố cho GRACE khi có đồ thị và ví dụ không được tái lập trong điều kiện thực nghiệm này.
>
> Ví dụ tương đồng chỉ khiến LLM đoán có lỗ hổng nhiều hơn hẳn, chứ không giúp xếp hạng tốt hơn.

### Trang 9 -- RQ2, 4: Ví dụ giúp phân biệt, hay kéo dự đoán theo nhãn? *(chép nguyên từ script KLTN)*

> Với RQ2 và 4, em hỏi ví dụ giúp LLM phân biệt tốt hơn, hay chỉ kéo dự đoán theo nhãn. Và như kết luận ở slide trước, ví dụ không giúp xếp hạng tốt hơn. Vậy phần mã hay phần nhãn của ví dụ làm LLM đổi dự đoán?
>
> Trong thử nghiệm giữ nguyên toàn bộ mã, chỉ đảo nhãn trong luồng ví dụ tương đồng, tức có lỗ hổng thành không có lỗ hổng và ngược lại, kết quả cho ra là 20,28% số hàm Devign và 10,69% số hàm ReVeal đổi dự đoán, trong khi gọi lại đúng prompt cũ thì không hàm nào đổi.
>
> Vậy câu trả lời là ví dụ chỉ kéo dự đoán theo nhãn: LLM phản ứng rất mạnh với nhãn của ví dụ, việc này hoàn toàn không phải là ngẫu nhiên.

### Trang 10 -- Nhãn của ví dụ kéo dự đoán theo chiều nào?

> Để xem nhãn kéo dự đoán theo chiều nào, trên tập validation Devign em tính độ lệch log-odds giữa nhóm ví dụ ghi có và không có lỗ hổng.
> Khi chỉ giữ dòng nhãn, độ lệch là dương 2,83, tức đi theo nhãn. Nhưng khi đặt cả mã ví dụ ở cuối prompt như GRACE, độ lệch đảo sang âm 2,02; bỏ CPG vẫn là âm 2,08. Vậy ví dụ đứng sát câu hỏi khiến LLM đọc ngược nhãn.

### Trang 11 -- RQ5: Vì sao cặp ví dụ đối lập chưa giúp?

> Với RQ5, cặp ví dụ đối lập dựng tự động ở cấu hình B3 cũng không giúp.
> Đọc lại từng cặp, chỉ 21 trên 91 cặp Devign và 106 trên 237 cặp ReVeal là bản vá an ninh thật. Còn lại là tái cấu trúc, đổi API, sửa lỗi chức năng hoặc hai hàm giống hệt nhau. Phần lớn ví dụ bị nhiễu.

---

## Phần 3: Phương pháp đề xuất PAVE (trang 12–17)

### Trang 12 -- Mục lục: Phương pháp đề xuất

*(Chuyển slide, không nói.)*

### Trang 13 -- Từ chẩn đoán đến ý tưởng PAVE

> Hai chẩn đoán cho thấy ví dụ chưa giúp vì đứng sát câu hỏi nên bị đọc ngược nhãn, và vì cặp lỗi--vá phần lớn bị nhiễu.
> Từ đó em đề xuất PAVE, ví dụ neo vào bản vá đã kiểm chứng, gồm ba ý: bố cục Demo-First bỏ CPG, kho cặp lỗi--vá sạch kèm bản vá, và cổng tương đồng chỉ dùng cặp khi đủ gần hàm đích. Không huấn luyện thêm, vẫn một lượt gọi LLM.

### Trang 14 -- Kiến trúc PAVE: tổng quan

> PAVE có hai phần. Phần làm một lần ở trên là làm sạch các cặp trong split train qua ba giai đoạn thành kho cặp sạch.
> Phần cho từng hàm đích: truy xuất cặp gần nhất rồi qua cổng tương đồng. Nếu cosine từ 0,25 trở lên thì cổng mở, dùng cặp sạch kèm bản vá; nếu không thì rơi về ví dụ thường của GRACE. Cả hai đều đặt theo Demo-First rồi đưa vào Qwen3-Coder.

### Trang 15 -- Demo-First: dời ví dụ lên trước hàm đích

> Đây là tác động của vị trí. Bên trái là GRACE: ví dụ đứng sát câu hỏi, độ lệch theo nhãn là âm 2,02.
> Bên phải là PAVE: bỏ đồ thị và đưa đúng ví dụ đó lên trước hàm đích. Độ lệch đổi sang dương 9,76, tức LLM chuyển hẳn từ ngược nhãn sang đi theo nhãn.

### Trang 16 -- Kho cặp lỗi--vá sạch: ba giai đoạn

> Vì LLM đi theo nhãn, ví dụ phải sạch. Kho cặp qua ba giai đoạn: luật cố định chống rò rỉ, đọc từng diff theo năm tiêu chí, rồi kiểm định đối kháng.
> ReVeal lọc từ 1.522 còn 781, 174, và chốt 162 cặp. Devign từ 7.280 còn 7.088, 361, và chốt 325 cặp; riêng giai đoạn hai trên Devign mới duyệt được 1.536 ứng viên.

### Trang 17 -- Luồng của một hàm đích qua PAVE

> Em minh họa bằng hàm có lỗ hổng `bitmap_free` trên tập test Devign.
> - GRACE truy xuất `rng_egd_free_request` nhãn không lỗi, đặt cuối prompt, cho 0,043, sai.
> - P0-df đặt ví dụ đó lên trước, mô hình đi theo nhãn không lỗi, cho gần 0, vẫn sai.
> - PAVE mở cổng vì `cqueue_free` có cosine 0,439, đưa bản vá an ninh tương tự vào, cho gần 1,000, đoán đúng.

---

## Phần 4: Đánh giá (trang 18–20)

### Trang 18 -- Mục lục: Đánh giá

*(Chuyển slide, không nói.)*

### Trang 19 -- RQ6: Dựng lại ngữ cảnh có giúp LLM phân biệt tốt hơn?

> Trên toàn bộ tập test, câu trả lời cho RQ6 là có.
> Riêng bố cục Demo-First (P0-df) đã vượt GRACE về AUROC trên cả hai bộ dữ liệu: tăng 0,0409 trên Devign và 0,0689 trên ReVeal, với khoảng tin cậy 95% đều nằm hoàn toàn trên 0.
> Khi thêm kho cặp sạch và cổng tương đồng thành PAVE đầy đủ, trên ReVeal mô hình tăng thêm 0,0260 AUROC so với P0-df (CI 95% nằm trên 0). Còn trên Devign, hiệu số là âm 0,0011, loại trừ mức tăng từ 0,02.

### Trang 20 -- RQ6: Lợi ích có giữ được trên hàm xa tập train?

> Vì mọi ví dụ đều lấy từ tập train, em kiểm tra tiếp trên các hàm xa tập train.
> Devign được chia ngẫu nhiên theo hàm nên nhiều hàm test trùng commit với train. Khi tách riêng 955 hàm thuộc commit chưa có ở train, cả P0-df lẫn PAVE đều kém hơn GRACE, lần lượt giảm 0,0769 và 0,0550 AUROC.
> ReVeal không có commit nên em lọc bỏ các hàm gần trùng với train. Trên 1.978 hàm còn lại, P0-df vẫn vượt GRACE 0,1372 và PAVE vượt 0,1231, nhưng PAVE không còn hơn P0-df. Vậy lợi ích trên hàm xa train chỉ giữ được trên ReVeal.

---

## Phần 5: Kết luận (trang 21–24)

### Trang 21 -- Mục lục: Kết luận

*(Chuyển slide, không nói.)*

### Trang 22 -- Đóng góp và kết luận

> Dự án có hai đóng góp chính.
> **Thứ nhất**, tái lập GRACE có đối chứng trên Qwen3-Coder: kết quả chưa được tái lập, và chỉ ra hai nguyên nhân là đọc ngược nhãn ở cuối prompt và cặp lỗi--vá tự động bị nhiễu.
> **Thứ hai**, PAVE: đặt ví dụ trước hàm đích, dùng kho cặp sạch và chỉ mở cổng khi đủ gần, không huấn luyện thêm. Demo-First vượt GRACE trên tập test và giữ được trên ReVeal.

### Trang 23 -- Hạn chế và hướng phát triển

> Dự án còn ba hạn chế:
> - Devign chia ngẫu nhiên theo hàm, trên commit mới PAVE kém hơn GRACE;
> - kho cặp sạch do trợ lý AI duyệt, Devign mới duyệt 1.536 / 7.088 ứng viên;
> - mới thử một LLM và hai bộ C/C++, chưa loại trừ việc LLM đã thấy dữ liệu test.
>
> Hướng tiếp theo là đánh giá trên dữ liệu chia theo commit như PrimeVul, mở rộng kho cặp có chuyên gia duyệt và khảo sát ngưỡng cổng.

### Trang 24 -- Cảm ơn *(chép và chỉnh từ script KLTN)*

> Phần trình bày của em đến đây là kết thúc.
> Em xin cảm ơn các thầy cô đã lắng nghe và kính mời các thầy cô đặt câu hỏi ạ.

---

## Slide dự phòng ([nen.pdf](nen.pdf))

1. **Trang 1 -- Kết quả trên split test:** Bảng AUROC, AP của B0, GRACE, P0-df, CB-df-gated (mở khi thầy cô hỏi con số gốc thay vì hiệu số).
2. **Trang 2 -- Nhóm cổng mở và nhóm fallback:** So sánh nhóm cổng mở ReVeal (`538` hàm, `56` dương, `+0,1313` AUROC) và Devign (`941` hàm, `466` dương, `-0,0009`).
3. **Trang 3 -- Biểu đồ AUROC trên hàm xa split train:** Biểu đồ cột so sánh toàn bộ test và tập con xa train của Devign/ReVeal.
4. **Trang 4 -- Dự phòng: hiệu số `ΔAUROC` đầy đủ trên split test:** Kèm chênh lệch `ΔF1 = -0,0364` trên Devign do ngưỡng khóa khác nhau (`0,04` so với `0,01`).
5. **Trang 5 -- Dự phòng: hàm xa split train, hiệu số `ΔAUROC`:** Ghi chú `598 / 1.777` hàm Devign có commit trong train nhận ví dụ P0-df cùng commit.
6. **Trang 6 -- Dự phòng: nguy cơ nhiễm bẩn dữ liệu:** So sánh lý do có nguy cơ và bằng chứng gián tiếp (B0 gần ngẫu nhiên, P0-df-flip vẫn đi theo nhãn sai).

---

## Câu hỏi dự phòng (Q&A)

1. **Vì sao trên Devign, P0-df và PAVE lại kém hơn GRACE ở nhóm 955 hàm commit mới?**
   Devign chia ngẫu nhiên theo hàm nên `598 / 1.777` hàm test có commit xuất hiện trong train lại nhận ví dụ P0-df cùng commit (mở `nen.pdf`, trang 5). Lợi thế toàn bộ split test Devign đến từ nhóm hàm có commit trùng với train; khi tách sang commit mới, Demo-First bám mạnh hơn vào ví dụ gần nhất vốn không còn cùng commit nên giảm AUROC xuống `0,4683` và `0,4903` so với `0,5453` của GRACE.

2. **Vì sao cặp sạch qua cổng giúp tăng thêm trên toàn bộ test ReVeal nhưng lại không hơn P0-df trên nhóm 1.978 hàm không gần trùng?**
   Trên toàn bộ test ReVeal, toàn bộ chênh lệch đến từ `538` hàm cổng mở (`56` hàm có lỗ hổng), tăng `+0,1313` AUROC với khoảng tin cậy rộng `[+0,0312; +0,2436]` (mở `nen.pdf`, trang 2). Trong đó `296` hàm gần trùng với train có CB-df-gated hơn P0-df `+0,0737`; khi loại nhóm gần trùng này ra, hiệu số `CB-df-gated - P0-df` giảm về `-0,0141` (loại trừ mức tăng từ `0,02`).

3. **Kho cặp sạch do trợ lý AI duyệt ở Giai đoạn 2 thì có đảm bảo tái lập không?**
   Mỗi phán quyết đã được lưu cố định trong kho mã nguồn, và Giai đoạn 1, kiểm tra tự động của Giai đoạn 3 trên Devign cùng Zero-Defect Gate đều là mã tất định. Ngoài ra, Phụ lục A của báo cáo đã viết bộ luật Python tất định thay cho hai bước thủ công để kiểm tra mức tái hiện và chạy lại không cần trợ lý (dù mức đồng thuận Giai đoạn 2 chỉ ở mức thấp đến trung bình).

4. **Làm sao biết Qwen3-Coder không nhớ sẵn nhãn của Devign/ReVeal?**
   Báo cáo thừa nhận chưa thể loại trừ hoàn toàn vì nhóm Qwen không công bố nguồn và thời điểm cắt dữ liệu tiền huấn luyện (mở `nen.pdf`, trang 6). Tuy nhiên có hai bằng chứng gián tiếp: prompt chỉ có mã nguồn (B0) chỉ đạt AUROC `0,5405` trên Devign và `0,5740` trên ReVeal (gần ngẫu nhiên), và trong bố cục Demo-First khi đảo nhãn ví dụ (`P0-df-flip`), mô hình vẫn đi theo nhãn sai được ghi trong prompt. Kiểm tra trực tiếp bằng Min-K% Prob và tập sau thời điểm phát hành là hướng phát triển.

5. **Phần tái lập GRACE có làm nhóm hay cá nhân?**
   Phần tái lập GRACE được thực hiện cùng sinh viên Nguyễn Hữu Hiếu (MSSV `23021549`) trên kho mã nguồn `GRACE-summary`, đã được ghi nhận rõ ở Chương 3 của báo cáo. Phần chẩn đoán sâu (đảo dấu nhãn, kiểm định kho cặp, thẻ quy tắc) và phương pháp PAVE là phần triển khai tiếp theo trong báo cáo này.
