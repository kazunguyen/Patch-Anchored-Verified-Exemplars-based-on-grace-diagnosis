# Đề xuất cắt script rút gọn (chưa áp dụng)

Mỗi trang ghi bản đề xuất thay cho lời nói hiện tại. Trang không có trong file này thì giữ nguyên.

## Trang 5

> Tuy vậy, bài báo gốc vẫn còn ba điểm chưa rõ.
>
> **Thứ nhất**, GRACE chỉ được thử với GPT-4, một LLM đóng, nay đã ngừng cung cấp.
> Do đó, em cần kiểm tra GRACE có tái lập được trên một LLM mã nguồn mở hay không.
>
> **Thứ hai**, bài báo chỉ bật hoặc tắt cả một thành phần, nên chưa rõ đồ thị và ví dụ tác động qua đâu.
>
> **Thứ ba**, GRACE chỉ lấy câu trả lời có hoặc không, rồi tính F1.
> Nhưng F1 cao chưa chắc là mô hình phân biệt tốt: trên test Devign, luôn đoán có lỗ hổng đã đạt F1 62,95%.
> Thực ra, trước khi trả lời, LLM tính cho token "1", tức có lỗ hổng, và token "0", tức không, mỗi token một điểm thô gọi là logit.
> So hai logit này, em có điểm dự đoán, tức xác suất hàm đích có lỗ hổng.
>
> Và khi prompt thay đổi, điểm này thay đổi bao nhiêu, có giúp dự đoán lỗ hổng không? Đó là câu hỏi dẫn tới cải tiến của em.

## Trang 7

> Em tái lập GRACE trên Devign và ReVeal theo đúng bài báo và mã nguồn của tác giả, chỉ khác hai điểm:
> - thứ nhất, thay GPT-4 bằng Qwen3-Coder mã nguồn mở,
> - thứ hai, đọc logit để có điểm dự đoán liên tục, thay vì đọc nhãn từ phản hồi.
>
> Kết quả là thêm đồ thị hay ví dụ đều không làm AUROC, tức khả năng xếp hạng, tăng lên.
>
> F1 vẫn tăng như bài báo, nhưng chỉ vì mô hình đoán có lỗ hổng nhiều hơn: recall, tức tỷ lệ bắt được hàm có lỗ hổng, tăng từ 0,26 lên 0,63.

## Trang 8

> Nếu xét riêng với luồng thông tin từ ví dụ minh họa, thành phần nào trong luồng này đang ảnh hưởng đến kết quả của LLM?
> Một ví dụ gồm hai phần: mã của ví dụ và nhãn của nó.
>
> Em giữ nguyên toàn bộ mã, chỉ đảo nhãn của ví dụ: 20,28% số hàm Devign và 10,69% số hàm ReVeal đổi dự đoán, trong khi gọi lại đúng prompt cũ thì không hàm nào đổi.
>
> Vậy LLM phản ứng rất mạnh với nhãn của ví dụ, và đây là phát hiện rất quan trọng.

## Trang 12

> LAVE khác GRACE ở cách dùng LLM.
> - GRACE đưa hàm qua một prompt duy nhất và lấy một nhãn có hoặc không.
> - LAVE đưa cùng hàm đó qua nhiều phiên bản prompt, và lấy điểm dự đoán liên tục từ mỗi phiên bản.
>
> So các điểm này với nhau, LAVE biết được LLM phản ứng thế nào khi nhãn của ví dụ thay đổi.
>
> Cuối cùng, LAVE đưa các tín hiệu này cùng đặc trưng mã nguồn vào một hồi quy logistic để phân loại.

## Trang 13

> Cụ thể, mỗi hàm đích đi qua hai nhánh song song.
>
> Nhánh thứ nhất là nhánh mã nguồn, chỉ đọc mã, không gọi LLM, và tạo ra 34 đặc trưng gọi là SRC-34, gồm:
> - 26 chỉ số tĩnh đếm trên mã, như kích thước hàm hay số thao tác con trỏ,
> - 6 điểm dự đoán từ các bộ phân loại đơn giản trên mã,
> - và 2 số đo độ chắc chắn và độ bất đồng, cho biết các bộ phân loại đó đáng tin đến đâu trên hàm này.
>
> Nếu chỉ dùng riêng nhánh này để phân loại, ta có mô hình đối chứng PQVE.
>
> Nhánh thứ hai là nhánh GRACE: gọi LLM 14 lượt trên các phiên bản prompt, cho ra 10 điểm dự đoán và 3 độ nhạy với nhãn.
>
> Cộng thêm 102 tích tương tác mà em sẽ nói ở trang sau, LAVE có 149 đầu vào, chuẩn hóa về cùng một thang đo, rồi tính ra điểm dự đoán và so với ngưỡng để phân loại.

## Trang 14

> Các biến của nhánh GRACE chia thành hai loại.
>
> Loại thứ nhất là 10 điểm dự đoán, mỗi điểm ứng với một phiên bản prompt.
>
> Loại thứ hai là 3 độ nhạy với nhãn, tức là mức thay đổi của điểm dự đoán khi nhãn của ví dụ bị cố ý thay đổi: lấy điểm khi giữ nhãn thật làm gốc, rồi đo mức thay đổi khi đảo nhãn và khi bỏ nhãn.
> Em đo riêng các độ nhạy này vì ở phần chẩn đoán, chính nhãn là thứ làm điểm dự đoán của LLM thay đổi mạnh nhất.
>
> Sau đó, em lấy 3 độ nhạy với nhãn nhân với 34 đặc trưng mã nguồn, được 102 tích tương tác.
> Các tích này giúp LAVE học được tương tác giữa độ nhạy với nhãn và đặc trưng mã nguồn, tức là phản ứng của LLM ảnh hưởng đến dự đoán lỗ hổng mạnh hay yếu sẽ tùy vào đặc trưng mã của từng hàm.

## Trang 15

> Để thấy luồng này chạy thế nào, em lấy ví dụ hàm `mov_update_dts_shift`, một hàm có lỗ hổng trong test Devign:
> - Ở nhánh mã nguồn, bộ phân loại đơn giản tốt nhất chỉ cho 0,453, rất gần 0,5, tức còn phân vân. PQVE cho 0,437, dưới ngưỡng 0,46, nên đoán hàm không có lỗ hổng, tức là đoán sai.
> - Ở nhánh GRACE, với cấu hình prompt gốc giữ nhãn thật của ví dụ, Qwen cho điểm 0,016. Nhưng khi đảo nhãn ví dụ, điểm vọt lên 0,999.
> - LAVE đọc được phản ứng mạnh này, cho xác suất 0,632, trên ngưỡng 0,42, nên đoán hàm có lỗ hổng, tức là đoán đúng.

## Trang 17

> Tiếp đến với phần đánh giá cải tiến, em so LAVE với 4 mô hình đối chứng: B0 chỉ có mã hàm đích, GRACE, SUP-LR và PQVE, trên tập test của Devign và ReVeal.
> AUROC và AP đo khả năng xếp hạng, còn MCC đo khả năng phân loại.
>
> Kết quả là LAVE cao nhất ở cả ba chỉ số, trên cả hai bộ dữ liệu.

## Trang 18

> Để thấy được đóng góp của các tín hiệu từ LLM vào kết quả chung của LAVE, em so sánh hiệu số giữa LAVE và PQVE, kèm khoảng tin cậy 95%.
>
> LAVE tốt hơn PQVE ở cả ba chỉ số, trên cả hai bộ dữ liệu, và hầu hết các khoảng tin cậy đều nằm hẳn trên 0.
>
> Vậy tín hiệu từ LLM thật sự giúp LAVE phân loại tốt hơn.

## Trang 19

> Để thấy đóng góp của nhánh GRACE và của tích tương tác, em so sánh ba mô hình, mỗi mô hình thêm đúng một khối: PQVE chỉ có nhánh mã nguồn, LAVE-47 thêm nhánh GRACE, và LAVE thêm 102 tích tương tác.
>
> Nhánh GRACE thể hiện khá rõ đóng góp của mình: khi thêm vào PQVE, cả ba chỉ số đều tăng trên cả hai bộ dữ liệu.
> Tích tương tác đóng góp không rõ bằng, nhưng vẫn tăng thêm hầu hết các chỉ số, rõ nhất là AP trên ReVeal.
>
> Vì vậy, cả hai nhánh và tích tương tác đều đóng góp vào kết quả chung, và em giữ bản đầy đủ 149 biến.

## Trang 21

> Cuối cùng, nhìn lại sáu câu hỏi: với GRACE trong điều kiện thực nghiệm hiện tại, đồ thị và ví dụ không giúp xếp hạng tốt hơn; ví dụ chỉ tác động qua nhãn, làm điểm dự đoán dịch chuyển. Nhưng chính sự dịch chuyển đó chứa thông tin giúp phân loại tốt hơn.
>
> Tóm lại, khóa luận của em có hai đóng góp.
>
> **Thứ nhất**, bản tái lập có đối chứng của GRACE trên một môi trường thực nghiệm mới, với một LLM mã nguồn mở.
>
> **Thứ hai**, từ chính sự dịch chuyển điểm đó, em đề xuất phương pháp LAVE dựa trên nền tảng GRACE.

## Trang 22 (slide cũng phải gộp hạn chế thứ nhất và thứ tư)

> Tuy vậy, nghiên cứu của em còn những hạn chế sau:
> - bộ test đã được xem khi thử nhiều hướng khác nhau, và 65% hàm test Devign trùng commit với tập train, nên khó đánh giá hiệu quả thực tế của các bộ phân loại trên mã,
> - kết luận mới chỉ đúng với một LLM và hai bộ dữ liệu C/C++,
> - và LAVE tốn 14 lượt gọi LLM mỗi hàm.
>
> Hướng tiếp theo của em là mở rộng thực nghiệm sang nhiều LLM và bộ dữ liệu trên các ngôn ngữ lập trình khác, đồng thời giảm số lượt gọi LLM, chỉ giữ những cấu hình prompt hữu ích nhất.
