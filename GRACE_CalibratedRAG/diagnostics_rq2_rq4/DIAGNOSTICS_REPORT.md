# Báo cáo Chẩn đoán Mở rộng RQ2/RQ4 trên Tập Validation (Bước 2)

Báo cáo này tổng hợp kết quả chẩn đoán định lượng thực hiện hoàn toàn trên tập `validation` (0 giờ GPU, 0 truy cập tập `test`), trích xuất từ [rq2_rq4_validation_diagnostics.json](output/rq2_rq4_validation_diagnostics.json) qua script [run_rq2_rq4_diagnostics.py](scripts/run_rq2_rq4_diagnostics.py).

## 1. Độ dịch Logit theo Nhãn hiển thị (Copying so với Anti-copying)

Định nghĩa $\Delta z = \mathbb{E}[z \mid \text{shown}=1] - \mathbb{E}[z \mid \text{shown}=0]$, trong đó $z = \text{logprob}_1 - \text{logprob}_0$, kèm khoảng tin cậy 95% paired group-bootstrap (1.500 lần lấy mẫu theo `commit` trên Devign và `file` trên ReVeal):

| Arm | Bộ dữ liệu | AUROC | AP | $\Delta z$ | 95% CI ($\Delta z$) | Hiện tượng quan sát |
|---|---|---:|---:|---:|---|---|
| `B2-labelonly` | Devign | 0,5474 | 0,4736 | +2,831 | [+2,391; +3,289] | Thuận chiều nhãn (copying mạnh) |
| `B2` | Devign | 0,5256 | 0,4501 | -2,024 | [-2,546; -1,492] | Đảo dấu nhãn (anti-copying mạnh) |
| `B2-nocpg` | Devign | 0,5444 | 0,4631 | -2,076 | — | Bỏ CPG tăng AUROC nhưng vẫn đảo dấu vì demo ở cuối |
| `B2-flip` | Devign | 0,5137 | 0,4433 | -2,931 | [-3,436; -2,438] | Đảo dấu cực đoan khi lật nhãn |
| `B2-rand` | Devign | 0,5307 | 0,4640 | -0,988 | [-1,408; -0,541] | Vẫn bị anti-copying ngay cả với demo ngẫu nhiên |
| `B2-labelonly` | ReVeal | 0,5798 | 0,1160 | +4,402 | [+3,450; +5,354] | Thuận chiều nhãn rất mạnh |
| `B2` | ReVeal | 0,5544 | 0,1050 | +0,390 | [-0,643; +1,463] | Triệt tiêu hiệu ứng nhãn khi kèm thân mã demo |
| `B2-flip` | ReVeal | 0,5256 | 0,0946 | -2,969 | [-4,182; -1,709] | Đảo dấu mạnh khi lật nhãn |

## 2. Mốc Khử lệch Tuyến tính Hậu nghiệm so với Mốc Truy xuất k-NN Thuần

| Phương pháp (trên `validation`) | Devign AUROC | Devign AP | ReVeal AUROC | ReVeal AP |
|---|---:|---:|---:|---:|
| `B0` (chỉ mã nguồn mục tiêu) | 0,5346 | 0,4743 | 0,5644 | 0,1138 |
| `B2` (GRACE gốc) | 0,5256 | 0,4501 | 0,5544 | 0,1050 |
| `SymAvg(B2, B2-flip)` | 0,5197 | 0,4491 | 0,5418 | 0,0992 |
| `GroupMeanCenter(B2)` | 0,5346 | 0,4595 | 0,5536 | 0,1048 |
| `GRACE 1-NN raw donor label` | 0,5637 | 0,4709 | 0,5305 | 0,1007 |
| `Whitened CodeT5 k-NN (k=1)` | 0,5816 | 0,4828 | 0,5388 | 0,1039 |
| `Whitened CodeT5 k-NN (k=5)` | 0,6862 | 0,6297 | 0,7201 | 0,2137 |
| `Whitened CodeT5 k-NN (k=20)` | 0,7064 | 0,6533 | 0,7596 | 0,2854 |

**Kết luận chẩn đoán:** Phép khử lệch hậu nghiệm trên `B2` chỉ đưa mô hình quay về mức `B0` (`0,5346` trên Devign, `0,5536` trên ReVeal). Điều này chứng minh cần thiết phải thay đổi đồng thời cả nội dung truy xuất (thẻ quy tắc trừu tượng), vị trí ngữ cảnh (`Context-First`, bỏ CPG) và hiệu chuẩn tiên nghiệm (`Null-Prompt Calibration`).
