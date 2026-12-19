"""Tiện ích dùng chung cho demo PAVE.

- Gọi Ollama `qwen3.5:4b` (bỏ qua proxy) và đọc logprob của token "1" / "0" ở vị trí đầu tiên.
- In tiêu đề, bảng, khung prompt rõ ràng trên terminal.
- Lưu/đọc phiên demo (demo/output/session.json) và toàn văn prompt (demo/output/prompts/).
- Đường dẫn tới dữ liệu đóng băng và kết quả đã khóa của báo cáo (chỉ đọc, không ghi).
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
import urllib.request
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence

# ---------------------------------------------------------------- đường dẫn
DEMO = Path(__file__).resolve().parent
REPO = DEMO.parent
GRACE = REPO / "GRACE"
CALRAG = REPO / "GRACE_CalibratedRAG"
FREEZE = GRACE / "output/research_freeze_20261101"
INPUTS = GRACE / "output/frozen_inputs/inputs.parquet"
BANK = GRACE / "output/local_full/donor_bank/{ds}_new_bank.jsonl"
EMB = GRACE / "output/local_full/{ds}/embedding_cache/{split}"
import platform

IS_WSL = os.name != "nt" and "microsoft" in platform.release().lower()
# CPG của split test nằm ngoài repo (tệp > 100 MB). Trên WSL ổ D: được gắn ở /mnt/d.
_CPG_SUB = "Graduation-Project/GRACE/output/local_full/cpg_recovered_joern_final_20261031"
DEFAULT_CPG_ROOT = Path(os.environ.get("PAVE_CPG_ROOT") or
                        (("D:/" if os.name == "nt" else "/mnt/d/") + _CPG_SUB))
OUT = DEMO / "output"
PROMPTS = OUT / "prompts"
SESSION = OUT / "session.json"

for p in (GRACE / "shared/diagnostic_kit/src", GRACE / "shared/kaggle_workflow", GRACE / "B3v2",
          CALRAG / "clean_contrastive_df/scripts", CALRAG / "rule_review"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

DEMO_MODEL = os.environ.get("PAVE_DEMO_MODEL", "qwen3.5:4b")
# Tokenizer Qwen3-Coder đã có trong cache Hugging Face: không cần mạng.
os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_VERBOSITY", "error")
REPORT_MODEL = "Qwen3-Coder-30B-A3B (Q4_K_M)"

# ---------------------------------------------------------------- in ấn
if os.name == "nt":
    os.system("")  # bật mã màu ANSI trên console Windows
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

C = {"b": "\033[1m", "dim": "\033[2m", "red": "\033[31m", "grn": "\033[32m", "yel": "\033[33m",
     "blu": "\033[34m", "mag": "\033[35m", "cyn": "\033[36m", "x": "\033[0m"}
W = 100


def color(text: Any, *styles: str) -> str:
    return "".join(C[s] for s in styles) + str(text) + C["x"]


def banner(title: str, sub: str = "") -> None:
    print()
    print(color("=" * W, "cyn"))
    print(color(f"  {title}", "b", "cyn"))
    if sub:
        print(color(f"  {sub}", "dim"))
    print(color("=" * W, "cyn"))


def section(title: str) -> None:
    print()
    print(color(f"--- {title} " + "-" * max(0, W - 5 - len(title)), "b", "yel"))


def info(msg: str) -> None:
    print(f"  {color('[i]', 'blu')} {msg}")


def ok(msg: str) -> None:
    print(f"  {color('[OK]', 'grn')} {msg}")


def warn(msg: str) -> None:
    print(f"  {color('[CẢNH BÁO]', 'yel', 'b')} {msg}")


def fail(msg: str) -> None:
    print(f"  {color('[LỖI]', 'red', 'b')} {msg}")


def kv(pairs: Sequence[tuple], width: int = 38) -> None:
    for k, v in pairs:
        print(f"  {str(k):<{width}} : {v}")


def _vis_len(s: str) -> int:
    import re
    return len(re.sub(r"\033\[[0-9;]*m", "", s))


def table(headers: Sequence[str], rows: Iterable[Sequence[Any]]) -> None:
    rows = [[str(c) for c in r] for r in rows]
    widths = [max([_vis_len(h)] + [_vis_len(r[i]) for r in rows]) for i, h in enumerate(headers)]
    line = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    pad = lambda s, w: s + " " * (w - _vis_len(s))
    print("  " + line)
    print("  | " + " | ".join(color(pad(h, w), "b") for h, w in zip(headers, widths)) + " |")
    print("  " + line.replace("-", "="))
    for r in rows:
        print("  | " + " | ".join(pad(c, w) for c, w in zip(r, widths)) + " |")
    print("  " + line)


def show_text(title: str, text: str, max_chars: int = 0) -> None:
    """In một khối văn bản (mã nguồn, prompt) trong khung, có thể rút gọn khi max_chars > 0."""
    shown = text
    cut = max_chars and len(text) > max_chars
    if cut:
        head = text[: max_chars // 2]
        tail = text[-max_chars // 2:]
        shown = head + f"\n\n... [rút gọn {len(text) - max_chars:,} ký tự trên màn hình; toàn văn trong tệp] ...\n\n" + tail
    print(color(f"  ┌─ {title} " + "─" * max(0, W - 6 - len(title)), "mag"))
    for line in shown.splitlines():
        print(color("  │ ", "mag") + line)
    print(color("  └" + "─" * (W - 3), "mag"))


def pause(enabled: bool, msg: str = "Nhấn Enter để tiếp tục...") -> None:
    if enabled:
        try:
            input(color(f"\n  >>> {msg}", "dim"))
        except EOFError:
            pass


# ---------------------------------------------------------------- phiên demo
def save_session(data: Dict[str, Any]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    SESSION.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_session() -> Dict[str, Any]:
    if not SESSION.is_file():
        fail(f"Chưa có phiên demo ({SESSION}). Hãy chạy Bước 1: python demo/step1_sample_test.py")
        sys.exit(2)
    return json.loads(SESSION.read_text(encoding="utf-8"))


def save_json(name: str, data: Any) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / name
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path


def load_json(name: str) -> Any:
    path = OUT / name
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def save_prompt(name: str, text: str) -> Path:
    PROMPTS.mkdir(parents=True, exist_ok=True)
    path = PROMPTS / f"{name}.txt"
    path.write_text(text, encoding="utf-8")
    return path


def rel(path: Path) -> str:
    try:
        return str(Path(path).resolve().relative_to(REPO))
    except ValueError:
        return str(path)


# ---------------------------------------------------------------- đọc dữ liệu
def read_jsonl(path: Path) -> List[Dict[str, Any]]:
    with Path(path).open(encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def find_jsonl(path: Path, target_id: str, key: str = "id") -> Optional[Dict[str, Any]]:
    """Đọc streaming từng dòng, trả về bản ghi đầu tiên có key == target_id (không nạp cả tệp)."""
    path = Path(path)
    if not path.is_file():
        return None
    needle = f'"{key}": "{target_id}"'
    needle2 = f'"{key}":"{target_id}"'
    with path.open(encoding="utf-8") as f:
        for line in f:
            if needle in line or needle2 in line:
                rec = json.loads(line)
                if str(rec.get(key)) == target_id:
                    return rec
    return None


def load_bank(ds: str) -> Dict[str, Dict[str, Any]]:
    return {r["id"]: r for r in read_jsonl(Path(str(BANK).format(ds=ds)))}


def locked_score(path: Path, target_id: str) -> Optional[float]:
    rec = find_jsonl(path, target_id)
    if rec is None:
        return None
    s = rec.get("s")
    return float(s) if s is not None else None


# ---------------------------------------------------------------- tokenizer báo cáo
@lru_cache(maxsize=1)
def token_counter():
    """Tokenizer chính xác của Qwen3-Coder (như khi dựng prompt cho báo cáo); nếu không có thì đếm xấp xỉ."""
    from grace_diag.token_budget import TokenCounter
    lock = json.loads((GRACE / "shared/kaggle_workflow/inference_runtime_lock.json").read_text(encoding="utf-8"))
    tok = lock["tokenizer"]
    counter = None
    try:
        counter = TokenCounter(tok["repo"], revision=tok["revision"])
    except Exception as exc:
        first_error = exc
        # Cache Hugging Face có thể thiếu tệp (ví dụ config.json trong WSL): nạp thẳng từ một snapshot đủ tệp,
        # đúng revision đã khóa, trong cache của Linux/WSL hoặc của Windows (/mnt/c/Users/*/.cache).
        snap = "hub/models--" + tok["repo"].replace("/", "--") + "/snapshots/" + tok["revision"]
        roots = [Path(os.environ["HF_HOME"])] if os.environ.get("HF_HOME") else []
        roots += [Path.home() / ".cache/huggingface"]
        if IS_WSL:
            roots += sorted(Path("/mnt/c/Users").glob("*/.cache/huggingface"))
        for root in roots:
            d = root / snap
            if all((d / f).is_file() for f in ("config.json", "tokenizer.json", "tokenizer_config.json")):
                try:
                    counter = TokenCounter(str(d))
                    info(f"Nạp tokenizer {tok['repo']}@{tok['revision'][:7]} từ {d}")
                    break
                except Exception:
                    continue
        if counter is None:
            warn(f"Không nạp được tokenizer {tok['repo']} ({first_error}); dùng đếm token xấp xỉ.")
            counter = TokenCounter(None)
    if counter.approx:
        warn("Đang đếm token xấp xỉ: cắt cụt có thể khác prompt của báo cáo.")
    counter.count = lru_cache(maxsize=100000)(counter.count)
    return counter


# ---------------------------------------------------------------- Ollama
_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))  # bỏ qua HTTP(S)_PROXY
# Cầu WSL -> Windows: curl.exe của Windows chạy trong mạng của Windows nên gọi được Ollama đang nghe ở
# 127.0.0.1:11434 trên Windows, không cần đổi OLLAMA_HOST hay tường lửa.
WIN_CURL = Path("/mnt/c/Windows/System32/curl.exe")
WIN_BRIDGE = "windows-curl://127.0.0.1:11434"


def _http(base: str, path: str, body: Optional[Dict[str, Any]] = None, timeout: int = 10) -> Dict[str, Any]:
    """GET (body=None) hoặc POST JSON tới Ollama, trực tiếp hoặc qua cầu curl.exe của Windows."""
    if base == WIN_BRIDGE:
        import subprocess
        cmd = [str(WIN_CURL), "-s", "-S", "--noproxy", "*", "--max-time", str(timeout)]
        if body is not None:
            cmd += ["-H", "Content-Type: application/json", "--data-binary", "@-"]
        cmd.append("http://127.0.0.1:11434" + path)
        r = subprocess.run(cmd, input=json.dumps(body).encode("utf-8") if body is not None else None,
                           capture_output=True, timeout=timeout + 15)
        if r.returncode != 0:
            raise RuntimeError(f"curl.exe lỗi {r.returncode}: {r.stderr.decode('utf-8', 'replace').strip()}")
        return json.loads(r.stdout.decode("utf-8"))
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(base + path, data=data, headers={"Content-Type": "application/json"})
    with _OPENER.open(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    e = math.exp(x)
    return e / (1.0 + e)


def ollama_score(prompt: str, model: str = DEMO_MODEL, timeout: int = 900) -> Dict[str, Any]:
    """Gọi Ollama một token, đọc logprob của "1" và "0" trong top-20, tính p = sigmoid(z1 - z0)."""
    body = {
        "model": model, "prompt": prompt, "think": False, "logprobs": True, "top_logprobs": 20,
        "stream": False, "options": {"temperature": 0.0, "num_predict": 1},
    }
    base = ollama_base(model)
    if base is None:
        return {"ok": False, "error": f"không tìm thấy Ollama nào có mô hình {model}", "elapsed_s": 0.0}
    t0 = time.time()
    try:
        data = _http(base, "/api/generate", body, timeout=timeout)
    except Exception as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}", "elapsed_s": time.time() - t0}
    elapsed = time.time() - t0
    lps = data.get("logprobs") or []
    if not lps:
        return {"ok": False, "error": "Ollama không trả logprobs (kiểm tra phiên bản Ollama)", "elapsed_s": elapsed}
    top = lps[0].get("top_logprobs") or []
    found: Dict[str, float] = {}
    for t in top:
        tok = str(t.get("token", "")).strip()
        if tok in ("0", "1") and tok not in found:
            found[tok] = float(t["logprob"])
    warning = None
    floor = min(float(t["logprob"]) for t in top) if top else -100.0
    for tok in ("1", "0"):
        if tok not in found:
            # Token không nằm trong top-20: logprob thật nhỏ hơn mức thấp nhất của top-20.
            found[tok] = floor
            warning = (warning + "; " if warning else "") + (
                f'token "{tok}" không có trong top-20, dùng cận trên logprob = {floor:.3f}')
    z1, z0 = found["1"], found["0"]
    return {
        "ok": True, "logprob_1": z1, "logprob_0": z0, "p": sigmoid(z1 - z0),
        "first_token": lps[0].get("token"), "elapsed_s": elapsed, "warning": warning,
        "prompt_eval_count": data.get("prompt_eval_count"),
    }


def _norm_url(u: str) -> str:
    u = u.strip().rstrip("/")
    if not u.startswith(("http://", "https://")):
        u = "http://" + u
    if u.count(":") == 1:  # chưa có cổng
        u += ":11434"
    return u.replace("://0.0.0.0", "://127.0.0.1")


def _windows_host_ips() -> List[str]:
    """Trong WSL2 (mạng NAT), máy Windows là default gateway và thường cũng là nameserver."""
    ips: List[str] = []
    try:
        for line in Path("/proc/net/route").read_text().splitlines()[1:]:
            f = line.split()
            if len(f) > 2 and f[1] == "00000000":
                g = int(f[2], 16)
                ips.append(".".join(str((g >> s) & 255) for s in (0, 8, 16, 24)))
    except OSError:
        pass
    try:
        for line in Path("/etc/resolv.conf").read_text().splitlines():
            if line.startswith("nameserver"):
                ips.append(line.split()[1])
    except OSError:
        pass
    return [ip for i, ip in enumerate(ips) if ip not in ips[:i] and not ip.startswith("127.")]


def ollama_candidates() -> List[str]:
    cands = [os.environ.get("PAVE_OLLAMA_URL"), os.environ.get("OLLAMA_HOST"), "http://127.0.0.1:11434"]
    if IS_WSL:
        cands += [f"http://{ip}:11434" for ip in _windows_host_ips()]
    out: List[str] = []
    for c in cands:
        if c and _norm_url(c) not in out:
            out.append(_norm_url(c))
    if IS_WSL and WIN_CURL.is_file():
        out.append(WIN_BRIDGE)
    return out


def _tags(base: str) -> Optional[List[str]]:
    try:
        return [m["name"] for m in _http(base, "/api/tags", timeout=2).get("models", [])]
    except Exception:
        return None


_BASE: Dict[str, Optional[str]] = {}


def ollama_base(model: str = DEMO_MODEL) -> Optional[str]:
    """Ollama đầu tiên (theo thứ tự ứng viên) đã có mô hình demo."""
    if model not in _BASE:
        _BASE[model] = next((b for b in ollama_candidates() if model in (_tags(b) or [])), None)
    return _BASE[model]


def ollama_check(model: str = DEMO_MODEL) -> bool:
    base = ollama_base(model)
    if base:
        if base == WIN_BRIDGE:
            where = "Ollama trên Windows (gọi từ WSL qua curl.exe của Windows)"
        elif IS_WSL:
            where = "Ollama trong WSL" if base.startswith("http://127.") else "Ollama trên Windows"
        else:
            where = "Ollama cục bộ"
        ok(f"{where} tại {base} sẵn sàng, mô hình demo: {model} (gọi trực tiếp, bỏ qua proxy)")
        return True
    fail(f"Không tìm thấy Ollama nào có mô hình {model}. Đã thử:")
    for b in ollama_candidates():
        t = _tags(b)
        print(f"      {b:<32} -> " + ("không kết nối được" if t is None else f"có {len(t)} mô hình: {t[:6]}"))
    if IS_WSL:
        print("      Cách 1: cho WSL gọi Ollama trên Windows (đã có mô hình, có GPU): trên Windows đặt biến môi trường\n"
              "              OLLAMA_HOST=0.0.0.0, khởi động lại Ollama, rồi chạy lại demo (tự dò IP của Windows).\n"
              f"      Cách 2: dùng Ollama trong WSL: `ollama pull {model}` (chạy CPU, chậm hơn).\n"
              "      Hoặc chỉ định thẳng: export PAVE_OLLAMA_URL=http://<ip>:11434")
    else:
        print(f"      Hãy chạy `ollama serve` và `ollama pull {model}`.")
    return False


def verdict(p: Optional[float], tau: Optional[float]) -> str:
    if p is None or tau is None:
        return "-"
    return "Vulnerable" if p >= tau else "Non-vulnerable"


def mark(pred: str, truth: int) -> str:
    if pred == "-":
        return "-"
    good = (pred == "Vulnerable") == (truth == 1)
    return color("ĐÚNG", "grn", "b") if good else color("SAI", "red", "b")


def fmt_p(p: Optional[float]) -> str:
    if p is None:
        return "-"
    return f"{p:.4f}" if p >= 1e-4 else f"{p:.2e}"


LABEL_WORD_EN = {1: "Vulnerable", 0: "Non-vulnerable", None: "không"}
LABEL_VI = {1: "1 = Vulnerable (có lỗ hổng)", 0: "0 = Non-vulnerable (không có lỗ hổng)"}
