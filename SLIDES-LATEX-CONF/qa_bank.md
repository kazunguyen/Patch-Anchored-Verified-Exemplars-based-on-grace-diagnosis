# Ngân hàng Q&A và Chi tiết dự phòng (Cập nhật theo từng Phần)

Tài liệu này lưu lại toàn bộ số liệu kỹ thuật, cấu hình chi tiết và lập luận bảo vệ đã lược bỏ khỏi slide chính để trả lời Hội đồng khi hỏi sâu.

---

## Phần 01: Đặt vấn đề

### Nhóm 1: Vì sao chọn In-context Learning thay vì Fine-tuning, Distillation hay Decision Model (như Jev)? (Slide N0)
- **Vì sao không dùng Fine-tuning (tinh chỉnh LLM)?** Fine-tuning phải cập nhật tham số của LLM trên tập mã nguồn có nhãn, nên lặp lại nguyên vẹn cả hai hạn chế của học sâu truyền thống đã nêu ở Chương 1: chi phí thời gian/GPU lớn mỗi lần đổi dữ liệu hoặc kiến trúc, và chất lượng phụ thuộc nặng vào quy mô cùng độ sạch của nhãn lỗ hổng (trong khi dữ liệu lỗ hổng vừa khan hiếm vừa có tỷ lệ nhiễu nhãn và trùng lặp cao).
- **Vì sao không dùng Knowledge Distillation (chưng cất tri thức)?** Distillation đòi hỏi gọi LLM đóng vai mô hình giáo viên trên **toàn bộ tập huấn luyện lớn** để dạy mô hình học sinh nhỏ (thay vì chỉ gọi trên các hàm cần dự đoán). Quan trọng hơn, tín hiệu để chưng cất chỉ có hai nguồn: hoặc dùng nhãn tự gán của chính LLM (vốn còn độ tin cậy thấp ở bài toán phát hiện lỗ hổng, như Ding và cộng sự 2025 đã chỉ ra), hoặc phải dùng nhãn thật do chuyên gia gán (tức quay lại đúng điểm nghẽn khan hiếm nhãn).
- **Vì sao không dùng các Decision Model (ví dụ Jev của TypeSafe AI, hoặc các bản mở mới như Laya / OpenJev)?**
  1. *Decision Model hoạt động thế nào?* Thay vì sinh từng token văn bản như LLM hội thoại, mô hình "System One" nhận hai phần cố định: một khối dữ liệu `state` (mã hóa một lần) và danh sách `questions` định kiểu (`Choice`, `Score`, `Noul`), rồi qua **một lần truyền xuôi** trả thẳng xác suất được hiệu chuẩn (RLCD) thay cho văn bản tự do.
  2. *Có mô hình mở không và có đo được độ nhạy không?* Có một số bản mở xuất hiện sau đó (như `Laya` `421M–0.8B` trên ModernBERT hay `OpenJev` `151M`). Vì mô hình trả về xác suất liên tục $p \in (0,1)$, **về mặt kỹ thuật vẫn đo được độ nhạy** nếu thay đổi ví dụ trong `state` và đo biến thiên $\ell(p)$.
  3. *Vì sao khóa luận vẫn dùng LLM tự hồi quy mở (`Qwen3-Coder`) + In-context Learning?* **(a)** Mục tiêu Vế 1 (RQ1–RQ5) là **tái lập và chẩn đoán đúng phương pháp GRACE**, vốn được xây trên LLM sinh ngôn ngữ; đổi sang mô hình phi-tự-hồi quy khác họ sẽ không còn kiểm chứng được cơ chế của GRACE. **(b)** Jev gốc là mô hình đóng qua API (lặp lại rủi ro không cố định được phiên bản như GPT-4), còn các bản mở hiện có (`Laya` `421M–0,8B`, `OpenJev` `151M`) dùng encoder cỡ nhỏ cho phân loại/điều hướng tổng quát chứ chưa phải LLM mã nguồn cỡ lớn giàu tri thức C/C++. **(c)** LLM mở cho phép cố định trọng số và đọc trực tiếp logit token $z_0, z_1$ ngay trong cùng pipeline tái lập. *(Lưu ý: LAVE vẫn tiêu tốn token xử lý gấp `14` lần GRACE do gọi 14 lượt prompt/hàm; chọn LLM mở là để tự chủ phiên bản và đọc logit trực tiếp, không phải để giảm chi phí token.)*

---

## Phần 02: Tái lập và chẩn đoán GRACE

### Nhóm 1: Khác biệt giữa bài báo gốc và mã nguồn công bố (Bảng 3.2)
- **Truy xuất ngữ nghĩa:** Bài báo mô tả dùng t-SNE giảm chiều vector CodeT5 và đo khoảng cách L2. Mã nguồn tác giả thực chất dùng phép biến đổi whitening xuống 256 chiều, chuẩn hóa vector và tính tích vô hướng. Bản tái lập đi theo mã nguồn, nhưng sửa lỗi nạp mô hình (dùng đúng lớp `T5EncoderModel` thay vì `RobertaModel` như mã công bố).
- **Truy xuất cú pháp & điểm kết hợp:** Bài báo nêu SimSBT và khoảng cách Levenshtein nhưng không ghi $K$ và trọng số $\omega$. Mã nguồn dùng chuỗi AST với `seqratio`, $K=5$, $\omega=0{,}7$. Bản tái lập giữ $K=5$, $\omega=0{,}7$, chỉ lấy 1 ví dụ cao nhất, trích chuỗi loại nút từ CPG và so bằng `SequenceMatcher`, đồng thời loại các hàm trùng chính xác với hàm đích.
- **Trích xuất CPG:** Mã nguồn chỉ kèm sẵn một bản Joern đã biên dịch không rõ phiên bản và thiếu bước tạo đồ thị từ dữ liệu thô. Bản tái lập tự chạy Joern trên Linux kèm kiểm tra SHA-256 và giới hạn `40` nút, `80` cạnh trong prompt để kiểm soát độ dài.
- **Khung prompt và câu trả lời:** Mã nguồn tác giả cắt theo số ký tự (`4.000` ký tự cho mã/ví dụ, `2.000` ký tự cho nút/cạnh) và câu dẫn ví dụ bị thiếu chỗ điền nhãn. Bản tái lập dùng khung đầy đủ kèm nhãn thật của bài báo, cắt theo `8.192` token của Qwen và yêu cầu trả lời một chữ số `0` hoặc `1` theo mã nguồn để đọc trực tiếp logit $z_0, z_1$.

### Nhóm 2: Làm sạch tập train và tính công bằng thực nghiệm
- **Quy trình chuẩn hóa & làm sạch SHA-256:** Tách token C/C++, bỏ chú thích và khoảng trắng định dạng, giữ nguyên chuỗi và ký tự hằng rồi băm SHA-256. Loại khỏi split train các hàm trùng chính xác với validation hoặc test, các nhóm có nhãn mâu thuẫn, và giữ đúng 1 đại diện (ID nhỏ nhất theo thứ tự từ điển) cho nhóm trùng cùng nhãn.
- **Kết quả sau làm sạch:** Devign giảm từ `21.854` xuống `21.691` hàm (trong đó `9.933` có lỗ hổng), ReVeal giảm từ `18.187` xuống `17.636` hàm (hàm có lỗ hổng giảm từ `1.800` xuống `1.522`). Split validation và test được giữ nguyên hoàn toàn để giữ chuẩn đối sánh.
- **Khóa ngưỡng:** Mọi chỉ số phân loại (MCC) của từng arm đều dùng ngưỡng tối đa hóa MCC trên validation rồi khóa trước khi tính trên test. Hai chỉ số AUROC và AP độc lập hoàn toàn với ngưỡng.

### Nhóm 2b: Phân biệt rạch ròi `logit`, `logprob`, `điểm dự đoán p` và `log-odds l(p)` (Slide N6b)
- **1. LLM trực tiếp trả về cái gì? $\rightarrow$ Vector `logit` thô $\mathbf{z} \in \mathbb{R}^{|V|}$:**
  - Tại vị trí sinh token trả lời đầu tiên, lớp tuyến tính cuối của `Qwen3-Coder` trả về một vector điểm thô chưa chuẩn hóa (`logit`) $z_v \in (-\infty, +\infty)$ cho toàn bộ từ vựng $V$. Ta trích hai phần tử $z_0$ (ứng với token `'0'`) và $z_1$ (ứng với token `'1'`).
- **2. `Logprob` ($\text{lp}_0, \text{lp}_1 \le 0$) là gì và dùng ở đâu?**
  - Là kết quả lấy `log_softmax` trên **toàn bộ từ vựng $V$**: $\text{lp}_t = \ln P(t \mid \text{prompt}) = z_t - \ln\sum_{v\in V} e^{z_v} \le 0$.
  - Trong mã nguồn thực nghiệm, `logprob_0` và `logprob_1` được ghi lại để kiểm tra xem tổng xác suất $e^{\text{lp}_0} + e^{\text{lp}_1}$ có tập trung vào hai chữ số `'0'`, `'1'` hay bị phân tán sang token rác khác.
  - *Điểm mấu chốt nếu Hội đồng hỏi xoáy:* Hằng số chuẩn hóa $\ln\sum_{v\in V} e^{z_v}$ giống hệt nhau cho mọi token trong cùng một lượt chạy, nên **hiệu hai logprob bằng chính xác hiệu hai logit**: $\text{lp}_1 - \text{lp}_0 = z_1 - z_0$.
- **3. `Điểm dự đoán` $p \in (0, 1)$ là gì và dùng ở những bước nào?**
  - Là xác suất có điều kiện LLM chọn `'1'` khi chỉ xét hai đáp án hợp lệ `{'0', '1'}`:
    $$p = \frac{e^{z_1}}{e^{z_0} + e^{z_1}} = \sigma(z_1 - z_0) = \sigma(\text{lp}_1 - \text{lp}_0) \in (0, 1)$$
  - *Ba nơi dùng trực tiếp số $p$:* **(i)** Chương 3 (RQ1–RQ5): xếp hạng các hàm để tính **AUROC, AP** và cắt ngưỡng $p \ge \tau$ để tính **MCC, F1**; **(ii)** Chương 4: tạo **10 biến điểm arm $\mathbf{a} \in (0, 1)^{10}$** đưa vào LAVE (với `B1-shuf` và `B2-rand`, lấy trung bình cộng $p$ qua 3 seed 42, 43, 44); **(iii)** đầu ra xác suất cuối cùng của LAVE, PQVE và cổng `p_gate`.
- **4. `Log-odds` $\ell(p) = \ln\frac{p}{1-p} \in \mathbb{R}$ (cẩn thận bẫy trùng tên "hàm logit" trong thống kê!) dùng ở bước nào?**
  - Trong thống kê và trong mã Python của LAVE (`def logit(p):`), hàm ngược của sigmoid $\ell(p) = \ln\frac{p}{1-p}$ cũng được gọi là hàm `logit(p)`. Cần phân biệt rõ: *logit token* $z_t$ là đầu ra thô của mạng LLM trên từng token từ vựng, còn *log-odds* $\ell(p)$ là biến đổi thang đo của một xác suất nhị phân $p \in (0,1)$ (sau khi kẹp $p \in [10^{-6}, 1 - 10^{-6}]$). Với arm chạy 1 lượt chưa chạm biên kẹp, $\ell(p) = z_1 - z_0$.
  - *Hai nơi dùng trực tiếp thang log-odds:* **(i)** Tính **3 biến độ nhạy $\mathbf{q} = (q_1, q_2, q_3)$** của LAVE ($q_1 = \ell(p_{\text{B2}})$, $q_2 = \ell(p_{\text{B2}}) - \ell(p_{\text{B2-flip}})$, $q_3 = \ell(p_{\text{B2}}) - \ell(p_{\text{B2-nolabel}})$) trước khi nhân với `SRC-34` tạo 102 biến tích; **(ii)** lưu đầu ra tuyến tính trước sigmoid của **5 mô hình phân loại nền trên mã** (`logit_semantic_lr`, `logit_semantic_lr_balanced`, `logit_semantic_mlp`, `logit_lexical`, `logit_numeric`) trong `SRC-34`.

### Nhóm 3: Chi tiết bộ phân loại hằng (RQ1) và bảng số liệu phụ
- **Đối chứng bộ phân loại hằng (Bảng 3.8):**
  - So với bộ luôn đoán có lỗ hổng: trên Devign, `B2` có $\Delta\text{AUROC} = +0{,}0305$ $[+0{,}0040;\ +0{,}0568]$ và $\Delta\text{MCC} = +0{,}0597$ $[+0{,}0153;\ +0{,}1036]$, nhưng $\Delta\text{F1} = -0{,}0811$ $[-0{,}1047;\ -0{,}0576]$. Trên ReVeal, $\Delta\text{AUROC} = +0{,}0662$ $[+0{,}0161;\ +0{,}1169]$, $\Delta\text{MCC} = +0{,}0645$ $[+0{,}0132;\ +0{,}1116]$, còn CI của $\Delta\text{F1}$ ($+0{,}0168$ $[-0{,}0072;\ +0{,}0387]$) chứa $0$.
  - Kết quả này khẳng định vì sao dùng F1 đơn độc ở bài báo gốc dễ gây ngộ nhận khi hàm dương chiếm gần nửa tập dữ liệu.

### Nhóm 4: Quy trình xây dựng và lọc bộ cặp đối lập (`B3`, Bảng 3.3)
- **Nguồn cặp:**
  - *Devign:* Áp commit vá của FFmpeg/QEMU lên `9.933` hàm có lỗ hổng $\rightarrow$ `7.061` dựng được bản sau vá $\rightarrow$ `219` cặp trùng chính xác (sau chuẩn hóa token) với một hàm không lỗ hổng trong split train đã làm sạch.
  - *ReVeal:* Không có commit vá trong metadata $\rightarrow$ ghép mỗi hàm có lỗ hổng (`1.522`) với một hàm không lỗ hổng tương đồng nhất bằng bộ truy xuất của GRACE.
- **Lọc tự động 2 lượt độc lập:** Lượt 1 kiểm tra cùng hàm, độ giống token $\ge 0{,}85$, tối đa 6 chỗ thay đổi và trích dẫn đúng dòng sửa. Lượt 2 kiểm tra thuộc loại sửa lỗi an ninh hợp lệ. Sau cả hai lượt và loại trùng hàm vế không lỗ hổng còn `91` cặp (`41,6%`) trên Devign và `237` cặp (`15,6%`) trên ReVeal. Sau khi lọc giới hạn độ dài (≤ `1.500` token mỗi hàm, ≤ `500` token key difference) còn **`84`** cặp Devign (dùng `81` val / `79` test) và **`201`** cặp ReVeal (dùng `152` val / `145` test).
- **Dịch chuyển điểm của B3:** Tại ngưỡng `0,5`, tỷ lệ dự đoán có lỗ hổng của `B3` lên tới **`78,66%`** trên Devign và **`53,74%`** trên ReVeal (so với `65,08%` và `46,00%` của `B2`).

### Nhóm 5: Rủi ro rò rỉ dữ liệu & Giải thích kết quả B2-labelonly / SUP-LR
- **Vì sao `B2-labelonly` vượt `B2` trên ReVeal (`+0,0344`)?** Do bỏ phần mã nguồn dài của ví dụ giúp prompt gọn, giảm nhiễu từ ví dụ không tương đồng cơ chế lỗi, chỉ giữ hiệu ứng neo từ nhãn của khối demo.
- **Vì sao ReVeal chưa kiểm tra được tách theo commit ở mục SUP-LR?** Tập ReVeal công bố không lưu định danh commit, nên hiện tượng suy giảm trên commit mới mới được kiểm chứng trực tiếp trên Devign (`65,0%` đã thấy vs `35,0%` chưa thấy). Trong khi đó bootstrap ghép cặp trên ReVeal vẫn gom theo nhóm tệp (`646` tệp) để kiểm soát tương quan nội bộ.

---

## Phần 03: Phương pháp đề xuất LAVE

### Nhóm 1: Vì sao lại dùng meta-learner và độ nhạy
- **LAVE có phải chỉ là stacking?** Về kỹ thuật, LAVE là một meta-learner theo stacking (Wolpert 1992), hồi quy logistic L2 chỉ là công cụ. Điểm mới là nguồn tín hiệu: phản ứng của **cùng một LLM** trước nhiều phiên bản prompt có kiểm soát của **cùng một hàm**, cùng 102 tích tương tác giữa độ nhạy và đặc trưng mã. EnStack chỉ gộp đầu ra của nhiều mô hình khác nhau trên cùng đầu vào. Trong phạm vi tài liệu đã khảo sát, chưa thấy công trình phát hiện lỗ hổng nào dùng độ nhạy của điểm LLM trước thay đổi prompt làm đặc trưng.
- **Vì sao cần cả điểm lẫn độ nhạy, khi độ nhạy tính từ chính các điểm?** Hồi quy logistic chỉ cộng các biến theo trọng số, mà phép đổi sang log-odds là phi tuyến. Hai điểm `0,016` và `0,001` gần như bằng nhau trên thang xác suất nhưng cách nhau khoảng `2,8` trên thang log-odds. Vì vậy phải đưa hiệu log-odds vào như một biến riêng.
- **Ý tưởng LAVE đến từ đâu?** Từ RQ2: chỉ đảo nhãn ví dụ, giữ nguyên mã, dự đoán đổi ở `20,28%` (D) và `10,69%` (R), trong khi gọi lặp không đổi dự đoán nào. Vậy cả điểm dự đoán lẫn mức thay đổi của điểm khi đổi thông tin trong prompt đều có thể là tín hiệu.
- **Vì sao chỉ đo độ nhạy với nhãn?** Hai cặp `B2`/`B2-flip` và `B2`/`B2-nolabel` giữ nguyên mã hàm, đồ thị và mã ví dụ, chỉ khác nhãn ví dụ. Chênh lệch giữa chúng đo đúng độ nhạy với nhãn, không lẫn với độ nhạy với prompt nói chung. Đây cũng là thành phần có tác động mạnh nhất ở RQ2 (`20,28%` và `10,69%` hàm đổi dự đoán).
- **Công thức:** $\ell(p) = \ln\frac{p}{1-p}$, $p$ chặn trong $[10^{-6}, 1-10^{-6}]$. $q_1 = \ell(p_{B2})$, $q_2 = \ell(p_{B2}) - \ell(p_{B2\text{-flip}})$, $q_3 = \ell(p_{B2}) - \ell(p_{B2\text{-nolabel}})$.

### Nhóm 2: Chi tiết SRC-34
- **26 chỉ số tĩnh:** 3 chỉ số kích thước (byte, dòng, token, lấy $\ln(1+n)$), 17 chỉ số cú pháp (`if`, `else`, `for`, `while`, `switch`, `case`, `return`, `goto`, `break`, `sizeof`, `NULL`, dấu sao, `->`, `[`, so sánh, logic, số học), 6 chỉ số thao tác nhạy cảm (cấp phát, giải phóng, sao chép, đọc đầu vào, xử lý lỗi, `assert`).
- **6 điểm phân loại (lưu ở dạng logit, trừ `p_gate`):** LR trên CodeT5 ($C = 1$, cũng là SUP-LR), LR cân bằng lớp, MLP 1 lớp ẩn 128 nơ-ron, SGD trên TF-IDF (1–2 gram token, 3–5 gram ký tự), LR trên 26 chỉ số tĩnh, và cổng kết hợp `p_gate`. Cổng chọn theo MCC bằng kiểm tra chéo theo nhóm trên split train: Devign dùng LR gộp biến 1, 3, 4, 5, còn ReVeal dùng chính mô hình TF-IDF.
- **2 số đo:** độ chắc chắn $|p_{gate} - 0{,}5|$ và độ bất đồng $|p_{mlp} - p_{lexical}|$. Chúng báo cho LAVE biết khi nào các bộ trên mã không chắc hoặc không thống nhất, tức lúc tín hiệu LLM có thể giúp nhiều nhất.
- **Vì sao không dùng thẳng SUP-LR?** Lợi thế của SUP-LR tập trung ở `65,0%` hàm Devign trùng commit với train. Trên `35,0%` commit mới, nó gần như không còn hơn `B2`. LAVE cần thêm nguồn tín hiệu ít phụ thuộc split train.

### Nhóm 3: 10 điểm arm và chi phí 14 lượt
- **10 biến:** `B0` (1), họ `B1`: `B1`, `B1-full`, trung bình 3 seed `B1-shuf` (3), họ `B2`: `B2`, `B2-flip`, `B2-labelonly`, `B2-nolabel`, trung bình 3 seed `B2-rand` (5), `B3` (1). 8 biến cần 1 lượt, 2 biến trung bình cần 3 lượt, nên $8 + 6 = 14$ lượt gọi LLM cho mỗi hàm.
- **Arm không đưa vào:** `B2-rep` cho cùng điểm với `B2` nên không thêm thông tin. `B2-nocpg` chỉ dùng để trả lời RQ1. `B3-nodiff`, `B3-swap`, `B3-flip` là đối chứng của cặp đối lập.
- **Vì sao chỉ nhân độ nhạy với SRC-34?** Nếu nhân cả 13 biến LLM với 34 biến thì có 442 tích, quá nhiều so với khoảng 2.300–2.700 hàm validation.

### Nhóm 4: Huấn luyện và chống rò rỉ
- **Vì sao huấn luyện LAVE trên validation?** (1) Chấm 14 lượt cho gần 40.000 hàm train vượt quá tài nguyên GPU. (2) Mô hình nền SRC-34 đã học trên train nên điểm của chúng trên train lạc quan hơn thực tế. Trên validation chúng chưa thấy nhãn.
- **Quy trình 8 bước:** chuẩn hóa 47 biến thô, tạo 102 tích từ giá trị đã chuẩn hóa (căn giữa theo Aiken và West), chuẩn hóa lại các tích, hồi quy logistic phạt L2 cùng hệ số cho cả 149 trọng số (không phạt hệ số chặn), tối ưu bằng majorization-minimization tới khi chuẩn gradient $< 10^{-8}$.
- **Chọn $C$:** tập $\{0{,}001;\ 0{,}01;\ 0{,}05;\ 0{,}1;\ 1{,}0\}$, 3 fold theo nhóm (commit trên Devign, tệp trên ReVeal), mọi thống kê chuẩn hóa chỉ tính trên 2 fold huấn luyện, chọn theo AP của dự đoán OOF, hòa thì chọn $C$ nhỏ hơn. Cả hai bộ đều chọn $C = 0{,}01$.
- **Chọn ngưỡng $\tau$:** quét 0,01–0,99 bước 0,01 trên OOF, tối đa MCC, hòa thì ưu tiên gần 0,5 rồi nhỏ hơn. LAVE: `0,42` (Devign), `0,20` (ReVeal). PQVE: `0,46` và `0,16`, cũng $C = 0{,}01$.
- **Khóa:** $\mu$, $s$ của 47 biến và 102 tích, trọng số, hệ số chặn, thứ tự biến, $C$, $\tau$ và SHA-256 của tệp đầu vào, rồi mới chấm test.
- **Validation dùng:** Devign `2.732` hàm thuộc `2.025` commit, ReVeal `2.273` hàm thuộc `627` tệp.

### Nhóm 5: Ví dụ minh họa `mov_update_dts_shift`
- **Nhánh mã nguồn:** 33 token, một `if`, hai `->`, một phép so sánh, không có lời gọi nhạy cảm. 5 mô hình nền cho `0,793`, `0,818` (hai LR CodeT5), `0,560` (MLP), `0,372` (TF-IDF), `0,415` (chỉ số tĩnh). `p_gate = 0,453`, độ chắc chắn `0,047`, độ bất đồng `0,189`.
- **Nhánh GRACE:** ví dụ truy xuất có nhãn có lỗ hổng. `B2 = 0,0156`, `B2-flip = 0,9992`, `B2-nolabel = 0,239`. $\ell$ tương ứng `−4,15`, `7,12`, `−1,16`.
- **Ca này có được chọn lọc không?** Đây là ca minh họa cơ chế, không phải bằng chứng hiệu năng. Bằng chứng nằm ở kết quả tổng thể trên toàn split test ở Phần 04.

---

## Phần 04: Đánh giá thực nghiệm

### Nhóm 1: Bảng số liệu đầy đủ trên split test (Bảng 5.1)
| Mô hình | τ (D) | AP (D) | AUROC (D) | MCC (D) | τ (R) | AP (R) | AUROC (R) | MCC (R) |
|---|---|---|---|---|---|---|---|---|
| LAVE | 0,42 | **0,6998** | **0,7353** | **0,3425** | 0,20 | **0,4664** | **0,8107** | **0,4068** |
| PQVE | 0,46 | 0,6849 | 0,7123 | 0,2813 | 0,16 | 0,3369 | 0,7839 | 0,3368 |
| SUP-LR | 0,35 | 0,6332 | 0,6563 | 0,2022 | 0,10 | 0,2679 | 0,7433 | 0,2396 |
| B2 | 0,70 | 0,4856 | 0,5305 | 0,0597 | 0,12 | 0,1221 | 0,5662 | 0,0645 |
| B0 | 0,98 | 0,5153 | 0,5405 | 0,0922 | 0,30 | 0,1260 | 0,5740 | 0,0874 |

- Mỗi mô hình dùng ngưỡng riêng của chính nó, chọn theo MCC trên validation. Split test: 2.732 hàm Devign, 2.274 hàm ReVeal. Bootstrap 5.000 lượt, seed `20261117`.
- AP OOF trên validation (chỉ dùng chọn tham số): PQVE `0,6570` / LAVE `0,6843` (D), PQVE `0,3552` / LAVE `0,4070` (R).

### Nhóm 2: Hiệu số LAVE với các mô hình khác (Bảng 5.2)
- **LAVE − SUP-LR:** ΔAUROC `+0,0790` [+0,0594; +0,0990] (D), `+0,0674` [+0,0411; +0,0938] (R). ΔMCC `+0,1403` (D), `+0,1672` (R).
- **LAVE − B2:** ΔAUROC `+0,2048` (D), `+0,2445` (R). ΔMCC `+0,2828` (D), `+0,3423` (R).
- **LAVE − B0:** ΔAUROC `+0,1948` (D), `+0,2366` (R). ΔMCC `+0,2504` (D), `+0,3194` (R).
- **Ngoại lệ duy nhất:** ΔAP(LAVE, PQVE) trên Devign `+0,0149` [−0,0027; +0,0327], CI chứa 0.

### Nhóm 3: Ablation chi tiết
- **LAVE-47 (bỏ 102 tích):** LAVE-47 − PQVE: Devign ΔAP `+0,0187`, ΔAUROC `+0,0147` (CI > 0, chưa tới δ), ΔMCC `+0,0477` (vượt δ). ReVeal ΔAP `+0,0501` (CI > 0), ΔAUROC và ΔMCC CI chứa 0.
- **LAVE − LAVE-47:** Devign cận trên CI ΔAUROC `0,0186 < δ` ⇒ loại trừ lợi ích xếp hạng của tích. ReVeal ΔAP `+0,0794` [+0,0390; +0,1142], chiếm phần lớn mức `+0,1295` của LAVE so với PQVE.
- **Ba mô hình đặt cạnh nhau (số liệu nằm trong biểu đồ trang 21, không còn bảng riêng):** PQVE (34 biến) AP/AUROC/MCC `0,6849 / 0,7123 / 0,2813` (D), `0,3369 / 0,7839 / 0,3368` (R). LAVE-47 (47 biến) `0,7036 / 0,7270 / 0,3289` (D), `0,3870 / 0,7936 / 0,3642` (R). LAVE (149 biến) `0,6998 / 0,7353 / 0,3425` (D), `0,4664 / 0,8107 / 0,4068` (R). Ngưỡng LAVE-47: `0,47` (D), `0,19` (R).
- **"Bỏ 102 tích mà một số chỉ số vẫn tốt, sao vẫn cần 149 đặc trưng?"** (1) 102 tích chỉ là phép nhân trên 47 biến đã có, không thêm lượt gọi LLM nào, nên chi phí suy luận của LAVE và LAVE-47 như nhau. (2) Chỉ LAVE đầy đủ vượt PQVE với CI > 0 ở cả AUROC lẫn MCC trên cả hai bộ. LAVE-47 trên ReVeal chưa đủ bằng chứng về AUROC và MCC. (3) Thừa nhận: tích chủ yếu giúp ReVeal (ΔAP `+0,0794`), trên Devign gần như không thêm, AP của LAVE-47 còn nhỉnh hơn LAVE (`0,7036` so với `0,6998`). Nếu chỉ xét Devign thì LAVE-47 là lựa chọn gọn hơn.
- **Cách "bỏ" một biến:** thay giá trị ở mọi hàm (cả validation và test) bằng trung bình $\mu_j$ đã khóa ⇒ sau chuẩn hóa bằng 0, các tích của nó cũng bằng 0. Mô hình được huấn luyện lại.
- **Bỏ nhãn đảo (B2-flip, q₂, 34 tích):** ReVeal ΔAP `+0,0680`, ΔAUROC `+0,0156` [+0,0040; +0,0271], ΔMCC `+0,0434` [+0,0032; +0,0829]. Devign không đáng kể.
- **Bỏ đồ thị khỏi B2 (thay bằng B2-nocpg, tính lại q):** ReVeal ΔAP `+0,0445`, ΔAUROC `+0,0142`, ΔMCC `+0,0366` (vượt δ). Lưu ý họ B1, B2-flip, B2-nolabel vẫn giữ CPG nên biến thể này không bỏ hết thông tin đồ thị.
- **Bỏ ví dụ ngẫu nhiên:** ReVeal ΔMCC `+0,0123` [+0,0003; +0,0234], CI > 0 nhưng chưa tới δ.

### Nhóm 4: Câu hỏi phản biện dễ gặp
- **"RQ3 nói CPG không giúp, sao ở đây bỏ CPG lại giảm?"** RQ3 đo CPG như một prompt đơn lẻ (xếp hạng của chính B1/B2). Ở đây CPG là một phần của tín hiệu đưa vào meta-learner, và tác động chỉ rõ trên ReVeal ở MCC. Hai kết quả không mâu thuẫn: CPG không làm LLM xếp hạng tốt hơn, nhưng điểm có CPG mang thông tin bổ sung khi kết hợp.
- **"Devign: bỏ từng nhóm không giảm, vậy tín hiệu GRACE có thật không?"** Trên Devign các nhóm có thể thay thế nhau. Bỏ toàn bộ tín hiệu GRACE thì LAVE trở thành PQVE và giảm rõ (ΔAUROC `+0,0230`, ΔMCC `+0,0613`, CI > 0). Biến thể bỏ nhãn đảo cũng bỏ cùng lúc B2-flip và q₂, nên chưa tách được phần của riêng độ nhạy.
- **"Vì sao Recall trên ReVeal của LAVE thấp hơn PQVE?"** Ngưỡng chọn theo MCC trên validation. Trên ReVeal mất cân bằng, MCC ưu tiên giảm báo giả: FP giảm 93 ca, TP chỉ giảm 9 ca. F1 vẫn tăng `0,4096 → 0,4636`.
- **"Lợi ích có phải do rò rỉ?"** Mô hình nền SRC-34 học trên train đã làm sạch SHA-256, LAVE học trên validation, mọi thống kê chuẩn hóa, $C$, $\tau$ được khóa và băm trước khi đọc nhãn test. Hạn chế còn lại (rò rỉ thăm dò, 1 LLM) trình bày ở Phần 05.

---

## Phần 05: Kết luận, hạn chế và hướng phát triển

### Nhóm 1: Hạn chế (trả lời thẳng, không né)
- **Split test không hoàn toàn được giữ kín trong quá trình phát triển:** Ở mức pipeline, nhãn test không đi vào bất kỳ bước huấn luyện, chọn $C$ hay chọn ngưỡng nào của phiên bản cuối, và mã băm tệp dự đoán được kiểm tra trước khi đọc nhãn test. Tuy vậy, chỉ số test của các thử nghiệm trước LAVE cuối đã được xem. Một số quyết định (mức phạt cho tích tương tác, huấn luyện lại bộ phân loại trên kho ví dụ) đưa ra sau khi thấy các con số đó, nên cấu hình cuối có thể gián tiếp thích nghi với test. Cách khắc phục: chạy LAVE đã khóa trên PrimeVul.
- **Bước làm sạch có dùng test không?** Có dùng **mã** test để loại hàm train trùng chính xác, nhưng không dùng **nhãn**, và mục đích là tránh rò rỉ chứ không phải tối ưu kết quả.
- **Chồng lấn commit Devign:** 65% hàm test thuộc commit đã có trong train. Khoảng cách tuyệt đối LAVE/PQVE với GRACE trên Devign có thể bị phóng đại. Hiệu LAVE − PQVE ít bị ảnh hưởng hơn vì hai mô hình chứa cùng các bộ phân loại, nhưng điều này chưa đủ để khẳng định chồng lấn hoàn toàn không ảnh hưởng đến mức chênh giữa hai mô hình (theo lưu ý của thầy, không nói quá). ReVeal không có commit nên chưa kiểm tra được. Nhãn Devign cũng có nhiễu (Croft et al., 2023).
- **Pool B3:** hai lượt duyệt do trợ lý AI thực hiện để độc lập với người làm thí nghiệm và nhất quán, nhưng chưa bằng chuyên gia bảo mật. Cặp ReVeal chỉ dựa trên tương đồng mã. Kết luận RQ5 chỉ đúng trong điều kiện này.
- **Một LLM:** Qwen3-Coder-30B-A3B-Instruct, lượng tử hóa Q4\_K\_M. Chưa khẳng định được cho GPT-4 hay mô hình lớn hơn, nhưng cho một góc nhìn độc lập với GPT-4 và quy trình chạy lại được nguyên vẹn với LLM khác.
- **Validation nhỏ:** 2.732 / 2.273 hàm cho 149 biến, nên dùng $C = 0{,}01$ (phạt mạnh). CI các phép ablation rộng, chưa tách được riêng $q_2$ với điểm B2-flip.

### Nhóm 2: Chi phí 14 lượt
- **"14 lượt có tương xứng với mức cải thiện không?"** Đổi lại so với PQVE: Devign AUROC `+0,0230`, MCC `+0,0613`, F1 `0,606 → 0,656`. ReVeal AUROC `+0,0267`, MCC `+0,0701`, số báo giả `201 → 108`. Trả lời trung thực: mức tăng có bằng chứng nhưng chưa lớn, nên giảm chi phí là hướng ưu tiên (bỏ 4 lượt ngay, gọi chọn lọc theo $p_{gate}$).
- Mỗi lượt chỉ đọc logit token đầu tiên, không sinh văn bản dài, nên chi phí tuyệt đối mỗi lượt thấp (tỷ lệ so với GRACE cùng cách đọc logit vẫn khoảng 14 lần).
- 14 lượt độc lập, chạy song song được. Các prompt họ B2 chung phần lớn nội dung nên tận dụng được bộ nhớ đệm prompt. CPG và truy xuất ví dụ chỉ làm 1 lần mỗi hàm.
- 4 lượt (`B2-nolabel` và 3 seed `B2-rand`) là ứng viên đầu tiên để cắt giảm, vì nhóm tín hiệu tương ứng gần như không đóng góp. Khóa luận chưa chạy lại LAVE sau khi bỏ chúng, nên không khẳng định là bỏ được.
- Trong bài toán ưu tiên rà soát, chi phí chuyên gia đọc một hàm lớn hơn nhiều so với vài lượt suy luận trên mô hình chạy cục bộ.

### Nhóm 3: Hướng phát triển (chi tiết thêm)
- **Gọi chọn lọc:** chỉ gọi LLM cho hàm có $p_{gate}$ gần 0,5, tức các bộ trên mã chưa chắc chắn (như ca `mov_update_dts_shift`, $p_{gate} = 0{,}453$).
- **Ngôn ngữ khác:** khối tín hiệu GRACE gần như không phụ thuộc ngôn ngữ, phần cần thay chủ yếu là 26 chỉ số tĩnh thiết kế cho thao tác bộ nhớ C/C++.
- **Định vị nguyên nhân:** thay vì đổi nhãn ví dụ, lần lượt sửa từng câu lệnh của hàm và đo thay đổi điểm LLM, rồi so với dòng được sửa trong bản vá (Big-Vul).
- **Mã nguồn công khai:** `github.com/kazunguyen/grace-diagnosis-and-lave`.

## Kiến thức nền: câu hỏi lý thuyết dễ bị hỏi vặn (tệp riêng `nen.pdf`)
Trang 1 của `nen.pdf` là mục lục bấm được: N0–N17 ở trang 2–21, bảng bổ sung ở trang 22–29, nguồn trích dẫn ở trang 30–31. Số trang dưới đây là trang trong `nen.pdf`.

| Câu hỏi dễ gặp | Trang |
| :--- | :--- |
| In-context Learning là gì, vì sao nhãn của ví dụ lại quan trọng (Min et al. và Wei et al. nói ngược nhau)? | N1, trang 3 |
| GRACE chọn ví dụ thế nào, $K$ và $\omega$ bằng bao nhiêu, vì sao bản tái lập dùng whitening thay t-SNE? | N2, trang 4 |
| Công thức Jaccard, Levenshtein, điểm kết hợp `mixed` | N3, trang 5 |
| CPG là gì, khác AST, CFG, PDG ở đâu? | N4, trang 6 |
| Joern xuất gì, đồ thị bị cắt ở 40 nút 80 cạnh có làm mất thông tin không? | N5, trang 7 |
| Vì sao đổi GPT-4 sang Qwen3-Coder, điểm $p$ lấy từ logit thế nào? | N6, trang 8 |
| Cặp đối lập dựng và duyệt thế nào, cặp ReVeal có phải bản vá thật không? | N7, trang 10 |
| Vì sao không dùng F1, AUROC, AP, MCC tính thế nào, mức ngẫu nhiên là bao nhiêu? | N8, trang 12 |
| Bootstrap ghép cặp theo nhóm là gì, vì sao lấy theo commit và tệp? | N9, trang 13 |
| 26 chỉ số tĩnh gồm những gì, vì sao lấy $\ln(1+n)$? | N10, trang 14 |
| Năm mô hình nền là gì, vì sao cần chúng khi đã có LLM? | N11, trang 15 |
| Cổng kết hợp `p_gate` chọn thế nào, độ chắc chắn và độ bất đồng là gì? | N12, trang 16 |
| Hồi quy logistic, sigmoid, ngưỡng $\tau$ | N13, trang 17 |
| Vì sao phạt L2 mà không phải L1, chọn $C$ thế nào, tối ưu bằng thuật toán gì? | N14, trang 18 |
| Vì sao độ nhạy tính trên log-odds, vì sao phải đưa thành biến riêng? | N15, trang 19 |
| Biến tương tác là gì, vì sao chuẩn hóa hai lần, vì sao chỉ 102 tích? | N16, trang 20 |
| Stacking, out-of-fold, vì sao LAVE học trên validation, khóa mô hình gồm những gì? | N17, trang 21 |
| Vì sao chọn In-context Learning thay vì fine-tuning hay các hướng khác? | N0, trang 2 |
| Logit, logprob, điểm $p$ và log-odds khác nhau thế nào? | N6b, trang 9 |
| Key difference của cặp đối lập được sinh thế nào? | N7b, trang 11 |
