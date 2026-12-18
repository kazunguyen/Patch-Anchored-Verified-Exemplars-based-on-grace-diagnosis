# Hình ảnh khóa luận

**Tiếng Việt** | [English](README.en.md)

[README gốc](../../README.md) · [Mã nguồn các sơ đồ](../diagrams/README.md)

Logo UET (1200 x 1200 px) được tải lên gốc dự án letX với tên `UET_VNU_logo_highres.png`.
Bản sao trong repository: [`REPORT-LATEX/UET_VNU_logo_highres.png`](../UET_VNU_logo_highres.png).

Nguồn tải: https://cdn.haitrieu.com/wp-content/uploads/2021/10/Logo-DH-Cong-Nghe-UET.png
Trang nguồn: https://haitrieu.com/blogs/vector-logo-truong-dai-hoc-cong-nghe-uet/

`cover.tex` gọi ảnh trực tiếp bằng `\includegraphics`. Không dùng `\IfFileExists`, vì trên letX
lệnh này không nhận ra tệp đã tải lên và sẽ luôn rơi về nhánh dự phòng.

## Hình sơ đồ và biểu đồ bổ sung

- Các sơ đồ kiến trúc và luồng xử lý được xuất từ mã nguồn HTML bằng quy trình tại [../diagrams/README.md](../diagrams/README.md).
- Hai biểu đồ định lượng Chương 5 (`ch5_pilot_auroc.pdf` và `ch5_test_ci.pdf`) được sinh bằng matplotlib từ số liệu trong `GRACE_CalibratedRAG/clean_contrastive_df/output/cb_pilot_evaluation.json`, `GRACE_CalibratedRAG/pilot/output/pilot_evaluation_report.json` và `GRACE_CalibratedRAG/full_test/output/full_test_evaluation.json`:

```bash
python diagrams/ch5_charts.py images
```
