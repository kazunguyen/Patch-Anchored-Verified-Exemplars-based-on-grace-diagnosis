# Mã nguồn các sơ đồ

**Tiếng Việt** | [English](README.en.md)

[README gốc](../../README.md) · [Hình dùng trong báo cáo](../images/README.md)

Mỗi sơ đồ là một tệp HTML tự chứa (SVG nhúng), vẽ theo quy chuẩn của skill `diagram-design`
(thư mục cài skill trên máy, ký hiệu `<diagram-design>` trong các lệnh bên dưới). LaTeX không đọc HTML mà đọc bản PDF vector
cùng tên trong `../images/`. Muốn sửa sơ đồ: sửa HTML ở đây, xuất lại PDF, rồi build báo cáo.

| Sơ đồ (HTML) | PDF dùng trong báo cáo | Nơi dùng |
|---|---|---|
| `grace_module_truy_xuat.html` | `images/grace_module_truy_xuat.pdf` | 2.2.4, module truy xuất ví dụ |
| `grace_module_cpg.html` | `images/grace_module_cpg.pdf` | 2.2.4, module trích xuất CPG |
| `grace_module_prompt.html` | `images/grace_module_prompt.pdf` | 2.2.4, module gọi LLM |
| `grace_quy_trinh.html` | `images/grace_quy_trinh.pdf` | 2.2.4, quy trình huấn luyện và kiểm thử |
| `grace_arm_prompt.html` | `images/grace_arm_prompt.pdf` | 5.1, cách tính điểm của một arm |
| `grace_b3_pool.html` | `images/grace_b3_pool.pdf` | 5.1, pool cặp demo của B3 |
| `grace_b3_demo.html` | `images/grace_b3_demo.pdf` | 5.1, khối demo của B3 |
| `cbdf_pipeline.html` | `images/cbdf_pipeline.pdf` | 4.3, kiến trúc tổng quan của CB-df-gated |
| `cbdf_lamsach.html` | `images/cbdf_lamsach.pdf` | 4.4, quy trình làm sạch kho cặp lỗi–vá |
| `cbdf_prompt.html` | `images/cbdf_prompt.pdf` | 4.6, bố cục prompt của B2, P0-df và CB-df-gated |

## Xuất lại PDF

Cần Python và Playwright (`pip install playwright`, `playwright install chromium`). Từ thư mục
`REPORT-LATEX-CLEAN-DF`, thay `<ten>` bằng tên sơ đồ:

```powershell
python <diagram-design>\scripts\export_pdf.py diagrams\<ten>.html images\<ten>.pdf
```

Kiểm tra lỗi bố cục trước khi xuất:

```powershell
python <diagram-design>\scripts\self_check.py diagrams\<ten>.html
python <diagram-design>\scripts\verify_geometry.py diagrams\<ten>.html
```
