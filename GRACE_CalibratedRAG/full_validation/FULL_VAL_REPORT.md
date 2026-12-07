# Báo cáo Kết quả Full Validation & Khóa Ngưỡng (`P0-df` & `P0-df-flip`)

Báo cáo này ghi nhận kết quả đánh giá trên toàn bộ tập `validation` (`2.732` Devign + `2.273` ReVeal) và ngưỡng phân loại khóa cứng trước khi chạy một lần duy nhất trên tập `test`.

## 1. Kết quả Full Validation (`seed = 42`)

| Cấu hình | Devign AUROC | Devign AP | Devign maxMCC | ReVeal AUROC | ReVeal AP | ReVeal maxMCC |
|---|---:|---:|---:|---:|---:|---:|
| `B0` (chỉ mã nguồn) | 0,5346 | 0,4743 | 0,0760 | 0,5644 | 0,1138 | 0,0801 |
| `B2` (GRACE đầy đủ) | 0,5256 | 0,4501 | 0,0547 | 0,5544 | 0,1050 | 0,0823 |
| `B2-nocpg` (bỏ CPG, demo cuối) | 0,5444 | 0,4631 | 0,0712 | 0,5443 | 0,1072 | 0,0649 |
| **`P0-df` (Demo-First, bỏ CPG)** | **0,5892** | **0,4909** | **0,1150** | **0,6153** | **0,1407** | **0,1271** |
| `P0-df-flip` (Demo-First, đảo nhãn) | 0,4765 | 0,4438 | 0,0418 | 0,5691 | 0,1346 | 0,0777 |

## 2. Cơ chế Khôi phục Tín hiệu Nhãn ($\Delta z$)

- Trên Devign, `B2` gốc bị đảo dấu nhãn mạnh ($\Delta z = -2{,}024$). Khi chuyển ví dụ 1-shot lên trước hàm mục tiêu và bỏ CPG (`P0-df`), $\Delta z = +9{,}759$, giúp AUROC tăng **`+0,0636`** so với `B2` và **`+0,0448`** so với `B2-nocpg`. Khi đảo nhãn ví dụ (`P0-df-flip`), AUROC giảm mạnh xuống `0,4765`.
- Trên ReVeal, `P0-df` đạt $\Delta z = +11{,}313$, tăng **`+0,0609` AUROC** so với `B2` (`0,5544`) và **`+0,0710` AUROC** so với `B2-nocpg` (`0,5443`). Khi đảo nhãn (`P0-df-flip`), AUROC giảm xuống `0,5691`.

## 3. Ngưỡng Khóa Cứng cho Đánh giá `test` ([thresholds_calrag.json](output/thresholds_calrag.json))

- `devign|P0-df|42`: $\tau^* = 0{,}01$ (`argmax_mcc_validation`, `val_mcc = 0,1150`).
- `devign|P0-df-flip|42`: $\tau^* = 0{,}01$ (`inherit_from:P0-df`).
- `reveal|P0-df|42`: $\tau^* = 0{,}25$ (`argmax_mcc_validation`, `val_mcc = 0,1271`).
- `reveal|P0-df-flip|42`: $\tau^* = 0{,}25$ (`inherit_from:P0-df`).
