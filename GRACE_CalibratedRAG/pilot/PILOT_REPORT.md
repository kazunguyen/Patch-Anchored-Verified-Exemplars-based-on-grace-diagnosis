# Báo cáo Kết quả Vòng Pilot (500 Devign + 500 ReVeal Validation)

Báo cáo này tổng hợp kết quả thực nghiệm của 5 phiên Pilot chạy song song trên Kaggle `2 x NVIDIA Tesla T4` với `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M` (`seed = 42`, `seed_split = 20261206`).

## 1. Bảng So sánh Đầy đủ 5/5 Cấu hình Pilot

| Cấu hình | Devign AUROC | Devign AP | Devign MCC | ReVeal AUROC | ReVeal AP | ReVeal MCC |
|---|---:|---:|---:|---:|---:|---:|
| `B0` (frozen baseline) | 0,5072 | — | — | 0,6046 | — | — |
| `B2` (GRACE gốc, frozen) | 0,5094 | — | — | 0,5613 | — | — |
| `B2-nocpg` (bỏ CPG, demo cuối) | 0,5477 | — | — | 0,5905 | — | — |
| **`P0-df` (Demo-First, bỏ CPG)** | **0,5813** | **0,4990** | **0,1504** | **0,6743** | **0,1819** | **0,2527** |
| `P1-rule` (raw) | 0,4939 | 0,4400 | 0,0815 | 0,5926 | 0,1223 | 0,0946 |
| `P1-rule` (Null-Cal $\lambda=1{,}0$) | 0,4860 | 0,4289 | -0,0024 | 0,6243 | 0,1612 | 0,1546 |
| `P2-rule-diff` (raw) | 0,4841 | 0,4293 | 0,0501 | 0,6028 | 0,1373 | 0,1149 |
| `P2-rule-diff` (Null-Cal $\lambda=1{,}0$) | 0,4806 | 0,4221 | -0,0010 | 0,6295 | 0,1658 | 0,1497 |
| `P3-rule-rand` (raw) | 0,4659 | 0,4292 | 0,0454 | 0,5686 | 0,1197 | 0,1147 |
| `P3-rule-rand` (Null-Cal $\lambda=1{,}0$) | 0,4680 | 0,4224 | -0,0078 | 0,5740 | 0,1221 | 0,1163 |
| `P4-rule-flip` (Null-Cal $\lambda=1{,}0$) | 0,4873 | 0,4258 | -0,0009 | 0,6288 | 0,1626 | 0,1438 |

## 2. Kết luận Quyết định Chuyển bước (Go/No-Go)

1. **Tính đặc hiệu truy xuất quy tắc được xác nhận nhưng thẻ trừu tượng chưa đủ mạnh trên Devign:** `P2-rule-diff` vượt `P3-rule-rand` trên cả hai bộ dữ liệu (`0,6295` so với `0,5740` trên ReVeal; `0,4806` so với `0,4680` trên Devign), và `Null-Prompt Calibration` giúp `P2-rule-diff` trên ReVeal vượt `B0`, `B2`, `B2-nocpg`. Tuy nhiên, trên Devign, nhánh thẻ quy tắc trừu tượng tụt xuống dưới `B0` (`0,5072`).
2. **Cấu hình thắng rõ ràng là `P0-df` (Demo-First 1-shot, bỏ CPG):** Đặt ví dụ mã nguồn thật 1-shot lên **trước** hàm mục tiêu và bỏ CPG giúp AUROC tăng **`+0,0719`** trên Devign (`0,5813` so với `B2 = 0,5094`) và **`+0,1130`** trên ReVeal (`0,6743` so với `B2 = 0,5613`), đồng thời vượt `B0` và `B2-nocpg` trên cả hai bộ dữ liệu.
3. **Bước tiếp theo tự động triển khai:** Đưa cấu hình thắng **`P0-df`** cùng phép thử đối chứng cơ chế **`P0-df-flip`** (đảo nhãn demo trong bố cục Demo-First) lên **Full Validation** (`2.732` Devign + `2.273` ReVeal) để khóa ngưỡng phân loại $\tau^*$ trên toàn bộ tập validation trước khi chạy 1 lần trên `test`.
