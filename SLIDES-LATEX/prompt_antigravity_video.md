# Nhiệm vụ: chép lại bài nói thử bảo vệ khóa luận từ video, lọc ra phần tôi thực sự muốn nói, kèm timestamp

## Đầu vào

- **Video:** `D:\Users\yungq\Videos\Screen Recordings\20261213_144348.mkv`. Đây là video quay màn hình, nói tiếng Việt. Trong video tôi vừa nói thử bài trình bày bảo vệ, vừa dừng lại sửa script, rồi nói lại đoạn vừa sửa.
- **Script tôi đã chốt:** `D:\Graduation-Project\SLIDES-LATEX\script_rut_gon.md`. Script chia theo các mục `### Trang N -- <tiêu đề>`; lời nói nằm trong các dòng bắt đầu bằng `>`. File này chỉ dùng để đối chiếu, **không được sửa**.
- **Slide:** `D:\Graduation-Project\SLIDES-LATEX\main.pdf` (23 trang). Dùng để nhận ra đang nói trang nào khi slide xuất hiện trong video (số trang ở góc phải dưới, dạng `N / 23`).

## Cách làm

1. **Chép lời nói.** Trích âm thanh ra thư mục tạm, không ghi vào thư mục khóa luận. Ví dụ: `ffmpeg -i "<video>" -vn -ac 1 -ar 16000 audio.wav`. Chép lại nguyên văn toàn bộ lời nói tiếng Việt, gắn timestamp `[mm:ss]` cho mỗi câu hoặc mỗi đoạn ngắn. Khi cần, xem khung hình để biết tôi đang ở slide nào hay đang sửa script.

2. **Phân loại từng đoạn.**
   - **NÓI THỬ:** tôi đang trình bày như trước hội đồng.
   - **NGOÀI LỀ:** tôi lẩm bẩm khi sửa script, tự nhận xét (kiểu "sai rồi", "nói lại"), hoặc đoạn im lặng dài, tiếng gõ phím.

3. **Khi một đoạn được nói nhiều lần, chọn lần nói cuối làm bản chính.**
   - Các lần trước chỉ ghi timestamp, không chép lại. Ngoại lệ: lần trước có câu hay mà lần cuối bị mất thì chép riêng câu đó.
   - Đối chiếu với script. Nếu lần nói cuối lệch script nhiều hơn một lần nói trước, vẫn lấy lần cuối nhưng ghi chú rõ.

4. **Gán mỗi đoạn NÓI THỬ vào đúng `Trang N` trong script.** Trang mục lục (2, 6, 10, 16, 20) thường không có lời nói.

5. **Giữ nguyên văn.**
   - Giữ mọi lời dẫn, câu chuyển và từ đệm có nghĩa, như "thì", "ạ", "tiếp theo đây", "như các thầy cô có thể thấy". Tôi cần chính những câu này để bổ sung vào script.
   - Chỉ bỏ tiếng ậm ừ vô nghĩa ("ờ", "ừm", "à"). Nếu một chỗ có rất nhiều tiếng ậm ừ, đánh dấu `[ậm ừ nhiều]`.
   - Không sửa lỗi, không diễn đạt lại, không tóm tắt. Số liệu, tên riêng và thuật ngữ ghi đúng như tôi đã đọc, kể cả khi tôi đọc sai.

6. **Chỗ nghe không rõ:** ghi `[không rõ mm:ss]`, kèm phỏng đoán trong ngoặc vuông có dấu hỏi, ví dụ `[đảo nhãn?]`. Các thuật ngữ hay gặp để đối chiếu khi nghe: GRACE, LAVE, PQVE, LAVE-47, SUP-LR, SRC-34, Qwen3-Coder, Devign, ReVeal, AUROC, AP, MCC, logit, In-context Learning, CPG, B0, B1, B2, B3.

## Đầu ra

Tạo **đúng một file** `D:\Graduation-Project\SLIDES-LATEX\video_noi_thu_20261213.md`, theo cấu trúc sau:

```
# Bài nói thử 2026-12-13 (video 20261213_144348.mkv)

- Độ dài video: ...
- Tổng thời lượng phần nói thử (cộng các lần nói cuối của mọi trang): ...
- Tốc độ nói ước tính: ... âm tiết/phút

## Trang N -- <tiêu đề như trong script>

**Lần nói cuối:** [mm:ss–mm:ss] (... giây)
> [mm:ss] câu nguyên văn ...
> [mm:ss] ...

**Các lần nói trước:** [mm:ss–mm:ss], [mm:ss–mm:ss] (hoặc "không có")

**Lệch so với script:**
- Có trong lời nói, không có trong script (thường là lời dẫn, câu chuyển): "..." [mm:ss]
- Có trong script, tôi bỏ qua khi nói: "..."
- Nói khác script (từ, số liệu, thuật ngữ): nói "..." / script ghi "..." [mm:ss]
```

Cuối file thêm ba mục:

- `## Đoạn ngoài lề đáng chú ý`: những câu tôi tự nhận xét khi sửa, như "chỗ này phải nói là ...", kèm timestamp. Đó có thể là ý tôi muốn sửa.
- `## Chỗ không chắc chắn`: liệt kê mọi chỗ bạn không chắc, như nghe không rõ, không biết đang ở trang nào, hay không biết lần nào là lần tôi chốt.
- `## Bảng tổng`: các cột Trang | thời lượng lần nói cuối | số lần nói.

## Ràng buộc

- Không sửa script, không sửa slide, không tạo thêm file nào trong thư mục `D:\Graduation-Project`, ngoài file đầu ra ở trên.
- Không bịa lời nói. Câu nào không nghe được thì ghi là không nghe được.
