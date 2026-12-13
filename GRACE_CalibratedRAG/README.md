# GRACE_CalibratedRAG: Đặc tả Kỹ thuật & Lộ trình Thực nghiệm

Thư mục thí nghiệm độc lập cho hướng cải tiến GRACE mang tên **Calibrated Abstract-Rule RAG (CAR-RAG)** trên nhánh Git `exp/calibrated-rule-rag` của kho lưu trữ `Graduation-Project`.

Tài liệu này tổng hợp đầy đủ cơ sở lý thuyết, bằng chứng chẩn đoán thực nghiệm trên tập `validation` của bản tái lập GRACE, cấu trúc tài nguyên tái sử dụng trong kho mã nguồn, tiến độ hiện tại và đặc tả chi tiết cho toàn bộ các bước tiếp theo đến khi hoàn tất triển khai và khởi chạy 5 phiên Pilot song song trên Kaggle `2 x NVIDIA Tesla T4`.

---

## 1. Định vị Đề tài, Mục tiêu & Ràng buộc Bất biến

### 1.1. Định vị hướng nghiên cứu
- **Tên phương pháp:** **Calibrated Abstract-Rule RAG (CAR-RAG)**.
- **Mục tiêu cốt lõi:** Khắc phục trực tiếp các điểm nghẽn đã chẩn đoán của GRACE trong khâu truy xuất tri thức và in-context learning (ICL) cho bài toán phát hiện lỗ hổng hàm C/C++ trên `Devign` và `ReVeal`, thông qua ba can thiệp trước và trong suy luận:
  1. Thay thế ví dụ hàm thô và danh sách CPG văn bản hóa bằng **Thẻ Quy tắc An ninh Trừu tượng (`Abstract Security-Pattern / Rule Cards`)** kèm bố cục **`Context-First`** (đặt tri thức tham chiếu trước hàm mục tiêu).
  2. Thay thế bộ truy xuất tương đồng từ vựng/cú pháp thuần túy bằng **Bộ truy xuất lai hướng cơ chế rủi ro trên CPU (`Risk-Signature Hybrid CPU Retriever`)** có cơ chế từ chối (`abstention`).
  3. Khử độ lệch tiên nghiệm nội tại do thẻ quy tắc gây ra bằng **Hiệu chuẩn ngữ cảnh trên hàm trung tính (`Null-Prompt Contextual Calibration`)** không cần huấn luyện.
- **Tính độc lập hoàn toàn với LAVE / PQVE:** Hướng tiếp cận này can thiệp hoàn toàn ở tầng RAG, cấu trúc prompt và hiệu chuẩn logit tiên nghiệm; **không sử dụng hay huấn luyện bộ phân loại chồng (stacking/meta-learner)** trên đặc trưng xác suất hậu nghiệm (`LAVE/`, `PQVE/`, `SUP-LR`), và **không tinh chỉnh trọng số mô hình ngôn ngữ nền**.

### 1.2. Ràng buộc hạ tầng, mô hình và kỷ luật đánh giá
Mọi thử nghiệm trong `GRACE_CalibratedRAG/` phải tuân thủ tuyệt đối các ràng buộc khóa cứng sau đây:

1. **Phạm vi ghi tệp:** Mọi mã nguồn mới, dữ liệu trung gian, báo cáo và bundle Kaggle chỉ được tạo bên trong `GRACE_CalibratedRAG/`. Tuyệt đối không sửa đổi các thư mục: `REPORT-LATEX/` (đang chứa bản thảo chưa commit), `LAVE/`, `PQVE/`, `GRACE/history/`, `GRACE/thresholds.json`, và `GRACE/shared/`.
2. **Hợp đồng thực thi Kaggle (`inference_runtime_lock.json`):**
   - Tệp hợp đồng khóa cứng: [inference_runtime_lock.json](../GRACE/shared/kaggle_workflow/inference_runtime_lock.json) (`contract_id = grace_qwen_q4_runtime_v1`, integrity SHA-256 `d79396de5d37ca6c3123ac05ea122d665f5f9b252aa0b32ac2b5c464b68e338f`, file SHA-256 `4c9c3bcff5e9fd32532d7edf85df7a961e45ec9c64bee3df8833d986a2eb276e`).
   - Phần cứng: Kaggle `2 x NVIDIA Tesla T4` (`--accelerator NvidiaTeslaT4`), bật Internet khi chạy `kaggle_setup.py` để biên dịch nguồn.
   - Backend: `llama-cpp-python==0.3.16` (sdist `llama_cpp_python-0.3.16.tar.gz`, SHA-256 `34ed0f9bd9431af045bb63d9324ae620ad0536653740e9bb163a2e1fcb973be6`), biên dịch CUDA với `-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=75`.
   - Tham số nạp mô hình: `n_ctx = 8192`, `n_gpu_layers = -1` (offload đủ 49 tầng), `n_batch = 256`, `n_ubatch = 256`, `split_mode = LLAMA_SPLIT_MODE_LAYER`, `seed = 4294967295`.
   - Mô hình GGUF: `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf` từ kernel nguồn `quangdung1111/qwen3coder30b-prepare-notebook` (SHA-256 `f6050b4da22869aa3fb9d94bb3314e9fc5a027d4741c1f97761c387d6b2b2335`).
   - Tokenizer khóa phiên bản: `Qwen/Qwen3-Coder-30B-A3B-Instruct` tại revision `b2cff646eb4bb1d68355c01b18ae02e7cf42d120` (bắt buộc `HF` token ID khớp 100% với `GGUF` token ID).
   - Quy tắc chấm điểm (`unconstrained_first_token_logits_v1`): tính log-softmax toàn từ vựng tại vị trí token sinh đầu tiên ngay sau prompt chat template (`user`), ghi nhận `logprob_0`, `logprob_1`, và xác suất nhị phân $s = \exp(\text{logprob}_1 - \text{logaddexp}(\text{logprob}_0, \text{logprob}_1))$.
3. **Kỷ luật tách biệt kho tri thức theo từng bộ dữ liệu:** Bám sát kỷ luật đánh giá của GRACE gốc (`Lu et al., 2024`), kho thẻ quy tắc và thống kê truy xuất cho **Devign** chỉ được xây dựng từ tập `Devign train`, và cho **ReVeal** chỉ được xây dựng từ tập `ReVeal train`. Không trộn chéo hai bộ dữ liệu, không rò rỉ bất kỳ mã nguồn hay nhãn nào từ `validation` hoặc `test`.
4. **Kỷ luật `validation` trước, `test` khóa một lần:** Toàn bộ chẩn đoán, thiết kế thẻ, hiệu chỉnh siêu tham số truy xuất và vòng chạy Pilot chỉ thực hiện trên `validation` (hoặc Leave-One-Out trên `train`). Chỉ sau khi hoàn tất chọn cấu hình và khóa ngưỡng trên toàn bộ `validation` mới được phép chấm đúng một lần trên `test`.

---

## 2. Cơ sở Lý thuyết & Chẩn đoán Thực nghiệm từ Bản Tái lập GRACE

### 2.1. Bằng chứng định lượng trên tập `validation` (`seed = 42`, chưa chạm `test`)
Tổng hợp từ kết quả lịch sử trong `GRACE/history/` và `GRACE/B2s/B2-nocpg/validation_outputs/` cho thấy những bất thường mang tính hệ thống ở chuỗi prompt gốc của GRACE:

| Cấu hình (`seed = 42`) | Mô tả ngắn | Devign AUROC (`N=2.732`, 43,45% dương) | Devign AP | ReVeal AUROC (`N=2.273`, 9,24% dương) | ReVeal AP | Độ dịch logit theo nhãn hiển thị $\Delta z = \mathbb{E}[z \mid \text{shown}=1] - \mathbb{E}[z \mid \text{shown}=0]$ |
|---|---|---:|---:|---:|---:|---|
| `B0` | Chỉ mã nguồn mục tiêu (không CPG, không demo) | 0,5346 | 0,4743 | 0,5644 | 0,1138 | — |
| `B1` | Mã nguồn + CPG prefix (40 đỉnh / 80 cạnh) | 0,5318 | 0,4632 | 0,5879 | 0,1178 | — |
| `1-NN Donor Label` | Chỉ dùng nhãn thật của `demo_ids[0]` (0 giờ GPU) | 0,5637 | 0,4709 | 0,5305 | 0,1007 | — |
| `B2` | GRACE đầy đủ (CPG + 1-shot demo có mã và nhãn thật) | 0,5256 | 0,4501 | 0,5544 | 0,1050 | Devign: `+1,174 - (+3,198) = -2,024`; ReVeal: `-0,650 - (-1,040) = +0,390` |
| `B2-nocpg` | Bỏ CPG, giữ nguyên 1-shot demo cuối prompt | 0,5444 | 0,4631 | 0,5443 | 0,1072 | — |
| `B2-labelonly` | Bỏ thân mã demo, chỉ giữ dòng thông báo nhãn | 0,5474 | 0,4736 | 0,5798 | 0,1160 | Devign: `+0,724 - (-2,107) = +2,831`; ReVeal: `-0,779 - (-5,181) = +4,402` |
| `B2-nolabel` | Giữ thân mã demo, ẩn nhãn | 0,5247 | 0,4547 | 0,5547 | 0,1042 | — |
| `B2-flip` | Đảo ngược nhãn hiển thị của demo ở B2 | 0,5137 | 0,4433 | 0,5256 | 0,0946 | Devign: `+0,843 - (+3,773) = -2,931`; ReVeal: `-1,870 - (+1,099) = -2,969` |
| `B3` | Cặp đối lập thô B3v1 (chưa lọc sạch theo chuẩn CAR-RAG) | 0,5304 | 0,4639 | 0,5419 | 0,1010 | — |

Trong bảng trên, $z = \text{logprob}_1 - \text{logprob}_0$ là log-odds thô trước sigmoid tại vị trí trả lời.

### 2.2. Bốn cơ chế thất bại được chẩn đoán của GRACE gốc

1. **Hiện tượng Đảo dấu nhãn (*Anti-copying Effect*) ở cuối prompt:**
   - Trong `GRACE/shared/diagnostic_kit/src/grace_diag/probes.py` (dòng 313–318), thứ tự các khối là `ROLE -> target_code -> QUESTION -> graph -> demo -> Answer (0 or 1):`.
   - Khi chỉ có thông báo nhãn (`B2-labelonly`), mô hình thuận chiều sao chép nhãn ($\Delta z = +2{,}831$ trên Devign và $+4{,}402$ trên ReVeal). Tuy nhiên, ngay khi chèn thêm thân mã C/C++ của hàm donor sát ngay trước câu hỏi chốt `Answer (0 or 1):` (`B2` và `B2-flip`), mô hình chuyển sang phản ứng đối chiếu tương phản ngầm định: thấy ví dụ gần cuối có mã nguồn khác hàm mục tiêu kèm nhãn `Non-vulnerable (0)`, mô hình đẩy mạnh log-odds của hàm mục tiêu về phía `Vulnerable (1)` (trên Devign `B2`, trung bình logit khi `shown=0` vọt lên `+3,198` so với `+1,174` khi `shown=1`, tức $\Delta z = -2{,}024$; trên `B2-flip`, cả hai bộ dữ liệu đều đảo dấu mạnh `-2,931` và `-2,969`).
   - Phép khử lệch tuyến tính hậu nghiệm trên `B2` (như lấy trung bình đối xứng $\frac{1}{2}(z_{\text{B2}} + z_{\text{B2-flip}})$ hoặc trừ trung bình nhóm theo nhãn donor) chỉ giúp khôi phục AUROC về ngang mức `B0` (`~0,5346` trên Devign, `~0,5536` trên ReVeal). Điều đó cho thấy thân mã thô của donor đặt sai vị trí làm nhiễu sự chú ý của mô hình thay vì truyền tri thức cơ chế lỗ hổng.

2. **Nhiễu từ đồ thị CPG văn bản hóa & suy giảm chú ý giữa ngữ cảnh dài (*Lost-in-the-Middle*):**
   - Khối danh sách đỉnh và cạnh CPG phẳng tiêu tốn khoảng 350–400 token và đẩy thời gian suy luận trên `2 x T4` tăng từ `1,75s` (Devign) / `1,36s` (ReVeal) ở `B0` lên `2,69s`+ ở `B2`, nhưng lại làm `B2` kém hơn `B0` về cả AUROC lẫn AP trên cả hai bộ dữ liệu; khi loại bỏ CPG trên Devign (`B2-nocpg`), AUROC tăng từ `0,5256` lên `0,5444`.

3. **Lệch mục tiêu truy xuất (*Lexical/Project Homophily* thay cho cơ chế lỗ hổng):**
   - Thuật toán truy xuất của GRACE (`CodeT5 whitening + 0,7 Jaccard + 0,3 AST` trong `GRACE/shared/retrieval_engine.py`) tìm kiếm sự giống nhau về tên biến, tên cấu trúc dự án và khung hàm bề mặt, thay vì tìm quy tắc an toàn bị thiếu (ví dụ thiếu kiểm tra tràn số trước khi cấp phát bộ nhớ, lệch cận `<=` so với `<`, dùng con trỏ sau khi giải phóng).

4. **Nhiễu chất lượng dữ liệu nghiêm trọng trong nguồn cặp lỗi–vá tự động (`B3v2`):**
   - Kiểm định toàn bộ 100% cặp trên ReVeal tại Bước 1a cho thấy 39,7% số cặp trong `GRACE/B3v2/evidence/pairs/accepted_reveal.jsonl` (94/237 cặp) là nhiễu không thể dùng để chưng cất tri thức (31 cặp `#line` trùng mã 100%, hàm unit test, trích xuất đa hàm lỗi `##`, refactor phi bảo mật, đảo chiều bảo mật). Tương tự, 91 cặp trong `GRACE/B3v2/evidence/pairs/accepted_devign.jsonl` được duyệt bằng `review_sim.py` và vẫn còn lẫn các commit đổi API/codec phi bảo mật (như `devign_722_17668`, `devign_269_2433`).

### 2.3. Kiến trúc ba trụ cột của Calibrated Abstract-Rule RAG (CAR-RAG)

#### Trụ cột 1: Kho Thẻ Quy tắc An ninh Trừu tượng Tách biệt (`Rule Banks`) & Bố cục Prompt `Context-First`
- Chưng cất ngoại tuyến hai kho thẻ độc lập: `devign_rule_bank.json` (từ tập cặp sạch Devign `train`) và `reveal_rule_bank.json` (từ tập cặp sạch ReVeal `train`), mỗi kho khoảng 30–50 thẻ quy tắc con bao phủ các nhóm CWE hiện diện (chuẩn hóa theo đúng 14 nhóm `CATEGORY_TO_CWE`).
- Mỗi thẻ dài gọn trong khoảng 90–140 token (tối đa `< 180` token), **tuyệt đối ẩn danh dự án và không chứa định danh đặc thù dự án** (không có tên hàm gốc, không có struct/API riêng như `AVCodecContext`, `tvbuff_t`, `SplFileObject`), gồm các trường:
  - `rule_id`, `dataset`, `vuln_category`, `cwe_id`, `pattern_title`
  - `risk_trigger`: dấu hiệu thao tác nguy hiểm cần rà soát trong hàm mục tiêu
  - `vulnerable_condition`: điều kiện cụ thể dẫn tới lỗ hổng (ứng với nhãn `1`)
  - `safe_guard`: điều kiện kiểm tra/bảo vệ cần có để hàm an toàn (ứng với nhãn `0`)
  - `abstract_diff`: 2–4 dòng mã C giả/ẩn danh đối chiếu trực diện `Vulnerable pattern` và `Safe guard` (chỉ bật ở cấu hình `P2-rule-diff` và đối chứng `P3-rule-rand`, `P4-rule-flip`)
  - `structural_triggers`: danh sách mẫu tín hiệu cấu trúc C/C++ kèm trọng số cho bộ truy xuất CPU
  - `source_pair_ids`: danh sách `pair_id` thuộc tập sạch `train` làm bằng chứng truy xuất nguyên bản.
- **Thứ tự Prompt `Context-First` (không có CPG văn bản thô):**
  ```text
  [ROLE]
  You are now an excellent programmer. You are conducting a function vulnerability detection task for C/C++ language.

  [REFERENCE_BLOCK]  (đặt TRƯỚC mã mục tiêu; bỏ qua nếu bộ truy xuất trả về abstain)
  Security Check Rule (<cwe_id> - <pattern_title>):
  - Risk trigger: <risk_trigger>
  - Vulnerable (1) if: <vulnerable_condition>
  - Non-vulnerable (0) if: <safe_guard>
  (Tùy chọn ở P2-rule-diff: Minimal Contrast (Before -> After): ...)

  [TARGET_CODE]
  Target C/C++ function to audit:
  <query_code trong ngân sách tối đa 3000 token>

  [QUESTION]
  In the above code snippet, check for potential security vulnerabilities and answer with a single digit: 1 if Vulnerable, 0 if Non-vulnerable.

  [ANSWER]
  Answer (0 or 1):
  ```

#### Trụ cột 2: Bộ Truy xuất Lai Hướng Cơ chế Rủi ro trên CPU kèm Ngưỡng Từ chối
Với hàm mục tiêu $x$ và mỗi thẻ quy tắc $c$ trong kho quy tắc $\mathcal{B}_d$ của cùng bộ dữ liệu $d$:
1. **Điểm khớp cơ chế cấu trúc $S_{\text{mech}}(x, c) \in [0, 1]$:** Trích xuất đặc trưng tĩnh nhẹ trên CPU từ mã nguồn C/C++ (và thống kê AST/CPG nếu cần), kiểm tra sự hiện diện của các thao tác rủi ro gắn với thẻ $c$ (ví dụ: biểu thức số học/dịch bit trong kích thước cấp phát, hàm sao chép/chuỗi không giới hạn, truy cập chỉ số mảng/vòng lặp biên `<=`, giải phóng bộ nhớ kèm tái sử dụng hoặc đường thoát thiếu giải phóng, chia/modulo thiếu kiểm tra khác 0, kiểm tra lỗi trả về âm/`NULL`, biến cục bộ hoặc trường struct chưa khởi tạo). Tính tỷ lệ trọng số trigger kích hoạt trên tổng trọng số trigger của thẻ $c$.
2. **Điểm tương đồng ngữ nghĩa nguyên mẫu $S_{\text{sem}}(x, c) \in [0, 1]$:** Tính cosine similarity giữa vector CodeT5 đã chuẩn hóa whitening của $x$ (phép chiếu whitening khớp duy nhất trên `train` từ `embedding_cache/`) với vector nguyên mẫu của thẻ $c$ (suy ra từ các `vulnerable_id` trong `source_pair_ids` của thẻ $c$).
3. **Tổng hợp điểm & Từ chối truy xuất (`Abstention`):**
   $$S(x, c) = \alpha \, S_{\text{mech}}(x, c) + (1 - \alpha) \, S_{\text{sem}}(x, c), \qquad c^*(x) = \arg\max_{c \in \mathcal{B}_d} S(x, c)$$
   Mặc định $\alpha = 0{,}60$ (ưu tiên cơ chế lỗi). Nếu $S_{\text{mech}}(x, c^*(x)) = 0$ hoặc $S(x, c^*(x)) < \tau_{\text{match}}$, bộ truy xuất trả về `abstain` (giữ prompt cơ sở không chèn thẻ sai lệch).

#### Trụ cột 3: Hiệu chuẩn Độ lệch Ngữ cảnh bằng Hàm Trung tính (*Null-Prompt Contextual Calibration*)
- Dựa trên *Contextual Calibration* (`Zhao et al., ICML 2021`), bản thân việc đặt một thẻ quy tắc $c$ vào prompt có thể làm dịch mức cơ sở log-odds $z = \text{logprob}_1 - \text{logprob}_0$ ngay cả khi hàm mục tiêu hoàn toàn vô hại.
- Định nghĩa $M = 3$ hàm C trung tính cố định $\{u_0, u_1, u_2\}$ (các hàm ngắn thuần số học/hằng số/gán biến giá trị hợp lệ, không con trỏ, không mảng, không cấp phát động).
- Đính kèm trực tiếp các dòng hiệu chuẩn `null:<dataset>:<rule_id>:u0`, `u1`, `u2` và dòng nền không thẻ `null:<dataset>:none:u0..u2` vào cùng `prompts.jsonl` của gói chạy Kaggle để đo trực tiếp độ lệch trong đúng phiên GPU đó mà không làm thay đổi mã `kaggle_run.py`:
  $$b(c) = \frac{1}{M} \sum_{m=0}^{M-1} \bigl(z(u_m, c) - z_0(u_m)\bigr)$$
  $$z_{\text{cal}}(x, c) = z(x, c) - \lambda \, b(c), \qquad s_{\text{cal}}(x, c) = \frac{1}{1 + \exp(-z_{\text{cal}}(x, c))}$$
  Trong đó $\lambda = 1{,}0$ là hiệu chuẩn chuẩn không cần huấn luyện tham số trên `validation` (có thể đối chiếu thêm $\lambda \in \{0{,}0; 0{,}5; 1{,}0\}$ khi phân tích ablation ngoại tuyến mà không tốn thêm giây GPU nào). Với mẫu `abstain`, $b(\text{none}) = 0$.

---

## 3. Tài nguyên, Dữ liệu và Mã nguồn Tái sử dụng trong Repository

Tất cả đường dẫn dưới đây tính từ thư mục gốc repository `Graduation-Project/`:

| Nhóm tài nguyên | Đường dẫn cụ thể | Quy mô / Nội dung đã xác minh | Vai trò tái sử dụng |
|---|---|---|---|
| Nhãn & Tập đóng băng | `GRACE/output/research_freeze_20261101/freeze_manifest.json`, `{devign,reveal}/{train,validation,test}_{raw,manifest}.jsonl` | Devign: `val=2.732`, `test=2.732`; ReVeal: `val=2.273`, `test=2.274` | Nguồn ID, mã nguồn thô và kiểm tra 0% rò rỉ `val`/`test` |
| Bảng nhãn & cụm Bootstrap | `GRACE/output/frozen_inputs/inputs.parquet` | Cột `id`, `dataset`, `split`, `target_label`, `group_id` (`commit` cho Devign, `file` cho ReVeal) | Lấy mẫu Pilot phân tầng theo cụm & paired group-bootstrap 5.000 lần |
| Kho donor Train | `GRACE/output/local_full/donor_bank/devign_new_bank.jsonl`, `reveal_new_bank.jsonl` | Devign: `21.691` hàm (`9.933` dương, `11.758` âm); ReVeal: `17.636` hàm (`1.522` dương, `16.114` âm) | Nguồn donor cho `P0-df`, kiểm tra provenance và trích xuất hàm gốc |
| Ứng viên vá commit Devign | `GRACE/output/b3v2/recovery/devign_patched_candidates.jsonl` | `9.933` bản ghi, gồm **`7.061`** `PAIR_EXTRACTED_REVIEW_REQUIRED` kèm `commit_subject`, `source_code`, `patched_code`, `patch_hunks` | Nguồn mở rộng tập cặp sạch Devign ở Bước 1b |
| Cặp Devign cũ (B3v2) | `GRACE/output/b3v2/pairs/devign_pairs.jsonl` (`219`), `GRACE/B3v2/evidence/pairs/accepted_devign.jsonl` (`91`) | 219 cặp trích xuất và 91 cặp duyệt giả lập cũ | Đưa vào kiểm định lại toàn bộ và đối soát 100% ở Bước 1b |
| Tập sạch ReVeal (Bước 1a) | `GRACE_CalibratedRAG/reveal_pair_cleaning/output/clean_reveal_pairs.jsonl` | **`162`** cặp sạch qua Zero-Defect Gate trên 14 nhóm CWE | Nguồn chưng cất duy nhất cho `reveal_rule_bank.json` |
| Vector CodeT5 sẵn có | `GRACE/output/local_full/{devign,reveal}/embedding_cache/{train,validation,test}/{vectors.npy,manifest.json}` | `Salesforce/codet5-base@02cd2d31...`, `masked_mean`, 768 chiều | Tính truy xuất ngữ nghĩa nguyên mẫu trên CPU (0 GPU) và đối chứng k-NN |
| CPG Joern sẵn có | `GRACE/output/local_full/cpg_recovered_joern_final_20261031/{devign,reveal}/cpg/{train,validation,test}.jsonl` | CPG đã khôi phục cho mọi split | Tham khảo đặc trưng cấu trúc tĩnh (nếu cần), không đưa raw CPG vào prompt |
| Kết quả lịch sử GRACE | `GRACE/history/{devign,reveal}/validation/{B0,B1,B2,B2-flip,B2-labelonly,B2-nolabel,B2-rand,B3}/42/records.jsonl` và `GRACE/B2s/B2-nocpg/validation_outputs/...` | Đầy đủ bản ghi logprob và `demo_ids[0]` của toàn bộ tập `validation` | Chẩn đoán RQ2/RQ4 (Bước 2) và tái sử dụng chính xác `demo_ids[0]` cho `P0-df` |
| Bộ tính thống kê Bootstrap | `GRACE/benchmarking/compute_arm_deltas.py`, `GRACE/benchmarking/compute_constant_nocpg.py` | Hàm `group_draws` (5.000 draws, seed `20261117`) | Chuẩn tính khoảng tin cậy 95% trên `diagnostics_rq2_rq4` và `evaluate_pilot.py` |
| Khung đóng gói & Runtime Kaggle | `GRACE/shared/kaggle_workflow/{inference_runtime_lock.json, grace_runtime_contract.py, b3_native_runtime.py, kaggle_run.py, kaggle_setup.py, workflow_io.py}`, `GRACE/B3s/B3/notebooks/02_validation.ipynb` | Khung chấm điểm khóa SHA-256 và tự động cài `llama-cpp-python` CUDA | Tái sử dụng nguyên trạng để dựng 5 bundle Pilot |
| Bộ đếm token & Mẫu điều phối | `GRACE/shared/diagnostic_kit/src/grace_diag/{token_budget.py, probes.py}`, `GRACE/B3v2/{build_bundle_v2.py, kaggle_ops.py}` | `TokenCounter` offline (`approx=False`), hàm sửa `diskcache` trong `staged_kaggle_setup()` | Kiểm tra ngân sách token `< 8192 - 64` và tự động đẩy dataset/kernel lên Kaggle |

### Cấu hình 4 tài khoản Kaggle và môi trường chạy cục bộ đã xác minh
- **Python cục bộ (Windows):** `C:\Users\yungn\AppData\Local\Programs\Python\Python311\python.exe` (tránh gọi `python3.exe` trỏ tới WindowsApps stub).
- **4 tài khoản Kaggle hợp lệ** (mỗi tài khoản truy cập được `quangdung1111/qwen3coder30b-prepare-notebook`, chạy tối đa **2 phiên GPU batch đồng thời** với `--accelerator NvidiaTeslaT4`):
  1. `quang`: profile mặc định `C:/Users/yungn/.kaggle` — owner `quangdung1111`
  2. `duchuy`: profile `C:/Users/yungn/.kaggle-duchuy/profile` — owner `duchuynguyen1802`
  3. `huuhieu`: profile `C:/Users/yungn/.kaggle-huuhieu3333/profile` — owner `huuhieu3333`
  4. `tomandjerry`: profile `C:/Users/yungn/.kaggle-tomandjerry223/profile` — owner `tomandjerry223`
- **Lưu ý chuyển tài khoản CLI:** `kaggle` CLI bỏ qua `KAGGLE_CONFIG_DIR`; bắt buộc gán đồng thời hai biến môi trường `HOME` và `USERPROFILE` trỏ vào đường dẫn thư mục profile của tài khoản cần dùng (như mẫu trong `GRACE/B3v2/kaggle_ops.py`).

---

## 4. Tiến độ Hiện tại & Lộ trình Thực thi Chi tiết

### 4.1. Đã hoàn thành: Bước 1a — Làm sạch tập cặp lỗi–vá ReVeal (`reveal_pair_cleaning/`)
- **Trạng thái:** Đã hoàn tất 100% và vượt qua Zero-Defect Gate (`invariants_passed = true` trong [cleaning_stats.json](reveal_pair_cleaning/output/cleaning_stats.json)).
- **Tóm tắt phễu lọc:** `1.522` hàm dương `train` trong `reveal_new_bank.jsonl` -> Giai đoạn 1 loại `741` (435 không có đối ứng $\ge 0{,}85$, 141 vượt ngưỡng sửa, 101 hàm test, 31 khác tên hàm, 31 cặp `#line` trùng hệt sau chuẩn hóa, 1 cặp `#if 0`, 1 trùng `patched_id`), giữ `781` ứng viên -> Giai đoạn 2 kiểm định ngữ nghĩa 100% từng diff thu được `174 keep/high`, `85 borderline`, `522 reject` -> Giai đoạn 3 kiểm định đối kháng loại thêm `10` lỗi ẩn (6 bản trích xuất đa hàm `mode` của OpenSSL chứa `##`, 1 `SplFileObject` trùng `reveal_clean_12602_6918`, 3 ca `rfc822_parser_deinit` dương tính giả), chuyển `2` ca thiếu ngữ cảnh sang `borderline` và chuẩn hóa nhãn `1` ca.
- **Đầu ra cuối cùng:** `162` cặp sạch trong [clean_reveal_pairs.jsonl](reveal_pair_cleaning/output/clean_reveal_pairs.jsonl) (`106` giữ từ 237 cặp `accepted_reveal.jsonl` + `56` cặp bản vá thật mới khôi phục), trải đều trên 14 nhóm CWE. Xem chi tiết tại [CLEANING_REPORT.md](reveal_pair_cleaning/CLEANING_REPORT.md).
- **Lệnh tái tạo Bước 1a:**
  ```powershell
  C:\Users\yungn\AppData\Local\Programs\Python\Python311\python.exe GRACE_CalibratedRAG/reveal_pair_cleaning/scripts/step1_extract_candidates.py
  C:\Users\yungn\AppData\Local\Programs\Python\Python311\python.exe GRACE_CalibratedRAG/reveal_pair_cleaning/scripts/step3_verify_clean_pool.py
  ```

### 4.2. Các bước đang ở trạng thái sẵn sàng triển khai (chưa ghi tệp)
Toàn bộ tiền điều kiện kỹ thuật cho các bước tiếp theo đã được khảo sát và kiểm chứng trước trên máy cục bộ:
- Tokenizer Qwen3-Coder (`Qwen/Qwen3-Coder-30B-A3B-Instruct@b2cff646eb4bb1d68355c01b18ae02e7cf42d120`) đã có sẵn trong cache HuggingFace cục bộ (`approx = False`, có `chat_template`), hoạt động ngoại tuyến với `HF_HUB_OFFLINE=1`.
- Khảo sát trước tập `7.061` cặp trong `devign_patched_candidates.jsonl` phát hiện **65** cặp có mã chuẩn hóa token trùng với tập `validation` hoặc `test` của Devign (bắt buộc loại bỏ triệt để ở Bước 1b để bảo đảm 0% rò rỉ); cả 219 cặp trong `devign_pairs.jsonl` có 0 mẫu trùng `val/test`; phần còn lại có hơn `1.240` ứng viên commit bảo mật chặt (`sim >= 0,85`, `1 <= n_edits <= 6`, có từ khóa bảo mật trong tiêu đề commit).
- Tốc độ thực tế đo từ các lần chạy Kaggle `2 x T4` cho thấy prompt không CPG (~500–950 token) xử lý mất khoảng `1,8s – 2,5s / mẫu`. Do đó một phiên Pilot gồm `~500 Devign + ~500 ReVeal + ~150–250 dòng null calibration` chạy hoàn tất trong khoảng **45–55 phút** trên 1 phiên GPU Kaggle.

### 4.3. Kế hoạch chi tiết các bước cần làm tiếp (Bước 1b đến Bước 6)

#### Bước 1b — Mở rộng và làm sạch tập cặp lỗi–vá Devign (`GRACE_CalibratedRAG/devign_pair_cleaning/`)
1. Viết `scripts/step1_extract_candidates.py`:
   - Hợp nhất toàn bộ `219` cặp từ `GRACE/output/b3v2/pairs/devign_pairs.jsonl` cùng tập ứng viên mở rộng từ `7.061` bản ghi `PAIR_EXTRACTED_REVIEW_REQUIRED` trong `GRACE/output/b3v2/recovery/devign_patched_candidates.jsonl`.
   - Áp dụng bộ lọc cứng Giai đoạn 1:
     - Loại bỏ tuyệt đối mọi ứng viên mà `source_code` hoặc `patched_code` trùng khớp (thô hoặc chuẩn hóa token giống `tokenize_clean`) với bất kỳ hàm nào trong `validation_raw.jsonl` hoặc `test_raw.jsonl` của Devign.
     - Bảo đảm trích xuất đơn hàm hoàn chỉnh: cân bằng ngoặc `{}`, kết thúc bằng `}`, không chứa macro `##`, không chứa `#include`, không phải hàm unit test (`checkasm`, `qtest`, `TEST_F`, `DEFINE_TEST`, ...).
     - Với nhóm mở rộng từ `7.061` cặp: lọc `0,88 <= cleaned_token_sim < 1,0`, `1 <= n_edits <= 4`, `commit_subject` mang tín hiệu vá lỗi bảo mật rõ ràng (không phải commit refactor/deprecate/format/cosmetic), giới hạn tối đa `2` hàm trên mỗi `commit_id`, chọn thêm khoảng `300–400` ứng viên chất lượng cao nhất để cùng `219` cặp cũ tạo thành danh sách Giai đoạn 1 tinh gọn.
   - Xuất `output/stage1_candidates.jsonl`, `output/stage1_structural_audit.jsonl`, và chia batch vào `output/review_batches/`.
2. Thực hiện Giai đoạn 2 (kiểm định ngữ nghĩa 100% diff từng ứng viên) và Giai đoạn 3 (`output/stage2_verdicts.jsonl`, `output/adversarial_overrides.json`, `scripts/step3_verify_clean_pool.py`):
   - Áp dụng đúng rubric 5 tiêu chí và bảng `CATEGORY_TO_CWE` 14 nhóm chuẩn như `reveal_pair_cleaning/scripts/step3_verify_clean_pool.py`.
   - Đối soát đủ 100% cả `91` cặp trong `GRACE/B3v2/evidence/pairs/accepted_devign.jsonl` (và toàn bộ `219` cặp trong `devign_pairs.jsonl`).
   - Lưu ý kiểm định provenance cho cặp mở rộng: `vulnerable_id` bắt buộc mang tiền tố `devign:train:`, tồn tại trong `devign_new_bank.jsonl` với `target == 1` và khớp SHA-256 nguyên bản; `patched_code` khớp `patched_code_sha256` từ `devign_patched_candidates.jsonl` (hoặc `devign_new_bank.jsonl` nếu có trong bank) và đạt 0% trùng lặp `val`/`test`.
   - Chạy kiểm tra bất biến tự động đạt `invariants_passed = true`; xuất `output/clean_devign_pairs.jsonl`, `output/borderline_devign_pairs.jsonl`, `output/rejected_devign_pairs.jsonl`, `output/cleaning_stats.json`, và `CLEANING_REPORT.md`.

#### Bước 2 — Chẩn đoán mở rộng RQ2/RQ4 trên `validation` (`GRACE_CalibratedRAG/diagnostics_rq2_rq4/`)
1. Viết `scripts/run_rq2_rq4_diagnostics.py` (chỉ đọc split `validation` và `embedding_cache`, tuyệt đối không động tới `test`, 0 giờ GPU):
   - Tính $\Delta z$ (độ dịch logit theo nhãn hiển thị của demo) và tỷ lệ đảo dự đoán kèm khoảng tin cậy 95% paired group-bootstrap (`5.000` draws theo `group_id` từ `inputs.parquet`) cho `B2`, `B2-flip`, `B2-labelonly`, `B2-nolabel`, `B2-nocpg`, `B2-rand`.
   - Tính mốc `k-NN` truy xuất thuần không dùng LLM với $k \in \{1, 3, 5, 10, 20\}$ (cosine trên vector CodeT5 đã whitening trên `train`, và thang lai `0.7 Jaccard + 0.3 AST`).
   - Tính mốc khử lệch tuyến tính hậu nghiệm trên `B2` (`SymAvg` và chuẩn hóa theo nhóm nhãn donor) để ghi nhận mức trần `~B0` khi không sửa cấu trúc tri thức RAG.
2. Xuất `output/rq2_rq4_validation_diagnostics.json` và `DIAGNOSTICS_REPORT.md`.

#### Bước 3 — Chưng cất Kho Thẻ Quy tắc Tách biệt & Bộ Truy xuất CPU (`GRACE_CalibratedRAG/rule_rag/`)
1. Viết `scripts/build_rule_banks.py`:
   - Chưng cất tách biệt `output/devign_rule_bank.json` (chỉ từ `clean_devign_pairs.jsonl`, khoảng 30–50 thẻ quy tắc con) và `output/reveal_rule_bank.json` (chỉ từ `clean_reveal_pairs.jsonl`, khoảng 30–50 thẻ quy tắc con).
   - Kiểm tra tự động tính sạch của thẻ: mỗi thẻ có đủ trường bắt buộc, độ dài `< 180` token, không chứa tên hàm gốc hoặc định danh đặc thù dự án, mọi `source_pair_ids` đều thuộc tập sạch `train` của đúng bộ dữ liệu đó.
2. Viết `retriever.py` và `scripts/verify_retriever_loo.py`:
   - Cài đặt bộ truy xuất lai trên CPU $S(x, c) = \alpha S_{\text{mech}}(x, c) + (1 - \alpha) S_{\text{sem}}(x, c)$ kèm quy tắc `abstain` khi $S_{\text{mech}} = 0$ hoặc $S < \tau_{\text{match}}$.
   - Chạy kiểm định Leave-One-Out (LOO) trên tập `before_code` của `clean_devign_pairs.jsonl` và `clean_reveal_pairs.jsonl` (loại trừ tạm thời cặp đang đánh giá khi tính tâm nguyên mẫu CodeT5) để xác minh Top-1 / Top-3 CWE Recall và hiệu quả của ngưỡng từ chối trước khi xuất prompt. Lưu kết quả vào `output/retriever_loo_metrics.json`.

#### Bước 4 — Thiết kế Pilot Validation, Kết xuất Prompt & Đóng gói 5 Bundle Kaggle (`GRACE_CalibratedRAG/pilot/`)
1. `scripts/build_pilot_split.py`:
   - Lấy mẫu phân tầng theo cụm (`group_id` từ `inputs.parquet`, `seed = 20261206`) khoảng **500 mẫu Devign validation** và **500 mẫu ReVeal validation**, bảo toàn tỷ lệ nhãn dương và phân phối độ dài token mã nguồn của toàn tập validation.
   - Lưu danh sách ID vào `output/pilot_manifest.json` và tính sẵn chỉ số của các baseline lịch sử (`B0`, `B1`, `B2`, `B2-nocpg`, `B2-labelonly`, `B2-flip`, `B3`) trên đúng tập ID Pilot này vào `output/pilot_frozen_baselines.json`.
2. `scripts/render_pilot_prompts.py`:
   - Kết xuất prompt vào `GRACE_CalibratedRAG/pilot/prompts/<arm>/<dataset>/pilot/prompts.jsonl` (đồng thời kiểm tra mọi prompt đạt `counter.count_chat(prompt) + 64 <= 8192` với tokenizer khóa cứng và **tuyệt đối không có trường `'label'`** trong bất kỳ dòng JSONL nào) cho 5 cấu hình Pilot:
     - `P0-df`: Demo-First 1-shot không CPG (dùng đúng `demo_ids[0]` và nhãn thật của `B2`/`B2-nocpg` trên các mẫu Pilot, đảo khối ví dụ lên trước hàm mục tiêu).
     - `P1-rule`: Context-First với Thẻ Quy tắc Trừu tượng (chỉ văn bản quy tắc: Trigger + Vulnerable condition + Safe guard) + các dòng hiệu chuẩn `null:<dataset>:<rule_id>:u0..u2` và `null:<dataset>:none:u0..u2`.
     - `P2-rule-diff`: Context-First với Thẻ Quy tắc Trừu tượng + `abstract_diff` tối giản (2–4 dòng đối chiếu mã C ẩn danh) + các dòng hiệu chuẩn `null`.
     - `P3-rule-rand`: Đối chứng gán thẻ ngẫu nhiên xác định theo hạt giống (`stable_seed(target_id, 42)`) cùng định dạng thẻ của `P2-rule-diff` từ cùng kho quy tắc bộ dữ liệu + các dòng hiệu chuẩn `null`.
     - `P4-rule-flip`: Phép thử đảo chiều điều kiện nhãn (`Vulnerable (1)` hoán đổi nội dung với `Non-vulnerable (0)`) trên cùng thẻ truy xuất của `P2-rule-diff` + các dòng hiệu chuẩn `null`.
3. `scripts/build_pilot_bundles.py`:
   - Đóng gói 5 bundle độc lập tại `GRACE_CalibratedRAG/pilot/kaggle/<arm>/` (`dataset/` + `kernel/` + `bundle_manifest.json`), mỗi bundle gộp **cả 2 tập `devign` và `reveal` ở split `'pilot'`** để chạy vừa khít 5 phiên GPU song song:
     - Sao chép nguyên bản SHA-256 4 tệp: `inference_runtime_lock.json`, `grace_runtime_contract.py`, `b3_native_runtime.py`, `kaggle_run.py` từ `GRACE/shared/kaggle_workflow/`.
     - Dùng `kaggle_setup.py` đã vá thêm 1 dòng cài `'diskcache', 'jinja2', 'typing-extensions'` giống `GRACE/B3v2/build_bundle_v2.py`.
     - Sinh `workflow_io.py` đóng gói đặt `DATASETS = ('devign', 'reveal')`, `SPLITS = ('pilot',)`, `ARMS = ('P0-df', 'P1-rule', 'P2-rule-diff', 'P3-rule-rand', 'P4-rule-flip')`, `PARENTS = {}`, và `COUNTS = {('devign', 'pilot'): <số dòng chính xác>, ('reveal', 'pilot'): <số dòng chính xác>}`.
     - Sinh notebook `02_pilot.ipynb` dựa theo `GRACE/B3s/B3/notebooks/02_validation.ipynb` với ô `bundle_config` gán `ARM`, `SPLIT = 'pilot'`, `BUNDLE_NAME`, và `EXPECTED_MANIFEST_SHA256`.
4. `scripts/evaluate_pilot.py`:
   - Chuẩn bị sẵn script đánh giá offline sau khi tải `records.jsonl` từ Kaggle: tự động tách dòng `null:*`, tính điểm chưa hiệu chuẩn ($\lambda = 0$) và đã hiệu chuẩn Null-Prompt ($\lambda = 1,0$ và $\lambda = 0,5$), xuất `AUROC`, `AP`, `MCC`, `F1` và độ dịch delta paired group-bootstrap so với `B0`, `B2`, `B2-nocpg`, `P0-df`, `P3-rule-rand`, cùng phân tích độ nhạy `P4-rule-flip`.

#### Bước 5 — Đẩy Bundle & Khởi chạy 5 Phiên GPU Song song trên Kaggle (`GRACE_CalibratedRAG/pilot/scripts/push_pilot_kaggle.py`)
1. Kiểm tra trạng thái 4 tài khoản `['quang', 'duchuy', 'huuhieu', 'tomandjerry']`, đếm kernel đang `RUNNING`/`QUEUED` để bảo đảm mỗi tài khoản giữ tối đa 2 phiên GPU. Phân bổ 5 arm vào 5 slot trống (gợi ý: `quang` -> `P0-df`, `P1-rule`; `duchuy` -> `P2-rule-diff`, `P3-rule-rand`; `huuhieu` -> `P4-rule-flip`; tự động dự phòng sang `tomandjerry` nếu tài khoản nào đang bận hoặc gặp lỗi xác thực).
2. Với từng arm và tài khoản được gán `<owner>`: build lại `dataset/` và `kernel/` đúng `<owner>`, đẩy dataset (`kaggle datasets create` hoặc `version`), chờ `kaggle datasets status` đạt `ready`, rồi đẩy notebook bằng `kaggle kernels push -p <kernel_dir> --accelerator NvidiaTeslaT4`.
3. Xác nhận trạng thái ban đầu qua `kaggle kernels status` ở `QUEUED` hoặc `RUNNING` (không `ERROR` tức thì), lưu toàn bộ thông tin vào `GRACE_CalibratedRAG/pilot/output/pilot_launch_manifest.json`.
4. **Quy tắc dừng bắt buộc:** Không chờ 45–55 phút để các phiên Kaggle chạy xong. Nếu không thể khởi tạo đủ cả 5 phiên vì lỗi access token hoặc giới hạn phiên GPU của bất kỳ tài khoản nào, **dừng ngay lập tức**, giữ nguyên toàn bộ 5 bundle/notebook đã build sẵn trên đĩa và liệt kê đầy đủ đường dẫn cục bộ của từng thư mục `dataset/` và `kernel/` để người dùng tự đẩy phần còn lại.

#### Bước 6 — Tiêu chí Go/No-Go sau Pilot để lên Full Validation & Full Test (Giai đoạn kế tiếp)
Sau khi 5 phiên Pilot hoàn tất trên Kaggle và chạy `evaluate_pilot.py`, chỉ chuyển lên toàn bộ tập `validation` (`2.732` Devign + `2.273` ReVeal) và sau đó khóa chạy đúng 1 lần trên `test` (`2.732` Devign + `2.274` ReVeal) nếu thỏa đồng thời các điều kiện:
1. Cấu hình đề xuất (`P1-rule` hoặc `P2-rule-diff` với Null-Prompt Calibration $\lambda = 1,0$) đạt mức cải thiện dương cả `AUROC` lẫn `AP` so với `B0`, `B2` và `B2-nocpg` trên tập Pilot.
2. Cấu hình thắng vượt qua đối chứng thẻ ngẫu nhiên `P3-rule-rand` (chứng minh hiệu quả đến từ truy xuất đúng cơ chế lỗi).
3. Độ lệch giữa các thẻ quy tắc giảm rõ rệt sau hiệu chuẩn Null-Prompt và `P4-rule-flip` không tái diễn hiện tượng đảo dấu nhãn cực đoan như `B2-flip`.

---

## 5. Tài liệu Tham khảo Học thuật & Nguồn Đối chiếu

### 5.1. Bài báo GRACE, CPG và Các Bộ dữ liệu Lỗ hổng Chuẩn
1. Lu, G., Ju, X., Chen, X., Pei, W., & Cai, Z. (2024). *GRACE: Empowering LLM-based software vulnerability detection with graph structure and in-context learning*. Journal of Systems and Software, 212, 112031.
2. Zhou, Y., Liu, S., Siow, J., Du, X., & Liu, Y. (2019). *Devign: Effective vulnerability identification by learning comprehensive program semantics via graph neural networks*. Advances in Neural Information Processing Systems (NeurIPS), 32.
3. Chakraborty, S., Krishna, R., Ding, Y., & Ray, B. (2022). *Deep learning based vulnerability detection: Are we there yet?*. IEEE Transactions on Software Engineering, 48(9), 3280–3296.
4. Yamaguchi, F., Golde, N., Arp, D., & Rieck, K. (2014). *Modeling and discovering vulnerabilities with code property graphs*. IEEE Symposium on Security and Privacy (S&P), 590–604.
5. Croft, R., Babar, M. A., & Kholoosi, M. M. (2023). *Data quality for software vulnerability datasets*. Proceedings of the 45th International Conference on Software Engineering (ICSE).

### 5.2. Biểu diễn Mã nguồn & Truy xuất Ví dụ Trong Ngữ cảnh (ICL)
6. Wang, Y., Wang, W., Joty, S., & Hoi, S. C. H. (2021). *CodeT5: Identifier-aware unified pre-trained encoder-decoder models for code understanding and generation*. EMNLP, 8696–8708.
7. Su, J., Cao, J., Liu, W., & Ou, Y. (2021). *Whitening sentence representations for better semantics and faster retrieval*. arXiv preprint arXiv:2103.15316.
8. Liu, J., Shen, D., Zhang, Y., Dolan, B., Carin, L., & Chen, W. (2022). *What makes good in-context examples for GPT-3?*. Proceedings of Deep Learning Inside Out (DeeLIO), 100–114.
9. Chia, Y. K., Chen, G., Tuan, L. A., Poria, S., & Bing, L. (2023). *Contrastive Chain-of-Thought Prompting*. arXiv preprint arXiv:2311.09277.
10. Mo, Y., Liu, J., Yang, J., Wang, Q., Zhang, S., Wang, J., & Li, Z. (2024). *C-ICL: Contrastive In-context Learning for Information Extraction*. Findings of EMNLP, 10099–10114.

### 5.3. Hiệu chuẩn Ngữ cảnh, Vị trí Ngữ cảnh & Cơ chế ICL của LLM (Nền tảng trực tiếp của CAR-RAG)
11. Zhao, T. Z., Wallace, E., Feng, S., Klein, D., & Singh, S. (2021). *Calibrate Before Use: Improving Few-Shot Performance of Language Models*. Proceedings of the 38th International Conference on Machine Learning (ICML), PMLR 139, 12697–12706.
12. Min, S., Lyu, X., Holtzman, A., Artetxe, M., Lewis, M., Hajishirzi, H., & Zettlemoyer, L. (2022). *Rethinking the role of demonstrations: What makes in-context learning work?*. EMNLP.
13. Wei, J., Wei, J., Tay, Y., Tran, D., Webson, A., Lu, Y., Chen, X., Liu, H., Huang, D., Zhou, D., & Ma, T. (2023). *Larger language models do in-context learning differently*. arXiv preprint arXiv:2303.03846.
14. Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. Transactions of the Association for Computational Linguistics (TACL), 12, 157–173.

### 5.4. Giới hạn của LLM trong Phát hiện Lỗ hổng & Chọn Ví dụ Few-Shot
15. Ullah, S., Han, M., Pujar, S., Pearce, H. A., Coskun, A. K., & Stringhini, G. (2024). *LLMs cannot reliably identify and reason about security vulnerabilities (Yet?): A comprehensive evaluation, framework, and benchmarks*. IEEE Symposium on Security and Privacy (S&P).
16. Steenhoek, B., Rahman, M. M., Roy, M. K., Alam, M. S., Tong, H., Das, S., Barr, E. T., & Le, W. (2024). *To Err is Machine: Vulnerability Detection Challenges LLM Reasoning*. arXiv preprint arXiv:2403.17218.
17. Risse, N., & Böhme, M. (2024). *Uncovering the limits of machine learning for automatic vulnerability detection*. 33rd USENIX Security Symposium, 4247–4264.
18. Ding, Y., Fu, Y., Ibrahim, O., Sitawarin, C., Chen, X., Alomair, B., Wagner, D., Ray, B., & Chen, Y. (2025). *Vulnerability detection with code language models: How far are we?*. ICSE.
19. Hannan, M. A., Ni, R., Zhang, C., Jia, L., Mangal, R., & Pasareanu, C. S. (2025). *On the Difficulty of Selecting Few-Shot Examples for Effective LLM-based Vulnerability Detection*. arXiv preprint arXiv:2510.27675.

---

## 9. Nhật ký triển khai CAR-RAG

Tiến độ được cập nhật ngay sau mỗi giai đoạn hoàn tất. Trạng thái `đang thực hiện` hoặc `chờ kiểm định` không được xem là đã nghiệm thu.

### Bước 1b — Làm sạch cặp Devign

- **Giai đoạn 1 hoàn tất:** đã thêm và chạy `devign_pair_cleaning/scripts/step1_extract_candidates.py`.
- Đầu vào gồm 219 cặp B3v2 và toàn bộ 7.061 bản ghi `PAIR_EXTRACTED_REVIEW_REQUIRED`.
- Đối chiếu mã nguồn thô và chuỗi token chuẩn hóa với mã validation/test (chỉ đọc trường mã nguồn, không dùng nhãn); loại 57 cặp bị trùng. Bộ lọc cấu trúc loại 41 trường hợp macro/trích xuất đa hàm và 94 hàm kiểm thử; một cặp trong 91 cặp `accepted_devign.jsonl` được xác định là hàm test và loại ở Giai đoạn 1. Còn 7.088 ứng viên trong `devign_pair_cleaning/output/stage1_candidates.jsonl`; 90/91 ID accepted được đưa vào Giai đoạn 2, còn ID bị loại được ghi trong audit cấu trúc.
- Báo cáo máy: `devign_pair_cleaning/output/stage1_summary.json`; chi tiết loại: `stage1_structural_audit.jsonl`.
- **Giai đoạn 2 đang thực hiện:** theo chỉ đạo người dùng, trợ lý tự phán quyết từng diff và đối chiếu commit gốc khi có nguồn. Đã rà 1.536/7.088 cặp; có 361 `keep`, 1.123 `reject`, 52 `borderline`, còn 5.552 cặp. Lô mới giữ 4 sửa lỗi tài nguyên/đầu vào: giải phóng temporary TCG trên 2 nhánh dịch mã, reset HEVC SEI để giải phóng A53 caption, và mở rộng phép nhân tọa độ SRT sang int64 để tránh signed overflow.
- Bộ kiểm tra `scripts/step2_audit_verdict_coverage.py` xác nhận `1.536/7.088` phán quyết, `5.552` còn lại, `361 keep`, `1.123 reject`, `52 borderline`, không có ID lạ và các bất biến nghiêm ngặt của cặp `keep` đạt. Nguồn tham chiếu lô này: [QEMU Alpha TCG temporary leak](https://github.com/qemu/qemu/commit/22d716c28e95e4640e2cd80553eb3f662db3fd50), [QEMU PPC TCG temporary leak](https://github.com/qemu/qemu/commit/c80d1df5083846396ab5120731a76a9d62900fda), [FFmpeg HEVC A53 caption leak](https://github.com/FFmpeg/FFmpeg/commit/964f07f68e1cc4e2d585615e2b1a1fade269afb0), [FFmpeg SRT signed overflow](https://github.com/FFmpeg/FFmpeg/commit/c11d3634b07b4aa71f75478aa1bcb63b0c22e030). Mô hình Qwen cục bộ chỉ có tokenizer và Ollama chưa có trọng số hoàn chỉnh; phần kiểm định hiện do trợ lý thực hiện trực tiếp theo lô, không thay bằng phân loại từ khóa.
- **Trạng thái bước 1b: hoàn tất.** Đã chốt phạm vi tại `1.536` cặp đã kiểm định ngữ nghĩa (`215` cặp B3v2 cũ + `1.321` cặp commit recovery), chạy kiểm định đối kháng + Zero-Defect Gate (`devign_pair_cleaning/scripts/step3_verify_clean_pool.py`, `invariants_passed = true`), thu được **`325` cặp sạch** phủ đủ `14/14` nhóm CWE trong `devign_pair_cleaning/output/clean_devign_pairs.jsonl` (`21` từ `accepted_devign.jsonl`, `13` từ phần còn lại của `devign_pairs.jsonl`, `291` khôi phục mới từ commit). Chi tiết tại [devign_pair_cleaning/CLEANING_REPORT.md](devign_pair_cleaning/CLEANING_REPORT.md).

### Bước 2 — Chẩn đoán mở rộng RQ2/RQ4 trên `validation`
- **Trạng thái: hoàn tất.** Đã chạy `diagnostics_rq2_rq4/scripts/run_rq2_rq4_diagnostics.py`, kết quả lưu tại `diagnostics_rq2_rq4/output/rq2_rq4_validation_diagnostics.json` và [diagnostics_rq2_rq4/DIAGNOSTICS_REPORT.md](diagnostics_rq2_rq4/DIAGNOSTICS_REPORT.md).

### Bước 3 — Kho thẻ quy tắc tách biệt & Bộ truy xuất CPU
- **Trạng thái: hoàn tất.** Đã sinh `rule_rag/output/devign_rule_bank.json` (`16` thẻ từ `325` cặp sạch Devign) và `rule_rag/output/reveal_rule_bank.json` (`16` thẻ từ `162` cặp sạch ReVeal), kiểm định Leave-One-Out qua `rule_rag/scripts/verify_retriever_loo.py` (Top-1 CWE Recall `23,38%` trên Devign và `18,52%` trên ReVeal, gấp `2,3–2,7` lần ngẫu nhiên).

### Bước 4 & Bước 5 — Vòng Pilot Validation (500 Devign + 500 ReVeal)
- **Trạng thái: hoàn tất 5/5 phiên trên Kaggle.** Toàn bộ 5 phiên (`P0-df`, `P1-rule`, `P2-rule-diff`, `P3-rule-rand`, `P4-rule-flip`) đã chạy xong `COMPLETE`, tải về `pilot/results/` và đánh giá tại `pilot/output/pilot_evaluation_report.json` (báo cáo chi tiết: [pilot/PILOT_REPORT.md](pilot/PILOT_REPORT.md)).
- Kết quả tóm tắt AUROC Pilot:
  - `P0-df` (Demo-First, bỏ CPG): **Devign `0,5813`**, **ReVeal `0,6743`** (vượt `B2`: `0,5094` / `0,5613`; `B0`: `0,5072` / `0,6046`; `B2-nocpg`: `0,5477` / `0,5905`).
  - `P1-rule` (Null-Cal $\lambda=1{,}0$): Devign `0,4860`, ReVeal `0,6243`.
  - `P2-rule-diff` (Null-Cal $\lambda=1{,}0$): Devign `0,4806`, ReVeal `0,6295`.
  - `P3-rule-rand` (Null-Cal $\lambda=1{,}0$): Devign `0,4680`, ReVeal `0,5740`.
  - `P4-rule-flip` (Null-Cal $\lambda=1{,}0$): Devign `0,4873`, ReVeal `0,6288`.

### Bước 6 — Full Validation (`P0-df` & `P0-df-flip`) & Khóa ngưỡng Test
- **Trạng thái: hoàn tất Full Validation 4/4 phiên và đã khóa ngưỡng.** Kết quả tại `full_validation/output/full_val_evaluation.json` và [full_validation/FULL_VAL_REPORT.md](full_validation/FULL_VAL_REPORT.md):
  - Devign (`N = 2.732`): `P0-df` đạt `AUROC = 0,5892`, `AP = 0,4909`, `maxMCC = 0,1150` ($\tau^* = 0{,}01$), vượt `B2` (`0,5256`, `+0,0636`), `B0` (`0,5346`, `+0,0546`), `B2-nocpg` (`0,5444`, `+0,0448`); `P0-df-flip` giảm xuống `0,4765`.
  - ReVeal (`N = 2.273`): `P0-df` đạt `AUROC = 0,6153`, `AP = 0,1407`, `maxMCC = 0,1271` ($\tau^* = 0{,}25$), vượt `B2` (`0,5544`, `+0,0609`), `B0` (`0,5644`, `+0,0509`), `B2-nocpg` (`0,5443`, `+0,0710`); `P0-df-flip` giảm xuống `0,5691`.
  - Ngưỡng khóa cứng lưu tại `full_validation/output/thresholds_calrag.json` (`devign|P0-df|42 = 0,01`, `reveal|P0-df|42 = 0,25`, `P0-df-flip` kế thừa từ `P0-df`).

### Bước 7 — Full Test (`P0-df` & `P0-df-flip`)
- **Trạng thái: hoàn tất 4/4 phiên Test và đánh giá paired group-bootstrap 5.000 lần.** Báo cáo chi tiết tại [full_test/FULL_TEST_REPORT.md](full_test/FULL_TEST_REPORT.md) và `full_test/output/full_test_evaluation.json`:
  - **Devign Test (`N = 2.732`):** `P0-df` đạt `AUROC = 0,5714`, `AP = 0,5051`, `MCC = 0,1110`, `F1 = 0,5542` ($\tau^* = 0{,}01$), vượt có ý nghĩa thống kê về AUROC so với `B2` (`+0,0409`, `95% CI [+0,0079; +0,0778]`), `B0` (`+0,0309`), `B2-nocpg` (`+0,0383`), `B1` (`+0,0379`) và `B3` (`+0,0363`); `P0-df-flip` tụt xuống `0,4759`.
  - **ReVeal Test (`N = 2.274`):** `P0-df` đạt `AUROC = 0,6351`, `AP = 0,1594`, `MCC = 0,1407`, `F1 = 0,2377` ($\tau^* = 0{,}25$), vượt có ý nghĩa thống kê trên cả `AUROC`, `AP` và `MCC` so với `B2` (`+0,0689` AUROC, `+0,0373` AP, `+0,0763` MCC) và `B2-nocpg` (`+0,0691` AUROC, `+0,0327` AP, `+0,0916` MCC), đồng thời vượt `B0` (`+0,0611` AUROC, `+0,0334` AP), `B1` và `B3`; `P0-df-flip` tụt xuống `0,5819`.

### Bước 8 — Chuyển hướng nghiên cứu: Similarity-Gated Clean Contrastive Demo-First (`Clean-B3-df`)
- **Động cơ chuyển hướng:** Nhánh thẻ quy tắc trừu tượng (`P1-rule`, `P2-rule-diff`) thất bại trên Devign do độ chính xác truy xuất CWE Top-1 còn thấp (`23,38%`) và mất ngữ cảnh mã nguồn cụ thể; trong khi `P0-df` thắng rõ ràng nhưng chỉ là đảo vị trí 1-shot demo và bỏ CPG.
- **Trạng thái: đã hoàn tất vòng Pilot 3/3 phiên (`CB-df`, `CB-df-diff`, `CB-df-gated`) trong `clean_contrastive_df/`.** Toàn bộ kết quả đã được tải về `clean_contrastive_df/results/` và đánh giá tại `clean_contrastive_df/output/cb_pilot_evaluation.json` trên cùng tập Pilot `500` Devign + `500` ReVeal (`pilot_manifest.json`):
  - `CB-df` (cặp `before + after` sạch + `verified_fix_summary`, không gate): Devign `AUROC = 0,5319` (`AP = 0,4590`, `MCC = 0,0705`), ReVeal `AUROC = 0,5554` (`AP = 0,2030`, `MCC = 0,1576`).
  - `CB-df-diff` (`before + unified_diff + verified_fix_summary`, không gate): Devign `AUROC = 0,5174` (`AP = 0,4526`, `MCC = 0,0724`), ReVeal `AUROC = 0,5867` (`AP = 0,2369`, `MCC = 0,2014`).
  - **`CB-df-gated` (Similarity-Gated Clean Contrastive Demo-First, `cos >= 0,25` dùng `CB-df-diff`, ngược lại fallback `P0-df`; kích hoạt cặp sạch trên `209/500` Devign và `143/500` ReVeal):**
    - **Devign Pilot:** `AUROC = 0,5817`, `AP = 0,5018`, `MCC = 0,1771`, `F1 = 0,5248` (vượt `P0-df` trên cả 4 chỉ số: `0,5813` / `0,4990` / `0,1504` / `0,4951`, và vượt xa `B2`: `0,5094` / `0,4565` / `0,0337` / `0,5175`).
    - **ReVeal Pilot:** `AUROC = 0,7141`, `AP = 0,3260`, `MCC = 0,3238`, `F1 = 0,3929` (vượt trội `P0-df`: `0,6743` / `0,1819` / `0,2527` / `0,3288` và `B2`: `0,5613` / `0,1340` / `0,0944` / `0,2059`).
- **Bước kế tiếp dự kiến:** Đưa cấu hình **`CB-df-gated`** lên **Full Validation** (`2.732` Devign + `2.273` ReVeal) để khóa ngưỡng $\tau^*$ và chạy **Full Test** đối chứng trực tiếp với `P0-df` và `B2`.

### Bước 9 — Full Validation & Full Test cho `CB-df-gated` (`clean_contrastive_df/full_validation` & `full_test`)
- **Trạng thái: hoàn tất 2/2 phiên Full Validation và 2/2 phiên Full Test trên Kaggle**, đánh giá bằng `clean_contrastive_df/scripts/evaluate_cb_full_val.py` và `clean_contrastive_df/scripts/evaluate_cb_full_test.py` (5.000 lượt paired group-bootstrap, seed `20261117`).
- **Full Validation & khóa ngưỡng (`clean_contrastive_df/full_validation/output/cb_full_val_evaluation.json`, `thresholds_cb.json`):**
  - **Devign Val (`N = 2.732`, cổng mở `983` mẫu):** `CB-df-gated` đạt `AUROC = 0,5977` (`+0,0084` so với `P0-df`), `AP = 0,5060` (`+0,0152`), `val_max_mcc = 0,1352` (`+0,0201`), khóa ngưỡng $\tau^* = 0{,}04$.
  - **ReVeal Val (`N = 2.273`, cổng mở `543` mẫu):** `CB-df-gated` đạt `AUROC = 0,6379` (`+0,0225` so với `P0-df`), `AP = 0,1885` (`+0,0478`), `val_max_mcc = 0,1673` (`+0,0401`), khóa ngưỡng $\tau^* = 0{,}37$.
- **Full Test đối chứng (`clean_contrastive_df/full_test/output/cb_full_test_evaluation.json`):**
  - **Devign Test (`N = 2.732`, `1.255` mẫu dương, cổng mở `941` theo cosine / `910` mẫu khác `demo_ids` với `P0-df`):**
    - `CB-df-gated` đạt `AUROC = 0,5704`, `AP = 0,5207`, `MCC = 0,0860`, `F1 = 0,5178` ($\tau^* = 0{,}04$).
    - So với `B2`: vượt có ý nghĩa thống kê cả `AUROC` (`+0,0399`, `95% CI [+0,0104; +0,0707]`) và `AP` (`+0,0351`, `95% CI [+0,0054; +0,0642]`).
    - So với `P0-df` (`AUROC = 0,5714`, `AP = 0,5051`): `AUROC` tương đương (`-0,0011`, `95% CI [-0,0173; +0,0146]`), `AP` nhỉnh hơn (`+0,0156`, `95% CI [-0,0048; +0,0338]`).
  - **ReVeal Test (`N = 2.274`, `230` mẫu dương, cổng mở `538` theo cosine / `529` mẫu khác `demo_ids` với `P0-df`):**
    - `CB-df-gated` đạt `AUROC = 0,6611`, `AP = 0,1990`, `MCC = 0,1610`, `F1 = 0,2556` ($\tau^* = 0{,}37$).
    - **Vượt có ý nghĩa thống kê chính `P0-df`** về cả `AUROC` (`+0,0260`, `95% CI [+0,0052; +0,0482]`) lẫn `AP` (`+0,0396`, `95% CI [+0,0123; +0,0675]`).
    - **Vượt có ý nghĩa thống kê `B2` trên cả 4 chỉ số:** `AUROC` `+0,0950` (`[+0,0576; +0,1340]`), `AP` `+0,0769` (`[+0,0453; +0,1086]`), `MCC` `+0,0965` (`[+0,0367; +0,1578]`), `F1` `+0,0551` (`[+0,0087; +0,1003]`).
    - Trên nhóm cổng mở (`n = 529`, `54` mẫu dương), `AUROC` tăng từ `0,5390` (`P0-df`) lên `0,6729` (`CB-df-gated`) và `AP` tăng hơn gấp đôi từ `0,1448` lên `0,3133` (trong khi nhóm fallback `n = 1.745` giữ nguyên `AUROC` `0,6626` so với `0,6621`).















