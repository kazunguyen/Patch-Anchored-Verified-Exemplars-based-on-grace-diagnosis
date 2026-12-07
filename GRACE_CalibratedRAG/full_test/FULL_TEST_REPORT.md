# Báo cáo Kết quả Chính thức trên Tập Test (`P0-df` & `P0-df-flip`)

Báo cáo này tổng hợp kết quả đánh giá một lần duy nhất trên tập `test` (`2.732` Devign + `2.274` ReVeal) với ngưỡng khóa cứng từ `validation` ([thresholds_calrag.json](../full_validation/output/thresholds_calrag.json)) và kiểm định paired group-bootstrap 5.000 lần (`seed = 20261117`, phân cụm theo `commit` trên Devign và `file` trên ReVeal). Nguồn dữ liệu tính toán: [full_test_evaluation.json](output/full_test_evaluation.json).

## 1. Bảng Điểm trên Tập Test (`seed = 42`)

| Cấu hình | Devign AUROC | Devign AP | Devign MCC | Devign F1 | ReVeal AUROC | ReVeal AP | ReVeal MCC | ReVeal F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `B0` (chỉ mã nguồn) | 0,5405 | 0,5153 | 0,0922 | 0,3343 | 0,5740 | 0,1260 | 0,0874 | 0,2129 |
| `B1` (CPG prefix) | 0,5335 | 0,5023 | 0,0788 | 0,3457 | 0,5841 | 0,1238 | 0,0523 | 0,1816 |
| `B2` (GRACE đầy đủ) | 0,5305 | 0,4856 | 0,0597 | 0,5485 | 0,5662 | 0,1221 | 0,0645 | 0,2005 |
| `B2-flip` (đảo nhãn cuối) | 0,5240 | 0,4857 | 0,0337 | 0,5355 | 0,5261 | 0,1051 | 0,0372 | 0,1875 |
| `B2-nocpg` (bỏ CPG, cuối) | 0,5332 | 0,4773 | 0,0653 | 0,5635 | 0,5660 | 0,1267 | 0,0492 | 0,1867 |
| `B3` (cặp đối lập B3v1) | 0,5351 | 0,5024 | 0,0735 | 0,4576 | 0,5292 | 0,1130 | 0,0400 | 0,1897 |
| **`P0-df` (Demo-First, bỏ CPG)** | **0,5714** | **0,5051** | **0,1110** | **0,5542** | **0,6351** | **0,1594** | **0,1407** | **0,2377** |
| `P0-df-flip` (Demo-First, đảo nhãn) | 0,4759 | 0,4671 | -0,0521 | 0,4927 | 0,5819 | 0,1621 | 0,0662 | 0,2014 |

## 2. Hiệu số Paired Group-Bootstrap (5.000 lần, 95% CI)

### 2.1. Trên Devign (`N = 2.732`, `1.255` mẫu dương)
- `P0-df` vs `B2`: $\Delta\text{AUROC} = +0{,}0409$ (`95% CI [+0,0079; +0,0778]`, **có ý nghĩa thống kê**), $\Delta\text{AP} = +0{,}0195$, $\Delta\text{MCC} = +0{,}0513$.
- `P0-df` vs `B0`: $\Delta\text{AUROC} = +0{,}0309$ (`[+0,0027; +0,0614]`, **có ý nghĩa thống kê**), $\Delta\text{F1} = +0{,}2199$ (`[+0,1877; +0,2527]`).
- `P0-df` vs `B2-nocpg`: $\Delta\text{AUROC} = +0{,}0383$ (`[+0,0066; +0,0722]`, **có ý nghĩa thống kê**).
- `P0-df` vs `B1`: $\Delta\text{AUROC} = +0{,}0379$ (`[+0,0107; +0,0680]`, **có ý nghĩa thống kê**).
- `P0-df` vs `B3`: $\Delta\text{AUROC} = +0{,}0363$ (`[+0,0081; +0,0669]`, **có ý nghĩa thống kê**).
- `P0-df` vs `P0-df-flip`: $\Delta\text{AUROC} = +0{,}0955$ (`[+0,0564; +0,1355]`), $\Delta\text{MCC} = +0{,}1631$ (`[+0,0932; +0,2348]`, có ý nghĩa thống kê trên cả 4 chỉ số).

### 2.2. Trên ReVeal (`N = 2.274`, `230` mẫu dương)
- `P0-df` vs `B2`: $\Delta\text{AUROC} = +0{,}0689$ (`[+0,0269; +0,1119]`), $\Delta\text{AP} = +0{,}0373$ (`[+0,0155; +0,0649]`), $\Delta\text{MCC} = +0{,}0763$ (`[+0,0120; +0,1403]`) — **có ý nghĩa thống kê trên cả AUROC, AP và MCC**.
- `P0-df` vs `B0`: $\Delta\text{AUROC} = +0{,}0611$ (`[+0,0151; +0,1065]`), $\Delta\text{AP} = +0{,}0334$ (`[+0,0096; +0,0603]`) — **có ý nghĩa thống kê**.
- `P0-df` vs `B2-nocpg`: $\Delta\text{AUROC} = +0{,}0691$ (`[+0,0271; +0,1091]`), $\Delta\text{AP} = +0{,}0327$ (`[+0,0079; +0,0610]`), $\Delta\text{MCC} = +0{,}0916$ (`[+0,0245; +0,1583]`) — **có ý nghĩa thống kê**.
- `P0-df` vs `B1`: $\Delta\text{AUROC} = +0{,}0510$ (`[+0,0095; +0,0915]`), $\Delta\text{AP} = +0{,}0355$, $\Delta\text{MCC} = +0{,}0884$, $\Delta\text{F1} = +0{,}0562$ — **có ý nghĩa thống kê trên cả 4 chỉ số**.
- `P0-df` vs `B3`: $\Delta\text{AUROC} = +0{,}1059$ (`[+0,0609; +0,1498]`), $\Delta\text{AP} = +0{,}0464$, $\Delta\text{MCC} = +0{,}1007$ — **có ý nghĩa thống kê**.

## 3. Phát hiện Chính
Bằng chứng thực nghiệm trên cả `validation` và `test` cho thấy **nguyên nhân cốt lõi khiến GRACE (`B2`) hoạt động dưới mức `B0` là xung đột vị trí đặt ví dụ và nhiễu từ đồ thị CPG văn bản hóa**: khi bỏ CPG và đảo ví dụ 1-shot lên **trước** hàm mục tiêu (`P0-df`, không cần huấn luyện thêm bất kỳ tham số hay bộ phân loại chồng nào), hiện tượng *anti-copying* bị triệt tiêu ($\Delta z$ đổi từ `-2,02` thành `+9,64` trên Devign và `+12,12` trên ReVeal) và AUROC tăng vượt có ý nghĩa thống kê trước toàn bộ các biến thể `B0`, `B1`, `B2`, `B2-nocpg` và `B3` trên cả hai bộ dữ liệu.
