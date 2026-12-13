#!/usr/bin/env python3
"""Linter cho slide LaTeX Beamer (dự án SLIDES-LATEX).

Kiểm ba nhóm quy tắc:
  W  dùng từ    : chấm phẩy, số thập phân kiểu Anh trong công thức, từ cấm/từ nên thay, dấu cách thừa
  F  chèn hình  : file hình tồn tại, có kích thước tương đối, có keepaspectratio, không dùng float figure
  S  tạo slide  : frame có tiêu đề, verbatim cần [fragile], quá nhiều chữ/mục, cỡ chữ quá nhỏ,
                  thứ tự \\input, và (tùy chọn) tràn khung từ main.log

Cách chạy (từ thư mục SLIDES-LATEX):
    python tools/lint_slides.py                 # lint mọi file trong main.tex
    python tools/lint_slides.py slides/15_*.tex # lint vài file
    python tools/lint_slides.py --log           # thêm kiểm tràn khung từ main.log
    python tools/lint_slides.py --strict        # cảnh báo cũng làm exit code = 1

Tắt một quy tắc cho một dòng: thêm comment  % lint: ignore W01  (hoặc % lint: ignore để tắt hết).
"""
from __future__ import annotations

import argparse
import glob
import os
import re
import sys
from dataclasses import dataclass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ----------------------------- cấu hình -----------------------------------
MAX_WORDS_PER_FRAME = 90       # quá số chữ này là "wall of text"
MAX_ITEMS_PER_FRAME = 6
MAX_ITEM_DEPTH = 2
MAX_IMG_HEIGHT = 0.75          # phần \textheight tối đa cho một hình
IMAGE_EXTS = ["", ".pdf", ".png", ".jpg", ".jpeg", ".eps"]

# (mẫu regex, gợi ý). Không phân biệt hoa thường, chỉ kiểm phần chữ (ngoài lệnh/toán).
WORD_RULES = [
    (r"\bchúng ta\b", "văn bảo vệ: dùng 'khóa luận' hoặc 'chúng tôi'"),
    (r"\bhoà\b|\bkhoá\b|\bthuỷ\b|\boà\b|\boá\b|\boạ\b|\btuỳ\b|\bquý\b(?=\s)", None),  # xử lý riêng ở W04
    (r"\bvv\b|\bv\.v\.", "tránh 'v.v.', liệt kê đủ hoặc bỏ"),
    (r"\bperformance\b", "dùng 'hiệu năng'"),
    (r"\baccuracy\b", "dùng 'độ chính xác' (hoặc chỉ số cụ thể)"),
    (r"\bbaseline\b", "dùng 'phương pháp đối chứng' hoặc tên cụ thể"),
    (r"\bdataset\b", "dùng 'bộ dữ liệu'"),
    (r"\s!\s|!!", "tránh dấu chấm than trong slide học thuật"),
]
WORD_RULES = [r for r in WORD_RULES if r[1]]

# Kiểu bỏ dấu cũ -> mới (thống nhất kiểu "hóa", "khóa", "thủy"...)
OLD_TONE = {
    "hoà": "hòa", "hoá": "hóa", "hoả": "hỏa", "hoạ": "họa", "khoá": "khóa",
    "toà": "tòa", "toán": None, "thuỷ": "thủy", "tuỳ": "tùy", "loại": None,
    "xoá": "xóa", "đoá": "đóa", "goá": "góa", "uỷ": "ủy", "luỹ": "lũy",
}
OLD_TONE = {k: v for k, v in OLD_TONE.items() if v}

PROSE_ENVS_SKIP = ("verbatim", "lstlisting", "minted", "tikzpicture", "axis")


@dataclass
class Issue:
    path: str
    line: int
    code: str
    level: str  # E | W
    msg: str

    def __str__(self) -> str:
        rel = os.path.relpath(self.path, ROOT)
        return f"{rel}:{self.line}: {self.level} {self.code} {self.msg}"


# ----------------------------- tiện ích -----------------------------------
def strip_comment(line: str) -> str:
    out, i = [], 0
    while i < len(line):
        c = line[i]
        if c == "\\" and i + 1 < len(line):
            out.append(line[i:i + 2]); i += 2; continue
        if c == "%":
            break
        out.append(c); i += 1
    return "".join(out)


def ignored(raw: str, code: str) -> bool:
    m = re.search(r"%\s*lint:\s*ignore(.*)$", raw)
    if not m:
        return False
    codes = m.group(1).split()
    return not codes or code in codes


def math_spans(text: str):
    for m in re.finditer(r"\$(.+?)\$", text):
        yield m.group(1)


def prose_of(text: str) -> str:
    """Bỏ toán, lệnh và tham số tùy chọn, giữ lại chữ hiển thị."""
    t = re.sub(r"\$.+?\$", " ", text)
    t = re.sub(r"\\(begin|end)\{[^}]*\}(\[[^\]]*\])?", " ", t)
    t = re.sub(r"\\(includegraphics|input|label|ref|cite|vspace|hspace|graphicspath|color|textcolor|node|draw|path|fill)\*?(\[[^\]]*\])?(\{[^}]*\})?", " ", t)
    t = re.sub(r"\[[^\]]*=[^\]]*\]", " ", t)           # [key=val]
    t = re.sub(r"\\[a-zA-Z@]+\*?", " ", t)
    t = re.sub(r"[{}\\&]", " ", t)
    return t


def find_image(name: str, gpaths: list[str]) -> bool:
    for base in [""] + gpaths:
        for ext in IMAGE_EXTS:
            if os.path.isfile(os.path.join(ROOT, base, name + ext)):
                return True
    return False


# ----------------------------- quy tắc theo dòng ---------------------------
def lint_lines(path: str, lines: list[str], gpaths: list[str], issues: list[Issue]):
    env_stack: list[str] = []
    for no, raw in enumerate(lines, 1):
        code_line = strip_comment(raw)
        for m in re.finditer(r"\\(begin|end)\{([^}]*)\}", code_line):
            if m.group(1) == "begin":
                env_stack.append(m.group(2))
            elif env_stack and env_stack[-1] == m.group(2):
                env_stack.pop()
        in_code = any(e in ("verbatim", "lstlisting", "minted") for e in env_stack)
        if in_code or not code_line.strip():
            continue

        def add(code, level, msg):
            if not ignored(raw, code):
                issues.append(Issue(path, no, code, level, msg))

        prose = prose_of(code_line)

        # W01 chấm phẩy trong văn
        semi = re.sub(r"\[[^\[\]]*\$[^\[\]]*;[^\[\]]*\]", " ", code_line)  # CI [a; b] hợp lệ
        if ";" in prose_of(semi) and not any(e in PROSE_ENVS_SKIP for e in env_stack):
            add("W01", "W", "dùng dấu chấm phẩy, tách câu hoặc dùng dấu phẩy")
        # W02 số thập phân kiểu Anh trong công thức
        for span in math_spans(code_line):
            bad = [t for t in re.findall(r"(?<![\w.])\d+\.\d+", span) if not re.fullmatch(r"\d{1,3}\.\d{3}", t)]
            if bad:
                add("W02", "W", f"số thập phân '{span.strip()}' dùng dấu chấm, viết {{,}} (vd 0{{,}}05)")
        # W02b số thập phân kiểu Anh trong chữ (bỏ qua tọa độ/tikz/tham số)
        if not any(e in PROSE_ENVS_SKIP for e in env_stack):
            nomath = re.sub(r"\$.+?\$", " ", code_line)
            # chỉ bắt số đứng giữa chữ: trước là khoảng trắng, sau là khoảng trắng/%/dấu câu
            for m in re.finditer(r"(?<=\s)\d+\.\d+(?=[\s%),]|$)", nomath):
                tok = m.group(0)
                if not re.fullmatch(r"\d{1,3}\.\d{3}", tok):  # 9.933 là phân tách nghìn, hợp lệ
                    add("W02", "W", f"số '{tok}' dùng dấu chấm thập phân, dùng dấu phẩy")
        # W03 từ cấm / từ nên thay
        low = prose.lower() if not any(e in PROSE_ENVS_SKIP for e in env_stack) else ""
        low = prose_of(re.sub(r"\{\s*!\s*\}", " ", code_line)).lower() if low else ""
        for pat, hint in WORD_RULES:
            if re.search(pat, low):
                add("W03", "W", f"'{re.search(pat, low).group(0).strip()}': {hint}")
        # W04 kiểu bỏ dấu cũ
        for old, new in OLD_TONE.items():
            if re.search(rf"(?<!\w){old}(?!\w)", low):
                add("W04", "W", f"'{old}' -> '{new}' (thống nhất kiểu bỏ dấu mới)")
        # W05 khoảng trắng trước dấu câu
        nomath = re.sub(r"\$.+?\$", "X", code_line)
        if re.search(r"[^\s&\{}\]\[] +[,:](\s|$)", nomath):
            add("W05", "W", "có dấu cách trước dấu câu")
        if raw.rstrip("\n") != raw.rstrip("\n").rstrip():
            add("W06", "W", "dấu cách thừa cuối dòng")

        # F01..F04 chèn hình
        for m in re.finditer(r"\\includegraphics(\[([^\]]*)\])?\{([^}]*)\}", code_line):
            opts, name = (m.group(2) or ""), m.group(3)
            if not find_image(name, gpaths):
                add("F01", "E", f"không tìm thấy hình '{name}' trong graphicspath")
            is_logo = "logo" in name.lower()
            if not re.search(r"(width|height)\s*=", opts):
                add("F02", "E", f"hình '{name}' không đặt width/height")
            elif not is_logo and not re.search(r"\\(textwidth|textheight|linewidth|columnwidth|paperwidth)", opts):
                add("F03", "W", f"hình '{name}' dùng kích thước tuyệt đối, nên theo \\textwidth/\\textheight")
            if re.search(r"width\s*=", opts) and re.search(r"height\s*=", opts) and "keepaspectratio" not in opts:
                add("F04", "E", f"hình '{name}' đặt cả width và height nhưng thiếu keepaspectratio")
            h = re.search(r"height\s*=\s*([\d.]+)\\textheight", opts)
            if h and float(h.group(1)) > MAX_IMG_HEIGHT:
                add("F05", "W", f"hình '{name}' cao {h.group(1)}\\textheight, dễ tràn khi có tiêu đề/chữ")
        if re.search(r"\\begin\{(figure|table)\*?\}", code_line):
            add("F06", "W", "không dùng float figure/table trong beamer, dùng \\centering hoặc center")
        if re.search(r"\\tiny\b", code_line):
            add("S07", "W", "\\tiny quá nhỏ khi chiếu, rút gọn nội dung hoặc tách slide")


# ----------------------------- quy tắc theo frame --------------------------
FRAME_RE = re.compile(r"\\begin\{frame\}(?P<opt>\[[^\]]*\])?(?P<title>\{.*)?")


def lint_frames(path: str, lines: list[str], issues: list[Issue]):
    i = 0
    while i < len(lines):
        m = FRAME_RE.search(strip_comment(lines[i]))
        if not m:
            i += 1; continue
        start = i
        j = i
        while j < len(lines) and "\\end{frame}" not in strip_comment(lines[j]):
            j += 1
        body = lines[start:j + 1]
        text = "".join(strip_comment(l) + "\n" for l in body)
        opts = m.group("opt") or ""
        raw0 = lines[start]

        def add(code, level, msg, line=start + 1):
            if not ignored(raw0, code):
                issues.append(Issue(path, line, code, level, msg))

        plain = "plain" in opts
        if not plain and not m.group("title") and "\\frametitle" not in text:
            add("S01", "E", "frame không có tiêu đề")
        if m.group("title"):
            title = re.sub(r"\\[a-zA-Z]+|[{}$]", "", m.group("title"))
            if len(title.strip()) > 75:
                add("S02", "W", f"tiêu đề dài {len(title.strip())} ký tự, dễ xuống dòng ở header")
        if re.search(r"\\begin\{(verbatim|lstlisting|minted)\}|\\verb\W", text) and "fragile" not in opts:
            add("S03", "E", "có verbatim/\\verb nhưng frame thiếu [fragile]")
        if not plain and "t" not in re.split(r"[,\[\]\s]+", opts) and "c" not in re.split(r"[,\[\]\s]+", opts):
            add("S04", "W", "nên dùng [t] để nội dung canh trên như các frame khác")

        # đếm chữ ngoài tikz/code
        prose_lines, stack = [], []
        for l in body:
            s = strip_comment(l)
            for mm in re.finditer(r"\\(begin|end)\{([^}]*)\}", s):
                if mm.group(1) == "begin": stack.append(mm.group(2))
                elif stack: stack.pop()
            if not any(e in PROSE_ENVS_SKIP for e in stack):
                prose_lines.append(s)
        words = re.findall(r"[^\W\d_]{2,}", prose_of(" ".join(prose_lines)))
        if len(words) > MAX_WORDS_PER_FRAME:
            add("S05", "W", f"{len(words)} chữ ngoài hình (>{MAX_WORDS_PER_FRAME}), thay bằng hình/bảng/ký hiệu hoặc tách slide")
        items = len(re.findall(r"\\item\b", text))
        if items > MAX_ITEMS_PER_FRAME:
            add("S06", "W", f"{items} gạch đầu dòng (>{MAX_ITEMS_PER_FRAME}), gom nhóm hoặc tách slide")
        depth = cur = 0
        for mm in re.finditer(r"\\(begin|end)\{(itemize|enumerate)\}", text):
            cur += 1 if mm.group(1) == "begin" else -1
            depth = max(depth, cur)
        if depth > MAX_ITEM_DEPTH:
            add("S08", "W", f"danh sách lồng {depth} cấp (>{MAX_ITEM_DEPTH})")
        i = j + 1


# ----------------------------- quy tắc dự án -------------------------------
def lint_main(main: str, issues: list[Issue]) -> tuple[list[str], list[str]]:
    src = open(main, encoding="utf-8").read()
    gp = re.search(r"\\graphicspath\{(.*)\}", src)
    gpaths = re.findall(r"\{([^{}]*)\}", gp.group(1)) if gp else []
    inputs = []
    for no, l in enumerate(src.splitlines(), 1):
        m = re.match(r"\s*\\input\{([^}]*)\}", strip_comment(l))
        if m:
            p = os.path.join(ROOT, m.group(1) + ("" if m.group(1).endswith(".tex") else ".tex"))
            if not os.path.isfile(p):
                issues.append(Issue(main, no, "S09", "E", f"\\input tới file không tồn tại: {m.group(1)}"))
            inputs.append(p)
    nums = [int(n) for n in (re.match(r"(\d+)_", os.path.basename(p)) and re.match(r"(\d+)_", os.path.basename(p)).group(1) for p in inputs) if n]
    if nums != sorted(nums):
        issues.append(Issue(main, 1, "S10", "W", "thứ tự \\input không theo số thứ tự file slide"))
    for f in glob.glob(os.path.join(ROOT, "slides", "*.tex")):
        if os.path.abspath(f) not in map(os.path.abspath, inputs):
            issues.append(Issue(f, 1, "S11", "W", "file slide không được \\input trong main.tex"))
    return gpaths, [p for p in inputs if os.path.isfile(p)]


def lint_log(log: str, issues: list[Issue]):
    if not os.path.isfile(log):
        issues.append(Issue(log, 1, "L00", "W", "chưa có main.log, build trước rồi chạy --log")); return
    text = open(log, encoding="utf-8", errors="replace").read()
    cur_file = "main.log"
    for m in re.finditer(r"\((?:\./)?(slides/[^\s()]+\.tex)|Overfull \\([hv])box \(([\d.]+)pt too (?:wide|high)\)[^\n]*?lines? (\d+)", text):
        if m.group(1):
            cur_file = m.group(1); continue
        kind, pt, line = m.group(2), float(m.group(3)), int(m.group(4))
        if pt < 1.0:
            continue
        level = "E" if (kind == "v" or pt > 10) else "W"
        what = "tràn dọc (nội dung chạm footer)" if kind == "v" else "tràn ngang"
        issues.append(Issue(os.path.join(ROOT, cur_file), line, "L01", level, f"{what} {pt:.1f}pt"))
    if "Label(s) may have changed" in text or "Rerun" in text:
        issues.append(Issue(log, 1, "L02", "W", "cần build thêm một lượt (header TikZ remember picture, số trang)"))


# ----------------------------- main ---------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*")
    ap.add_argument("--log", action="store_true", help="kiểm thêm tràn khung từ main.log")
    ap.add_argument("--strict", action="store_true", help="cảnh báo cũng tính là lỗi")
    ap.add_argument("--only", help="chỉ hiện các mã, vd W01,F04")
    a = ap.parse_args()

    issues: list[Issue] = []
    main_tex = os.path.join(ROOT, "main.tex")
    gpaths, inputs = lint_main(main_tex, issues)
    files = [os.path.abspath(f) for pat in a.files for f in glob.glob(pat)] if a.files else inputs
    for f in files:
        lines = open(f, encoding="utf-8").read().splitlines()
        lint_lines(f, lines, gpaths, issues)
        lint_frames(f, lines, issues)
    if a.log:
        lint_log(os.path.join(ROOT, "main.log"), issues)
    if a.files:
        keep = set(files)
        issues = [x for x in issues if os.path.abspath(x.path) in keep]
    if a.only:
        codes = set(a.only.split(","))
        issues = [x for x in issues if x.code in codes]

    issues.sort(key=lambda x: (x.path, x.line, x.code))
    for x in issues:
        print(x)
    ne = sum(x.level == "E" for x in issues); nw = len(issues) - ne
    print(f"\n{len(files)} file, {ne} lỗi, {nw} cảnh báo")
    return 1 if ne or (a.strict and nw) else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
