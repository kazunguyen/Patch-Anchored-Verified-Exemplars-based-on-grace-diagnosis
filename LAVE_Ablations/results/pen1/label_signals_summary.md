# Đóng góp của 3 tín hiệu độ nhạy với nhãn (LAVE-47 so với LAVE-44)

Tệp này chỉ mô tả số liệu. Mọi số lấy từ các tệp JSON do script sinh ra, không diễn giải thêm.

## Định nghĩa ba mô hình

| Mô hình | Số cột | Thành phần |
|---|---|---|
| PQVE (P_pre) | 34 | SRC-34 |
| LAVE-44 | 44 | SRC-34 + 10 điểm LLM |
| LAVE-47 | 47 | SRC-34 + 10 điểm LLM + 3 tín hiệu độ nhạy với nhãn |
| LAVE (P_post) | 149 | LAVE-47 + 102 tích tương tác |

Ba tín hiệu bị bỏ khi chuyển từ LAVE-47 sang LAVE-44: `B2_logodds`, `B2_minus_flip_logodds`, `B2_minus_nolabel_logodds`.

## Kết quả Bước 0 (tái lập)

- Chạy lại `LAVE_Ablations/step1_score_no_interactions.py` vào thư mục tạm ngoài repo: SHA-256 của `frozen_predictions.csv` khớp `predictions_sha256` trong `score_lock.json` của LAVE-47 (`8149d3d808e6393da856e6c09132be23b2bafaa75ba30f685877a9c05702bb3f`).
- Chạy lại `evaluate_no_interactions_vs_pqve.py` vào thư mục tạm: `no_interactions_vs_pqve.json` mới trùng tuyệt đối với `LAVE_Ablations/results/pen1/no_interactions_vs_pqve.json` đã có.

## Devign

- n = 2732 hàm kiểm thử, 2068 nhóm (commit).
- LAVE-44: C đã chọn = 0.01, ngưỡng MCC từ OOF = 0.51, số vòng lặp MM = 33.

| Mô hình | AP | AUROC | MCC |
|---|---|---|---|
| LAVE-44 | 0,6934 | 0,7198 | 0,2891 |
| LAVE-47 | 0,7036 | 0,7270 | 0,3289 |
| PQVE (P_pre) | 0,6849 | 0,7123 | 0,2813 |

Δ với khoảng tin cậy 95% (bootstrap ghép cặp theo nhóm, 5.000 lượt):

| So sánh | AP | AUROC | MCC |
|---|---|---|---|
| LAVE-47 − LAVE-44 | +0,0103 [+0,0042; +0,0168] (CI nằm trên 0) | +0,0072 [+0,0021; +0,0126] (CI nằm trên 0) | +0,0399 [+0,0154; +0,0652] (CI nằm trên 0) |
| LAVE-44 − PQVE | +0,0084 [+0,0022; +0,0145] (CI nằm trên 0) | +0,0075 [+0,0025; +0,0123] (CI nằm trên 0) | +0,0078 [−0,0191; +0,0333] (CI chứa 0) |

## ReVeal

- n = 2274 hàm kiểm thử, 646 nhóm (file).
- LAVE-44: C đã chọn = 0.1, ngưỡng MCC từ OOF = 0.23, số vòng lặp MM = 358.

| Mô hình | AP | AUROC | MCC |
|---|---|---|---|
| LAVE-44 | 0,3862 | 0,7846 | 0,3589 |
| LAVE-47 | 0,3870 | 0,7936 | 0,3642 |
| PQVE (P_pre) | 0,3369 | 0,7839 | 0,3368 |

Δ với khoảng tin cậy 95% (bootstrap ghép cặp theo nhóm, 5.000 lượt):

| So sánh | AP | AUROC | MCC |
|---|---|---|---|
| LAVE-47 − LAVE-44 | +0,0008 [−0,0136; +0,0182] (CI chứa 0) | +0,0090 [−0,0053; +0,0248] (CI chứa 0) | +0,0053 [−0,0232; +0,0362] (CI chứa 0) |
| LAVE-44 − PQVE | +0,0492 [+0,0234; +0,0724] (CI nằm trên 0) | +0,0006 [−0,0188; +0,0191] (CI chứa 0) | +0,0222 [−0,0168; +0,0596] (CI chứa 0) |

## Chuỗi đầy đủ PQVE → LAVE-44 → LAVE-47 → LAVE

Mỗi bước là Δ = M(bước sau) − M(bước trước). Hai bước đầu lấy từ các tệp mới; bước cuối (LAVE − LAVE-47) lấy từ `lave_vs_no_interactions.json` có sẵn. Dòng LAVE-47 − PQVE lấy từ `no_interactions_vs_pqve.json` có sẵn, để đối chiếu.

### Devign

| Bước | AP | AUROC | MCC |
|---|---|---|---|
| LAVE-44 − PQVE | +0,0084 [+0,0022; +0,0145] | +0,0075 [+0,0025; +0,0123] | +0,0078 [−0,0191; +0,0333] |
| LAVE-47 − LAVE-44 | +0,0103 [+0,0042; +0,0168] | +0,0072 [+0,0021; +0,0126] | +0,0399 [+0,0154; +0,0652] |
| LAVE − LAVE-47 | −0,0038 [−0,0192; +0,0117] | +0,0083 [−0,0022; +0,0186] | +0,0136 [−0,0163; +0,0428] |
| LAVE-47 − PQVE (đối chiếu) | +0,0187 [+0,0086; +0,0287] | +0,0147 [+0,0062; +0,0230] | +0,0477 [+0,0203; +0,0741] |

### ReVeal

| Bước | AP | AUROC | MCC |
|---|---|---|---|
| LAVE-44 − PQVE | +0,0492 [+0,0234; +0,0724] | +0,0006 [−0,0188; +0,0191] | +0,0222 [−0,0168; +0,0596] |
| LAVE-47 − LAVE-44 | +0,0008 [−0,0136; +0,0182] | +0,0090 [−0,0053; +0,0248] | +0,0053 [−0,0232; +0,0362] |
| LAVE − LAVE-47 | +0,0794 [+0,0390; +0,1142] | +0,0171 [−0,0034; +0,0375] | +0,0426 [−0,0008; +0,0867] |
| LAVE-47 − PQVE (đối chiếu) | +0,0501 [+0,0324; +0,0692] | +0,0097 [−0,0018; +0,0214] | +0,0274 [−0,0061; +0,0603] |

## Tệp và SHA-256

| Tệp | SHA-256 |
|---|---|
| `LAVE_Ablations/output/pen1/ABL_no_label_signals/frozen_predictions.csv` | `0b82b12c7420f3256f2d446ae8fb57cd06ae5e2f0614c1de1c38557444bb1599` |
| `LAVE_Ablations/output/pen1/ABL_no_label_signals/score_lock.json` | `0f93fcf0adf80caaea98101467c64b1fcb5984de7003bfa8ac6c6b9a14e4ce5b` |
| `LAVE_Ablations/results/pen1/no_interactions_vs_no_label_signals.json` | `c9baf26e00a3271f4f05aaf28c410f7bb269b47aed9d71efd903d72f5ec29581` |
| `LAVE_Ablations/results/pen1/no_label_signals_vs_pqve.json` | `cf66485e62d847bf810587bc9618c7e56d71326c5b1f46d654b8edf5bdd88e6c` |

## Lệnh đã chạy (WSL Ubuntu-24.04, từ thư mục gốc repo, Python `~/venv-lave/bin/python`)

```
# Bước 0: tái lập LAVE-47 vào thư mục tạm ngoài repo
python LAVE_Ablations/step1_score_no_interactions.py --matrix-dir LAVE/output/matrices --labels GRACE/output/frozen_inputs/inputs.parquet --step7-dir LAVE/output/test --output-dir /tmp/check47
python LAVE_Ablations/evaluate_no_interactions_vs_pqve.py --step7-dir LAVE/output/test --step8-dir LAVE_Ablations/output/pen1 --output-dir /tmp/check_eval
# Bước 1: chấm LAVE-44
python LAVE_Ablations/step2_score_no_label_signals.py --matrix-dir LAVE/output/matrices --labels GRACE/output/frozen_inputs/inputs.parquet --step7-dir LAVE/output/test --output-dir LAVE_Ablations/output/pen1/ABL_no_label_signals
# Bước 2: đánh giá
python LAVE_Ablations/evaluate_no_interactions_vs_no_label_signals.py --step7-dir LAVE/output/test --step8-dir LAVE_Ablations/output/pen1 --output-dir LAVE_Ablations/results/pen1
python LAVE_Ablations/evaluate_no_label_signals_vs_pqve.py --step7-dir LAVE/output/test --step8-dir LAVE_Ablations/output/pen1 --output-dir LAVE_Ablations/results/pen1
```

