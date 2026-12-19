# Demo PAVE với Ollama `qwen3.5:4b`

Demo chạy từng bước trên terminal WSL (Ubuntu), cho một hàm test chọn ngẫu nhiên:

1. chạy 6 cấu hình GRACE trên hàm đó;
2. dựng pha chuẩn bị của PAVE trên toàn bộ split train và split validation;
3. chạy PAVE trên chính hàm đó.

Mô hình demo là `qwen3.5:4b` chạy cục bộ. Mỗi kết quả được đặt cạnh kết quả đã khóa của mô hình báo cáo (Qwen3-Coder-30B-A3B) và nhãn thật. Mã cũng chạy được thẳng trên Windows: thay `python3` bằng `python`.

## Chuẩn bị

- **Python 3** có `numpy`, `pandas`, `pyarrow`, `scikit-learn`, `transformers`.
- **Ollama có mô hình `qwen3.5:4b`.** Demo tự dò theo thứ tự sau và dùng chỗ đầu tiên đã có mô hình:
  1. `PAVE_OLLAMA_URL` hoặc `OLLAMA_HOST`, nếu có đặt.
  2. Ollama trong WSL ở `127.0.0.1:11434`.
  3. Ollama trên Windows, gọi qua IP của máy Windows.
  4. Ollama trên Windows ở `127.0.0.1:11434`, gọi qua `curl.exe` của Windows. Cách này không cần đổi cấu hình Ollama hay tường lửa, và vẫn dùng GPU của Windows.

  Mọi lời gọi đều bỏ qua proxy (`HTTP_PROXY`/`HTTPS_PROXY`). Mỗi lời gọi gửi `think: false`, `logprobs: true`, `top_logprobs: 20`, `temperature: 0` và `num_predict: 1`. Từ logprob của token "1" và "0", demo tính p = σ(z₁ − z₀).
- **Tokenizer Qwen3-Coder.**
  - Đúng revision đã khóa trong `GRACE/shared/kaggle_workflow/inference_runtime_lock.json`.
  - Nạp từ cache Hugging Face, không cần mạng. Nếu cache trong WSL thiếu tệp, demo dùng cache của Windows ở `/mnt/c/Users/<user>/.cache/huggingface`.
  - Demo dùng tokenizer này để cắt prompt đúng như báo cáo, nên prompt của demo trùng từng byte với prompt đã chạy trong báo cáo.
- **Dữ liệu ngoài git của PAVE.** Kiểm tra đã đủ bằng `sha256sum -c PAVE_DATA.sha256` ở thư mục gốc.
- **CPG của split test.** Tệp lớn hơn 100 MB nên nằm ngoài repo.
  - Mặc định ở `/mnt/d/Graduation-Project/GRACE/output/local_full/cpg_recovered_joern_final_20261031/{devign,reveal}/cpg/test.jsonl`.
  - Đổi bằng `--cpg-root` hoặc biến `PAVE_CPG_ROOT`.
  - Nếu thiếu CPG, Bước 2 chỉ cảnh báo và để khối CPG trống.

## Chạy trọn bộ

```bash
cd /mnt/d/PAVE
python3 demo/run_all.py --dataset devign --pause --clean
```

| Tùy chọn | Tác dụng |
|---|---|
| `--dataset devign\|reveal` | chỉ chọn hàm trong một bộ dữ liệu; bỏ đi thì chọn ngẫu nhiên cả bộ dữ liệu |
| `--id devign:test:18562` | chọn đúng một hàm để quay lại; hàm này cho thấy cổng tương đồng mở |
| `--pause` | dừng chờ Enter giữa các bước và giữa các cấu hình, dùng khi quay video |
| `--clean` | xóa `demo/output/` trước khi chạy |
| `--max-lines N` | chỉ chọn hàm có tối đa N dòng mã khác rỗng (mặc định 60; `0` là không giới hạn) |
| `--max-prompt-chars N` | rút gọn prompt khi in ra màn hình; toàn văn luôn lưu ở `demo/output/prompts/` |
| `--skip-rules` | Bước 3 bỏ phần chạy lại bộ luật Phụ lục A (nhanh hơn khoảng 1 phút với Devign) |
| `--cpg-root DIR` | thư mục CPG ngoài repo |

Trên máy thử, một lượt trọn bộ mất khoảng 3–7 phút. Phần lớn thời gian là 8 lần gọi mô hình, mỗi lần từ 5 đến 35 giây tùy độ dài prompt.

## `run_all.py` chạy những gì

`run_all.py` gọi lần lượt các script dưới đây như tiến trình con. Script nào trả mã lỗi thì cả lượt dừng. Cũng có thể chạy riêng từng script, theo đúng thứ tự này, vì các bước trao đổi dữ liệu qua `demo/output/`.

### 0. `clean_demo_outputs.py` (chỉ khi có `--clean`)

Xóa `demo/output/` và `demo/__pycache__/`. Trước khi xóa, script kiểm tra từng đường dẫn có nằm trong `demo/` không, nên không đụng tới tệp nào khác.

### 1. `step1_sample_test.py`: chọn hàm test

```bash
python3 demo/step1_sample_test.py --dataset devign
```

- **1.1 Nạp danh sách hàm test.**
  - Lấy các hàm có trong cả `inputs.parquet` (nhãn của split test đã đóng băng) lẫn `test_raw.jsonl`.
  - Lọc theo `--max-lines`.
- **1.2 Hàm test được chọn.**
  - Chọn ngẫu nhiên bằng `secrets`, không cố định seed.
  - In ID, dự án và số dòng.
  - In commit gốc, và với Devign thì in thêm commit đó có hàm nào trong split train không.
  - In cờ gần trùng với train (`near_train`), nhãn thật và mã nguồn hàm (bỏ dòng trống khi in).
- **Ghi ra:** `session.json` (bộ dữ liệu, ID, nhãn, ví dụ GRACE mà báo cáo đã dùng) và `target_<id>.c`.

### 2. `step2_run_grace.py`: chạy GRACE live trên 6 cấu hình

```bash
python3 demo/step2_run_grace.py
```

- **2.1 Chuẩn bị thành phần prompt.**
  - Nạp tokenizer của báo cáo.
  - Đọc CPG Joern của hàm đích theo kiểu streaming từ thư mục ngoài repo; prompt chỉ lấy tiền tố đóng 40 nút / 80 cạnh.
  - Lấy ví dụ truy xuất của B2 từ bản ghi của báo cáo.
  - Chọn cặp đối lập cho B3 trong kho cặp B3v2 đã chấp nhận.
- **2.2–2.7 Mỗi cấu hình một mục.**
  - Dựng prompt bằng chính bộ dựng của báo cáo (`render_arm` trong `GRACE/shared/diagnostic_kit/src/grace_diag/probes.py`), in prompt ra, rồi so SHA-256 với prompt mà báo cáo đã chạy.
  - Gọi `qwen3.5:4b`, in logprob của "1" và "0", p, ngưỡng τ của báo cáo và nhãn dự đoán.
  - Đặt kết quả cạnh p của Qwen3-Coder-30B và nhãn thật.

  | Cấu hình | Prompt |
  |---|---|
  | B0 | chỉ mã nguồn hàm đích |
  | B1 | mã nguồn + CPG |
  | B2 | GRACE đầy đủ: mã nguồn + CPG + 1 ví dụ truy xuất kèm nhãn thật |
  | B2-flip | như B2 nhưng đảo nhãn của ví dụ |
  | B2-nocpg | bỏ CPG, giữ 1 ví dụ ở cuối prompt |
  | B3 | GRACE + cặp ví dụ đối lập (có lỗ hổng / đã vá) + điểm khác nhau chính |

- **2.8 Tổng hợp.** Bảng 6 cấu hình gồm ví dụ và nhãn hiển thị, p của demo, τ và đúng/sai, cạnh p và đúng/sai của báo cáo.
- **Ghi ra:** `prompts/grace_<cấu hình>.txt` và `grace_results.json`.
- **Tùy chọn riêng:** `--arms B0 B2` để chỉ chạy một số cấu hình.

### 3. `step3_pave_offline.py`: pha chuẩn bị của PAVE

```bash
python3 demo/step3_pave_offline.py
```

Pha chuẩn bị chạy trên đúng bộ dữ liệu của hàm test và không dùng split test.

- **3.1 Làm sạch kho cặp lỗi–vá từ split train.**
  - In phễu làm sạch theo `cleaning_stats.json`.
  - Kiểm tra lại bất biến của Giai đoạn 1.
  - Chạy lại Giai đoạn 3 trên các cặp được giữ ở Giai đoạn 2, rồi so với kho chính thức (325 cặp Devign, 162 cặp ReVeal).
  - Nếu không có `--skip-rules`: chạy bộ luật tất định của Phụ lục A (`GRACE_CalibratedRAG/rule_review/`) thay cho Giai đoạn 2 trên mọi ứng viên, rồi in mức trùng khớp với phán quyết đã dùng.
  - In một cặp sạch ngẫu nhiên kèm diff tối giản.
- **3.2 Whitening 256 chiều và chỉ mục.** Tính trung bình và ma trận whitening trên toàn bộ vector CodeT5 của split train, đúng như bộ dựng của báo cáo, rồi chiếu các cặp sạch vào không gian đó.
- **3.3 Khóa ngưỡng τ.**
  - Quét τ = k/100 (k = 1…99) trên bản ghi split validation của P0-df và CB-df-gated.
  - Lấy τ cho MCC lớn nhất, và tính thêm AUROC, AP.
  - So với ngưỡng đã khóa trong báo cáo: Devign 0,01 / 0,04, ReVeal 0,25 / 0,37.
- **Ghi ra:** `pave_index.npz`, `pave_thresholds.json`, `pave_offline_summary.json`.

### 4. `step4_pave_test.py`: chạy PAVE trên hàm test

```bash
python3 demo/step4_pave_test.py
```

- **4.1 Truy xuất và cổng tương đồng.**
  - Whitening vector của hàm đích bằng chỉ mục của Bước 3.
  - In 3 cặp gần nhất theo cosine.
  - Xếp lại 10 cặp đầu theo 0,5·cosine + 0,5·Jaccard.
  - Cổng mở khi cosine ≥ γ = 0,25. Nếu cổng đóng, prompt của PAVE trùng P0-df.
- **4.2 P0-df.**
  - Dựng prompt theo bố cục Demo-First với 1 ví dụ thường của GRACE, bỏ CPG, rồi so SHA-256 với prompt của báo cáo.
  - Gọi mô hình và áp τ đã khóa.
- **4.3 CB-df-gated (PAVE đầy đủ).**
  - Khi cổng mở: ví dụ là cặp lỗi–vá sạch kèm diff tối giản và tóm tắt sửa lỗi, đặt trước hàm đích.
  - Khi cổng đóng: prompt trùng P0-df, nên demo dùng lại kết quả của P0-df, không gọi mô hình lần nữa.
- **4.4 So sánh.** Bảng cuối gộp 6 cấu hình GRACE của Bước 2 với P0-df và CB-df-gated trên cùng hàm test.
- **Ghi ra:** `prompts/pave_P0-df.txt`, `prompts/pave_CB-df-gated.txt`, `pave_results.json`.

## Dọn output

```bash
python3 demo/clean_demo_outputs.py
```

Lệnh này chỉ xóa `demo/output/` và `demo/__pycache__/`. Demo chỉ đọc dữ liệu đóng băng và kết quả đã khóa của báo cáo, không ghi gì vào đó.
