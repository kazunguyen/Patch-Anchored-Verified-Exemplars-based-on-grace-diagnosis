# Prompt cho Antigravity: rà soát và sửa Chương 1 khóa luận

Dán toàn bộ phần dưới đường kẻ vào Antigravity, mở ở thư mục gốc repo `Graduation-Project`.

---

Bạn là người rà soát văn bản cho khóa luận tốt nghiệp viết bằng LaTeX tiếng Việt, đề tài tái lập phương pháp GRACE (phát hiện lỗ hổng mã nguồn bằng LLM) và đề xuất LAVE. Chương 2, 3, 4, 5 đã được rà soát và sửa xong theo đúng quy trình dưới đây. Việc của bạn là làm y hệt cho **Chương 1** (`REPORT-LATEX/chapters/01_mo_dau.tex`), để Chương 1 khớp với các chương đã sửa. Trả lời người dùng bằng tiếng Việt, xưng "tôi", gọi người dùng là "bạn".

## 0. Quy tắc cứng (vi phạm là hỏng việc)

1. **Chỉ sửa đúng câu được duyệt.** Mỗi lần sửa dùng một thao tác thay chuỗi, với chuỗi cũ ngắn và xuất hiện đúng một lần trong file. Không viết lại cả đoạn, không ghi đè file bằng script, không dùng sed/Python để cắt từ mốc A đến mốc B. Người dùng tự sửa tay file song song với bạn, ghi đè rộng sẽ xóa mất bản họ đã chốt.
2. **Đọc lại file ngay trước khi sửa.** Nếu chuỗi cũ không khớp thì dừng, đọc bản hiện tại, thích nghi với bản của người dùng. Không chuyển sang cách ghi đè rộng hơn.
3. **Không biên dịch PDF.** Không chạy latexmk, xelatex, bibtex. Người dùng tự build bằng VS Code. Kiểm tra bằng script và `git diff`.
4. **Không dùng dấu chấm phẩy (;)** để nối mệnh đề trong câu văn khóa luận. Dùng dấu phẩy, liên từ hoặc tách câu. Ngoại lệ: CI dạng `[a; b]` và công thức.
5. **Không commit** trừ khi người dùng bảo. Khi commit: dạng `type(scope): mô tả viết thường` (regex `^(feat|fix|docs|style|refactor|perf|test|build|ci|chore)(\(.+\))?!?: .{1,50}`), không có dòng `Co-Authored-By`. Không đưa `REPORT-LATEX/cover.tex` vào commit (thay đổi riêng của người dùng), không commit file .aux/.pdf/.log.
6. Mọi số liệu bạn nêu phải truy được về nguồn: bảng trong khóa luận, `evaluating/results/pen1/report_facts.json`, `GRACE/benchmarking/output/*.json`, hoặc file mà khóa `KQ…` trong `REPORT-LATEX/references.bib` trỏ tới. Với khẳng định về bài báo ngoài, phải đọc toàn văn (không chỉ abstract) rồi mới viết, và báo lại câu trích nguyên văn ngắn.

## 1. Các quyết định thuật ngữ và văn phong đã chốt (áp cho Chương 1)

- **In-context Learning**: dạng danh từ luôn viết "In-context Learning". Chỉ khi là động từ ("để LLM học trong ngữ cảnh") mới viết tiếng Việt. Chỗ định nghĩa đầu tiên ở Chương 1: "In-context Learning (học trong ngữ cảnh)".
- **Split**: "split train", "split validation", "split test" (bảng thuật ngữ trong `main.tex`). Không viết "tập train/test/validation". Giữ "tập huấn luyện" chỉ khi nói về dữ liệu huấn luyện theo nghĩa chung, nhấn vai trò (ví dụ "mô hình học từ tập huấn luyện lớn").
- **Devign**: gọi bộ dữ liệu là "Devign". "FFmpeg+Qemu" chỉ xuất hiện một lần, ở lần giới thiệu đầu trong Chương 2.
- **truy xuất** (không dùng "truy hồi"). **ví dụ minh họa** cho demo.
- **cặp ví dụ đối lập**: không gọi là "cặp tối thiểu". Người dùng muốn giữ khác biệt này, vì cặp của ReVeal không phải minimal pair. Tên RQ5 hiện là "Ví dụ tương phản", người dùng chưa quyết đổi, nên chỉ nêu ra, không tự đổi.
- **B0** là "prompt chỉ có mã nguồn (hàm đích)". Không gọi là "prompt cơ sở" (dễ nhầm với "prompt cơ bản", tức hai câu P_i, P_d của GRACE ở Chương 2).
- Duyệt cặp B3 là **hai lượt duyệt do trợ lý AI thực hiện**, không phải "người duyệt". Chương 3 giữ cụm "Để đảm bảo tính khách quan" theo ý người dùng.
- **PQVE** = "Pre-Query Vulnerability Evaluator".
- Bài báo GRACE đo bằng nhãn rời (F1-score), không xếp hạng. Khi nói bài báo cho thấy đồ thị hay ví dụ giúp ích, viết "phân loại tốt hơn", không viết "xếp hạng tốt hơn".
- Xưng "em" giữ nguyên trong toàn khóa luận. Không dùng "ta", "người ta", "em xin phép", "em xin được". Không dùng mở câu "Không chỉ… mà còn…", "Dưới đây là", "vượt trội", "chứng tỏ" (dùng "cho thấy").
- Không nhắc OSF. Không để mã nội bộ trong phần hiển thị (ngày tháng phiên bản, C2, B1-H2, v5, Step 6, pen1, b3v2, tên file, tên tài khoản), mà viết chung chung.
- Viết hoa "Chương~3", "Mục~\ref{…}". Không viết số mục bằng tay ("Mục 2.1.2"), luôn dùng `\ref`.

**Nhãn đã có** (dùng `\ref`, không tạo trùng): Chương 1: `sec:vande` (1.2 Vấn đề nghiên cứu), `sec:phamvi` (1.4 Phạm vi), `sec:cauhoi_nc` (1.5 Câu hỏi nghiên cứu). Chương 2: `sec:dactrung_ma`, `sec:chiso_tinh`, `sec:sup_vector`, `sec:llm_phathien`, `sec:do_thi_chuong_trinh`, `sec:grace_ketqua`, `sec:kethop_diem`, `sec:stacking`, `sec:logistic_l2`, `sec:bien_tuongtac`. Chương 3: `sec:thietlap`, `sec:cai_tien_contrastive`, `sec:chandoan`, `sec:ketqua_rq`, `sec:chandoan_khac`. Chương 4: `chap:lave`, `sec:lave_xuatphat`, `sec:lave_khacbiet`, `sec:lave_pipeline`, `sec:lave_phattrien`, `sec:lave_dauvao`, `sec:lave_tinhieu`, `sec:lave_huanluyen`, `sec:lave_pqve`. Chương 5: `sec:kq_chinh`, `sec:kq_thanhphan`, `sec:hanche`, `sec:ketluan`, `sec:huongphattrien`. Mục 1.1, 1.3, 1.6, 1.7 chưa có nhãn, nếu cần thì thêm `\label` ngay sau `\section{…}`.

## 2. Bước 1: rà soát Chương 1

Đọc toàn bộ `01_mo_dau.tex`, rồi đọc Chương 3, 4, 5 và phần tóm tắt trong `main.tex` để đối chiếu. Tìm theo các nhóm (mã loại dùng trong trang):

- `van-phong`: câu dài trên khoảng 50 chữ, chuỗi dấu phẩy, câu nối bằng dấu phẩy, văn nói, mẫu câu dễ bị nhận ra là văn AI, từ khoa trương, "nó" cho số nhiều, lặp từ.
- `logic`: liên từ sai quan hệ ("nhưng" nối hai vế cùng chiều, "Tuy nhiên" không có đối lập), khẳng định mạnh hơn bằng chứng, mâu thuẫn với chương khác.
- `trich-dan`: khẳng định thực tế không có `\cite`, trích dẫn thứ cấp, trích đặt sai câu, nguồn chưa có trong `references.bib`.
- `so-lieu`: số không khớp với bảng hoặc file kết quả, làm tròn gây sai, đơn vị, cách viết số (dấu phẩy thập phân).
- `thuat-ngu`: lệch với mục 1 ở trên.
- `cau-truc`: đoạn quá dài cần tách, đoạn một câu, ý lặp, comment nháp còn sót, tham chiếu viết cứng.
- `noi-dung`: phần thiếu hoặc nằm trong comment mà phần hiển thị cần.

Riêng Chương 1, phải kiểm kỹ:
- Mục 1.5 (sáu RQ) và mục 1.6 (Đóng góp) khớp với câu trả lời RQ ở `\section{Kết luận}` Chương 5. RQ5 trên ReVeal là "chưa đủ bằng chứng", không phải "loại trừ lợi ích". "Bỏ đồ thị" ở Chương 5 thực ra chỉ bỏ CPG khỏi B2.
- Mục 1.7 (Bố cục) khớp cấu trúc hiện tại. Chương 4 vừa có thêm mục 4.2 "Điểm khác biệt của LAVE so với các nghiên cứu liên quan". Phần phân loại kiểu lỗ hổng của GRACE ở Chương 2 đã bị comment.
- Các con số: F1-score 62,95% của bộ luôn đoán có lỗ hổng trên split test Devign (nguồn `GRACE/benchmarking/output/constant_nocpg_deltas.json`, khóa `KQConstantNocpg`), ngày OpenAI ngừng gpt-4-0314 và gpt-4-0613, số lần trích dẫn GRACE, các tỷ lệ 20,28% và 10,69%, ngày phát hành Qwen. Dòng comment 74 và 121 đang ghi chú "cần kiểm lại".
- Steenhoek và cộng sự (arXiv 2403.17218) đã dùng cặp trước và sau commit sửa lỗi làm ví dụ minh họa: nếu Chương 1 trình bày cặp ví dụ đối lập như ý tưởng hoàn toàn mới thì phải sửa và trích dẫn `Steenhoek2024ToErr`.

Với mỗi phát hiện, soạn một mục gồm: số thứ tự, số dòng, loại, mức (`cao`, `vua`, `nhe`), tiêu đề ngắn, lời giải thích vì sao sai và sửa thế nào, **chuỗi cũ** chép nguyên văn từ file (xuất hiện đúng một lần) và **chuỗi mới**. Chuỗi mới phải tuân theo mục 0 và 1. Lưu ý chung cho cả chương (không gắn với một câu) dùng số 101, 102… với loại `chung`, dòng 0, không có chuỗi cũ/mới.

## 3. Bước 2: dựng trang so sánh cho người dùng duyệt

Dùng `REPORT-LATEX/review/review_template.html` làm khung (đây là đúng trang đã dùng cho Chương 5). Tạo `REPORT-LATEX/review/chuong1/index.html` bằng cách chép khung và chỉ thay:
- Nội dung khối `<script type="text/plain" id="data">` bằng dữ liệu Chương 1, đúng định dạng:
  ```
  @@ <id>|<dòng>|<loại>|<mức>|<tiêu đề>
  <lời giải thích, nhiều dòng được>
  --
  <chuỗi cũ nguyên văn>
  ++
  <chuỗi mới, để trống nếu là xóa>
  ```
  (mục chỉ có lời giải thích thì bỏ hai dòng `--` và `++`).
- Khối `<script type="text/plain" id="replies">` để trống.
- `<title>`, `<h1>`, đường dẫn file trong phần mô tả, `const TOTAL=` (số dòng của file), `const SECS=` (khoảng dòng của các mục 1.1 đến 1.7), các khóa localStorage `'ch5-review2'` và `'ch5-review'` thành `'ch1-review2'` và `'ch1-review'`, chữ "chương 5" trong thông báo và nút chép.
- Đặt `const SKIPPED=new Set()` và `const tag=''` cho đến khi áp dụng xong.

Trang này chạy ngoài claude.ai, nên `window.claude.use('db')` không có và trang tự lưu vào localStorage. Thêm một nút **"Tải ghi chú (JSON)"** cạnh nút "Chép lựa chọn và ghi chú": khi bấm, tạo Blob JSON dạng `[{id, line, title, status, note, ask}]` từ các biến `st`, `notes`, `asks` rồi tải về tên `ch1_notes.json`. Giữ nguyên mọi tính năng khác: dải bản đồ vị trí, lọc theo loại và mức, xem song song hoặc gộp với diff theo từng từ, ô "Ý kiến của bạn", nút "Sẽ sửa / Bỏ qua", thẻ lật có ô "Bình luận hoặc yêu cầu mới".

Trước khi đưa trang cho người dùng, chạy:
```
python -I REPORT-LATEX/review/tools/check_old_text.py REPORT-LATEX/review/chuong1/index.html REPORT-LATEX/chapters/01_mo_dau.tex
```
Mỗi dòng in ra phải là `count 1` và số dòng khớp. Dòng nào có `<-- CHECK` thì sửa chuỗi cũ cho đúng nguyên văn. Sau đó tách script cuối trang ra file rồi chạy `node --check` và `node REPORT-LATEX/review/tools/smoke.js REPORT-LATEX/review/chuong1/index.html`. Kết quả phải in số thẻ bằng số mục và không lỗi.

Mở trang trong trình duyệt cho người dùng, tóm tắt 5 đến 7 lỗi nặng nhất trong tin nhắn, rồi dừng lại chờ. Người dùng sẽ đánh dấu "Sẽ sửa / Bỏ qua", ghi ý kiến, bấm "Tải ghi chú (JSON)" và đặt file vào `REPORT-LATEX/review/chuong1/ch1_notes.json` (hoặc báo cho bạn đường dẫn).

## 4. Bước 3: áp dụng theo ghi chú

Đọc `ch1_notes.json`. Với từng mục:
- `status` là `skip`: không đụng vào file.
- `status` là `accept`, không có ghi chú: áp dụng đúng chuỗi mới.
- Có ghi chú (`note`) hoặc yêu cầu mới (`ask`): làm theo ghi chú, ghi chú thắng đề xuất gốc. Nếu ghi chú dán sẵn một câu, dùng đúng câu đó, chỉ sửa lỗi hiển nhiên (ví dụ ". nhưng" thành ", nhưng") và báo lại. Nếu ghi chú hỏi, trả lời bằng kiểm chứng thật (đọc file, tính lại số, đọc toàn văn bài báo). Nếu ghi chú mâu thuẫn với chính nó hoặc với một quyết định ở mục 1, không đoán: giữ nguyên file và hỏi lại trên thẻ.
- `status` trống nhưng có ghi chú: coi là chưa duyệt. Chỉ sửa phần ghi chú yêu cầu rõ, còn lại hỏi lại.
- Ghi chú bảo "tìm các chỗ khác trong báo cáo cũng sai như thế": quét cả 5 chương và `main.tex`, sửa từng chỗ, rồi liệt kê lại từng chỗ đã sửa và từng chỗ cố ý giữ (kèm lý do).
- Sửa xong nội dung nào có trong một hình (`REPORT-LATEX/diagrams/<tên>.html`) thì sửa chữ trong file HTML đó, sao lưu `images/<tên>.pdf` cũ, rồi xuất lại bằng `python C:\Users\yungn\.claude\skills\diagram-design\scripts\export_pdf.py diagrams\<tên>.html images\<tên>.pdf`, xem bản PNG để chắc chữ không tràn khung. Nếu không chạy được script này trong Antigravity thì báo người dùng, không tự vẽ lại hình.
- Thêm mục mới vào `references.bib` khi cần, theo kiểu các mục sẵn có (`@misc` với `howpublished = {arXiv preprint arXiv:…}` cho arXiv).

Sau khi sửa, chạy `python -I REPORT-LATEX/review/tools/check_refs.py REPORT-LATEX`. Mọi `\cite` phải có trong `references.bib`, mọi `\ref` phải có `\label`. Chương 4 đang lệch 2 dấu `{}` từ trước (400 so với 398), đó không phải lỗi mới. Rồi xem `git diff -- REPORT-LATEX/chapters/01_mo_dau.tex` để chắc chỉ những câu được duyệt bị đổi.

## 5. Bước 4: thẻ lật phản hồi

Với mỗi mục mà người dùng hỏi, có ghi chú làm bạn sửa khác đề xuất, hoặc bạn thấy cần sửa khác ý người dùng, ghi vào khối `replies` của trang:
```
@@ <id>
<phản hồi: đã làm gì, vì sao, kiểm chứng ra sao, còn gì chưa chắc>
==
<câu đã thực sự ghi vào file, nếu có>
```
Đặt `const SKIPPED=new Set([<các id bỏ qua>])` và thay `const tag=''` bằng dòng gắn nhãn "Đã áp dụng vào file" hoặc "Bỏ qua, file giữ nguyên" (xem cách làm trong `review_template.html` và mặt trước các thẻ). Sửa câu mô tả đầu trang thành: các mục "Sẽ sửa" đã được áp dụng vào file .tex ngày …, chưa biên dịch PDF. Chạy lại `smoke.js`, mở lại trang.

Người dùng có thể ghi tiếp vào ô "Bình luận hoặc yêu cầu mới" rồi xuất JSON lần nữa. Khi đó làm lại bước 3 và 4 chỉ cho các mục có `ask` mới, ghi phản hồi với tiền tố "Lần 2:", "Lần 3:".

## 6. Báo cáo cuối mỗi lượt

Viết ngắn bằng tiếng Việt: đã áp dụng bao nhiêu mục, mục nào bỏ qua, mục nào chưa sửa và vì sao, những chỗ ngoài Chương 1 đã bị sửa theo, kết quả các script kiểm tra, và nhắc rằng chưa biên dịch PDF, chưa commit. Kết thúc bằng một câu hỏi người dùng muốn làm gì tiếp (ví dụ commit).
