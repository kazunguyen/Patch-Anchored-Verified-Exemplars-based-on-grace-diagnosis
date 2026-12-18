# Nhiệm vụ: đo đóng góp riêng của 3 độ nhạy với nhãn (LAVE-47 so với LAVE-44)

Repo: `D:\Graduation-Project` (trong WSL là `/mnt/d/Graduation-Project`), nhánh hiện tại `exp/calibrated-rule-rag`. Chạy Python trong WSL Ubuntu-24.04 bằng `~/venv-lave/bin/python`, từ thư mục gốc repo.

## Bối cảnh

- **LAVE-47** đã có sẵn: LAVE bỏ 102 tích tương tác, gồm 47 cột = 34 SRC-34 + 10 điểm LLM + 3 độ nhạy với nhãn.
  - Mã: `LAVE_Ablations/step1_score_no_interactions.py`.
  - Dự đoán đã khóa: `LAVE_Ablations/output/pen1/ABL_no_interaction_products/`.
- **LAVE-44** là mô hình cần dựng mới: LAVE-47 bỏ 3 độ nhạy với nhãn, còn 44 cột = 34 SRC-34 + 10 điểm LLM.
- **Bố cục 47 cột thô** (`LAVE/output/matrices/<ds>_<split>_lave_raw47.npz`):
  - cột 0–33: SRC-34;
  - cột 34–43: 10 điểm LLM `B0, B1, B1-full, B2, B2-flip, B2-labelonly, B2-nolabel, B3, mean_B1-shuf_42_43_44, mean_B2-rand_42_43_44`;
  - cột 44–46: 3 độ nhạy `B2_logodds, B2_minus_flip_logodds, B2_minus_nolabel_logodds`.
- Trong `LAVE/step6_train_lave.py`, `design()` chuẩn hóa ba khối h, f, s **riêng rẽ** (ba `StandardScaler` khác nhau). Vì vậy `s6.design(X, prep)[:, :44]` chính là 34 + 10 cột đã chuẩn hóa, hoàn toàn không phụ thuộc 3 cột độ nhạy. `s6.prepare` bắt buộc nhận đủ 47 cột thô, nên vẫn truyền ma trận 47 cột vào rồi cắt lấy 44 cột đầu sau khi `design`.

## Việc cần làm

### Bước 0. Kiểm tra môi trường tái lập đúng số cũ (bắt buộc, làm trước)

1. Chạy lại `LAVE_Ablations/step1_score_no_interactions.py` với `--output-dir` là một thư mục tạm **ngoài repo** (ví dụ `/tmp/check47`), các tham số khác như trong `LAVE_Ablations/run_all.sh` cấu hình `pen1`. So SHA-256 của `frozen_predictions.csv` vừa sinh với `predictions_sha256` trong `LAVE_Ablations/output/pen1/ABL_no_interaction_products/score_lock.json`.
2. Chạy lại `LAVE_Ablations/evaluate_no_interactions_vs_pqve.py --step7-dir LAVE/output/test --step8-dir LAVE_Ablations/output/pen1 --output-dir /tmp/check_eval`. So các số `delta` với `LAVE_Ablations/results/pen1/no_interactions_vs_pqve.json`.

Nếu một trong hai không khớp tuyệt đối, **dừng lại** và báo cho tôi, không làm tiếp.

### Bước 1. Tạo `LAVE_Ablations/step2_score_no_label_signals.py`

Sao từ `step1_score_no_interactions.py`, chỉ đổi đúng những chỗ sau:

- `VARIANT = "ABL_no_label_signals"`.
- `W = s6.BASE_W + s6.FAMILY_W` (= 44).
- `main_design` trả về `s6.design(X, prep)[:, :W]`.
- Thêm một kiểm tra: tên cột `feature_names[44:47]` của ma trận validation phải đúng là 3 tên độ nhạy ở trên; nếu sai thì báo lỗi. Ghi danh sách 44 tên cột đã dùng vào `score_lock.json`.
- Docstring nói rõ đây là LAVE-47 bỏ 3 độ nhạy với nhãn.

**Giữ nguyên mọi thứ còn lại:**
- cùng hàng validation;
- `StratifiedGroupKFold(3)` với `s6.CV_SEED`;
- cùng lưới `s6.CS`, cùng quy tắc chọn C theo AP-OOF (hòa thì lấy C nhỏ hơn);
- ngưỡng `s6.threshold` trên OOF của C đã chọn;
- cùng `s6.fit` với `pen = np.ones(W)`;
- fit cuối trên toàn bộ validation;
- chấm điểm test từ `<ds>_test_lave_raw47.npz`, **không đọc nhãn test**;
- cùng định dạng `frozen_predictions.csv` / `score_lock.json`, kèm `step7_predictions_sha256` liên kết tới `LAVE/output/test`.

Chạy với `--output-dir LAVE_Ablations/output/pen1/ABL_no_label_signals`.

### Bước 2. Tạo hai script đánh giá

Theo đúng mẫu `evaluate_no_interactions_vs_pqve.py`, dùng `evaluating/common.py`, **không sửa** `common.py`:

- `LAVE_Ablations/evaluate_no_interactions_vs_no_label_signals.py`:
  - `name="no_interactions_vs_no_label_signals"`;
  - `a=('step8', 'ABL_no_interaction_products')` (LAVE-47), `b=('step8', 'ABL_no_label_signals')` (LAVE-44);
  - `step8_dir="LAVE_Ablations/output/pen1"`, `results_dir="LAVE_Ablations/results/pen1"`.
  - Đây là phép so sánh chính: Δ = LAVE-47 − LAVE-44.
- `LAVE_Ablations/evaluate_no_label_signals_vs_pqve.py`:
  - `name="no_label_signals_vs_pqve"`;
  - `a=('step8', 'ABL_no_label_signals')`, `b=('pqve', 'P_pre')`;
  - cùng `step8_dir`, `results_dir`.
  - Phép này đo đóng góp của riêng 10 điểm LLM: Δ = LAVE-44 − PQVE.

Chạy cả hai với `--step7-dir LAVE/output/test --step8-dir LAVE_Ablations/output/pen1 --output-dir LAVE_Ablations/results/pen1`.

Giao thức thống kê có sẵn trong `common.py`, không đổi:
- Δ = M(A) − M(B) với M là AP, AUROC, MCC;
- MCC của mỗi mô hình tính tại ngưỡng riêng của nó, chọn trên validation;
- khoảng tin cậy 95% bằng bootstrap ghép cặp theo nhóm (commit với Devign, file với ReVeal), 5.000 lượt, seed 20261117.

### Bước 3. Viết file minh chứng `LAVE_Ablations/results/pen1/label_signals_summary.md`

Gồm các phần sau:

- **Định nghĩa ba mô hình**, kèm số cột:
  - PQVE: 34 cột;
  - LAVE-44: 34 + 10 cột;
  - LAVE-47: 34 + 10 + 3 cột.
- **Kết quả Bước 0:** hai kiểm tra khớp.
- **Với mỗi bộ dữ liệu (Devign, ReVeal):**
  - n và số nhóm;
  - C đã chọn và ngưỡng của LAVE-44;
  - bảng AP, AUROC, MCC của LAVE-44, LAVE-47, PQVE;
  - bảng Δ kèm khoảng tin cậy 95% của hai phép so sánh, ghi 4 chữ số thập phân, đánh dấu ô nào có khoảng tin cậy nằm hẳn trên 0, nằm hẳn dưới 0, hay còn chứa 0.
- **Chuỗi đầy đủ** PQVE → LAVE-44 → LAVE-47 → LAVE. Hai bước cuối lấy từ `no_interactions_vs_pqve.json` và `lave_vs_no_interactions.json` có sẵn, **chép đúng số, không tính lại**.
- **Danh sách tệp và SHA-256** của: `frozen_predictions.csv`, `score_lock.json` mới, hai file JSON kết quả mới.
- **Lệnh đã chạy**, theo đúng thứ tự.

Chỉ mô tả số liệu, **không diễn giải hay kết luận thay tôi**.

### Bước 4. Commit (không push)

- Chỉ `git add` đúng các tệp mới này, ghi rõ từng đường dẫn:
  - `LAVE_Ablations/step2_score_no_label_signals.py`
  - `LAVE_Ablations/evaluate_no_interactions_vs_no_label_signals.py`
  - `LAVE_Ablations/evaluate_no_label_signals_vs_pqve.py`
  - `LAVE_Ablations/output/pen1/ABL_no_label_signals/frozen_predictions.csv`
  - `LAVE_Ablations/output/pen1/ABL_no_label_signals/score_lock.json`
  - `LAVE_Ablations/results/pen1/no_interactions_vs_no_label_signals.json`
  - `LAVE_Ablations/results/pen1/no_label_signals_vs_pqve.json`
  - `LAVE_Ablations/results/pen1/label_signals_summary.md`
- **Cấm** `git add -A`, `git add .`, `git commit -a`. Working tree đang có nhiều thay đổi khác của tôi (slide, báo cáo, tệp `.aux`, `.gitignore` bị xóa); không được stage, sửa, khôi phục hay xóa bất kỳ tệp nào trong số đó.
- Trước khi commit, chạy `git diff --cached --name-only` và kiểm tra chỉ có đúng 8 tệp trên.
- Commit trên nhánh hiện tại, message: `feat(ablations): LAVE-44 without label signals; delta vs LAVE-47 and PQVE`.
- **Không push**, không đổi nhánh, không tạo tag.

## Ràng buộc

- Không sửa bất kỳ tệp nào đã có trong repo, kể cả `export_benchmark.py`, `benchmark.json`, `README`, `common.py`, `step6_train_lave.py`.
- Không bịa hay làm tròn số trong file minh chứng. Mọi số phải chép từ JSON do script sinh ra.
- Nếu fit không hội tụ, hash không khớp, hoặc có lỗi khác thì dừng lại và báo cho tôi, không tự đổi giao thức để "cho chạy được".

## Báo lại cho tôi

1. Kết quả hai kiểm tra ở Bước 0.
2. Toàn văn `label_signals_summary.md`.
3. Dòng in ra màn hình của hai script đánh giá.
4. Hash commit và kết quả `git show --stat HEAD`.
