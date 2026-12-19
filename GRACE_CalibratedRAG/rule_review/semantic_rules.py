#!/usr/bin/env python3
"""Deterministic rules that stand in for the Stage 2 semantic review of vulnerability-fix pairs.

The Stage 2 verdicts stored in */output/stage2_verdicts.jsonl were written by an AI assistant that read
each diff. This module encodes the same five review criteria as fixed rules over the diff, so anyone can
rerun the review and get the same verdicts:

  C1 same_function_patch   both sides are the same function (same name, signature not reshaped)
  C2 clear_security_fix    the change matches a security-fix pattern of one of the 14 categories
  C3 not_reversed          the change does not only remove a guard
  C4 self_contained        the evidence can be judged from the function body alone
  C5 one category          exactly one of the 14 categories is picked (fixed priority order)

No LLM is called and nothing is random: the same pair always gets the same verdict.
"""
from __future__ import annotations

import difflib
import re
from collections import Counter
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

CATEGORY_TO_CWE = {
    "bounds_check": "CWE-125/787", "off_by_one_boundary": "CWE-193",
    "buffer_size_or_unsafe_copy": "CWE-119/120/131", "null_pointer_dereference": "CWE-476",
    "integer_overflow_signedness": "CWE-190/195/681", "use_after_free_double_free": "CWE-416/415",
    "memory_resource_leak": "CWE-401/772", "uninitialized_memory": "CWE-457/908",
    "infinite_loop_resource_exhaustion": "CWE-835/400", "error_return_check": "CWE-252/703",
    "input_or_type_validation": "CWE-20/843", "auth_access_or_path_validation": "CWE-22/285/862",
    "format_string_or_injection": "CWE-134/78/89", "concurrency_race_or_locking": "CWE-362/667",
}
# C5: when several categories fire, the first one in this order is reported.
CATEGORY_PRIORITY = [
    "use_after_free_double_free", "format_string_or_injection", "auth_access_or_path_validation",
    "concurrency_race_or_locking", "off_by_one_boundary", "integer_overflow_signedness",
    "buffer_size_or_unsafe_copy", "null_pointer_dereference", "uninitialized_memory",
    "memory_resource_leak", "infinite_loop_resource_exhaustion", "bounds_check",
    "error_return_check", "input_or_type_validation",
]

# ---------------------------------------------------------------- lexing and diff
COMMENT_RE = re.compile(r"/\*.*?\*/|//[^\n]*", re.S)
TOKEN_RE = re.compile(
    r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|0[xX][0-9a-fA-F]+[uUlL]*|\d+\.?\d*(?:[eE][+-]?\d+)?[uUlLfF]*'
    r"|[A-Za-z_]\w*|->|\+\+|--|<<=|>>=|<<|>>|<=|>=|==|!=|&&|\|\||[+\-*/%&|^]=|##|\S"
)


def _strip_comments(code: str) -> str:
    return COMMENT_RE.sub(lambda m: "\n" * m.group().count("\n"), code)


def tokens(text: str) -> List[str]:
    return TOKEN_RE.findall(text)


def norm_lines(code: str) -> List[str]:
    out = []
    for line in _strip_comments(code).splitlines():
        t = tokens(line)
        if t:
            out.append(" ".join(t))
    return out


@dataclass
class Diff:
    removed: List[str]
    added: List[str]
    hunks: List[Tuple[List[str], List[str]]]
    after_lines: List[str]
    before_lines: List[str]

    @property
    def n_changed(self) -> int:
        return len(self.removed) + len(self.added)


def line_diff(before: str, after: str) -> Diff:
    a, b = norm_lines(before), norm_lines(after)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    removed, added, hunks = [], [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        removed += a[i1:i2]
        added += b[j1:j2]
        hunks.append((a[i1:i2], b[j1:j2]))
    return Diff(removed, added, hunks, b, a)


def func_name(code: str) -> Optional[str]:
    head = _strip_comments(code).split("{", 1)[0]
    names = re.findall(r"([A-Za-z_]\w*)\s*\(", head)
    skip = {"if", "while", "for", "switch", "return", "sizeof"}
    names = [n for n in names if n not in skip]
    return names[-1] if len(names) == 1 else (names[0] if names else None)


def signature(code: str) -> str:
    return " ".join(tokens(_strip_comments(code).split("{", 1)[0]))


# ---------------------------------------------------------------- vocabularies
EXIT_RE = re.compile(
    r"\b(return|goto|break|continue|abort|exit|hw_error|error_setg|error_report|av_log|g_assert|assert|"
    r"BUG_ON|BUG|ND_TCHECK\w*|THROW\w*|rb_raise|zend_error|php_error_docref|RETURN_FALSE|RETURN_NULL|"
    r"ereport|elog|croak|g_return_val_if_fail|g_return_if_fail|throw)\b"
)
ERRCODE_RE = re.compile(r"AVERROR|-\s*E[A-Z]+|\bE[A-Z]{3,}\b|-\s*1\b|\bNULL\b|\bfalse\b|\bFALSE\b|\berror\b|\bERR\w*|\bFAIL\w*")
SIZE_TERM_RE = re.compile(
    r"\b(\w*(len|size|count|cnt|num|nb|idx|index|offset|off|pos|end|max|min|limit|width|height|bytes|left|"
    r"remaining|avail|capacity|bound|depth|level|nmemb|elems|entries|channels|planes|stride|bits)\w*|"
    r"sizeof|FF_ARRAY_ELEMS|ARRAY_SIZE|G_N_ELEMENTS|countof|\w*_MAX|\w*_SIZE|\w*_LEN|MAX_\w+)\b",
    re.I,
)
NULL_COND_RE = re.compile(r"(==|!=)\s*NULL\b|\bNULL\s*(==|!=)|\(\s*!\s*[A-Za-z_][\w\s\->.\[\]]*\)|^\s*!\s*[A-Za-z_]")
ERRVAR_RE = re.compile(r"\b(ret|err|error|rc|res|r|result|status|retval|rv|s|n)\s*(<|!=|==)\s*(0|NULL)\b|"
                       r"\(\s*(ret|err|error|rc|res|r|result|status|retval|rv)\s*\)|\bIS_ERR\b|\bfailed\b")
EOF_RE = re.compile(r"\b(\w*feof|\w*_eof|eof_reached|url_feof|avio_feof|EOF)\b")
LEFT_RE = re.compile(r"\b(get_bits_left|bytestream2_get_bytes_left|bytestream2_tell|\w*bytes_left|\w*_left|"
                     r"tvb_\w*length\w*|tvb_ensure_bytes_exist|ND_TCHECK\w*|TCHECK\w*)\b")
OVERFLOW_TERM_RE = re.compile(r"\b(INT_MAX|INT_MIN|UINT_MAX|SIZE_MAX|INT64_MAX|UINT64_MAX|UINT32_MAX|INT32_MAX|"
                              r"INT16_MAX|UINT16_MAX|LONG_MAX|ULONG_MAX|SSIZE_MAX|\w*overflow\w*|av_size_mult|"
                              r"\w*_mul_overflow|__builtin_\w+_overflow)\b")
AUTH_TERM_RE = re.compile(r"\b(\w*perm\w*|\w*access\w*|\w*auth\w*|capable|\w*uid|\w*gid|\w*privilege\w*|"
                          r"\w*owner\w*|readonly|read_only|S_IS\w+|is_dir|\w*_safe_path|realpath|"
                          r"\w*traversal\w*|\w*allowed\w*|\w*permitted\w*|\w*secure\w*|Safe\w+)\b|\"\.\.\"|'/'")
TYPE_TERM_RE = re.compile(r"\b(\w*type\w*|\w*_TYPE_\w*|AVMEDIA_\w+|\w*tag\w*|\w*magic\w*|\w*version\w*|"
                          r"\w*format\w*|\w*codec_id\w*|IS_\w+|Z_TYPE\w*|is_\w+|\w*valid\w*|\w*kind\w*)\b")
RELEASE_CALL_RE = re.compile(
    r"\b(\w*free\w*|\w*_unref\w*|\w*_release\w*|release\w*|\w*_destroy\w*|destroy\w*|fclose|close|\w*_close|"
    r"\w*_put|\w*_deinit|\w*_cleanup|\w*_uninit|munmap|\w*_dispose\w*|\w*_delete|delete|\w*_finalize|"
    r"\w*_flush_and_free)\s*\("
)
NOT_RELEASE = {"av_frame_free_side_data"}
INIT_RE = re.compile(r"\b(memset|bzero|explicit_bzero|av_mallocz\w*|g_malloc0\w*|g_new0|calloc|kzalloc|"
                     r"av_calloc|g_try_malloc0|qemu_mallocz|av_mallocz_array|av_frame_unref|"
                     r"\w*_init\w*)\b")
INT_TYPES = {"int", "unsigned", "signed", "long", "short", "char", "size_t", "ssize_t", "off_t", "int8_t",
             "int16_t", "int32_t", "int64_t", "uint8_t", "uint16_t", "uint32_t", "uint64_t", "uint", "guint",
             "gint", "gsize", "gssize", "guint32", "gint32", "guint64", "gint64", "uint64", "int64",
             "uint32", "int32", "unsigned_int", "u32", "u64", "s32", "s64", "u16", "s16", "u8", "uintptr_t",
             "intptr_t", "ptrdiff_t", "target_ulong", "target_long", "hwaddr", "ram_addr_t", "gulong", "glong"}
WIDE_CAST_RE = re.compile(r"\(\s*(unsigned|uint64_t|int64_t|uint32_t|size_t|long long|unsigned long|"
                          r"unsigned int|ptrdiff_t|ssize_t|off_t|guint64|gint64|uint64|int64|hwaddr|"
                          r"target_ulong|uintptr_t)\s*(long\s*)?\)|\d+\s*(ULL|LL|UL|ull|ll|ul|U|u)\b")
CLAMP_RE = re.compile(r"\b(FFMIN|FFMAX|MIN|MAX|av_clip\w*|clamp\w*|CLAMP|min|max|g_clamp|qemu_align\w*)\b")
UNSAFE_COPY = {"strcpy", "strcat", "sprintf", "vsprintf", "gets", "scanf", "sscanf", "memcpy", "strncpy",
               "alloca"}
SAFE_COPY_RE = re.compile(r"\b(strncpy|strlcpy|av_strlcpy|g_strlcpy|pstrcpy|snprintf|vsnprintf|av_strlcat|"
                          r"strlcat|g_snprintf|memcpy_s|strncat|bytestream2_\w+|av_strndup|strndup|g_strndup|"
                          r"fstrndup)\b")
PADDING_RE = re.compile(r"\b(\w*PADDING\w*|\w*_SIZE)\b|\+\s*1\b|\*\s*sizeof")
LOCK_RE = re.compile(r"\b(\w*lock\w*|\w*mutex\w*|\w*atomic\w*|\w*spin_\w*|rcu_\w*|\w*_barrier|smp_\w*mb|"
                     r"\w*semaphore\w*|\w*refcount\w*)\b")
FMT_FUNCS = {"printf", "fprintf", "sprintf", "snprintf", "syslog", "err", "warn", "g_printf", "av_log",
             "g_warning", "g_error", "g_message", "printk"}
ESCAPE_RE = re.compile(r"\b(\w*escape\w*|\w*quote\w*|\w*Quote\w*|appendStringLiteral\w*|appendConnStr\w*|"
                       r"PQescape\w*|\w*sanitiz\w*|\w*Escape\w*|htmlspecialchars|\w*_encode)\b")

# Signals in the diff that the change is maintenance rather than a fix.
REFACTOR_DIFF_RE = re.compile(r"\b(CONFIG_\w+|HAVE_\w+|bit_depth|highbd\w*|HIGHBITDEPTH|U_CALLCONV|"
                              r"U_EXPORT2|\w*_deprecated|attribute_deprecated|av_unused|TRACE\w*|DEBUG\w*|"
                              r"trace_\w+|DPRINTF|dprintf|qemu_log\w*)\b")
TEST_NAME_RE = re.compile(r"(^|_)(test|Test|TEST|unittest|fuzz)|IN_PROC_BROWSER_TEST|TEST_F|TEST_P|^TEST")

# Devign commit message vocabularies (ReVeal has no commit metadata). Sign-off trailers are removed first.
SEC_SUBJECT_RE = re.compile(
    r"CVE-\d{4}-\d+|null pointer|NULL (pointer )?deref|null deref|use[- ]after[- ]free|double[- ]free|overflow|"
    r"out[- ]of[- ]bounds|over-?read|overrun|off[- ]by[- ]one|infinite loop|division by zero|divide by zero|"
    r"uninitiali[sz]ed|\bcrash|segfault|assert(ion)? fail|\bleak|\brace\b|deadlock|out of array|"
    r"invalid (read|write)|\boob\b|\bDoS\b|malicious|security|guest.{0,40}(trigger|crash|abort)|\bheap\b|\bstack\b|"
    r"null ptr|by 0\b|\bcheck(s|ing)?\b.{0,40}\b(size|length|len|bounds|index|remaining|left|count|dimension|"
    r"width|height|offset|range|return|fit|before)\b|\bsanit|\bvalidat|\bfix\b.{0,25}\bchecks?\b",
    re.I,
)
REFACTOR_SUBJECT_RE = re.compile(
    r"^Revert|\brefactor|\bwarning|\bgcc\b|\bclang\b|\bcompiler|\bcosmetic|\bclean ?up|\bconvert|\bmove\b|"
    r"\brename|\bsimplif|\bsplit\b|\bfactor out|\bad-hoc|\bremove (useless|unused|dead|redundant)",
    re.I,
)


# ---------------------------------------------------------------- evidence
@dataclass
class Evidence:
    cats: Counter = field(default_factory=Counter)
    notes: List[str] = field(default_factory=list)
    external_only: bool = False      # evidence rests only on calls/macros defined outside the function
    removed_guard_only: bool = False

    def add(self, cat: str, weight: int, note: str) -> None:
        self.cats[cat] += weight
        if len(self.notes) < 4 and note not in self.notes:
            self.notes.append(note)


def _calls(line: str) -> List[str]:
    return re.findall(r"([A-Za-z_]\w*)\s*\(", line)


def _is_if(line: str) -> bool:
    return bool(re.match(r"^(\}\s*)?(else\s+)?if\s*\(", line)) or line.startswith("while (") or " ? " in line


def _cond(line: str) -> str:
    m = re.match(r"^(\}\s*)?(else\s+)?(if|while)\s*\((.*)\)\s*(\{)?", line)
    return m.group(4) if m else line


def _guard_lines(hunk_added: List[str]) -> List[Tuple[str, bool]]:
    """Added if/while lines and whether an exit statement follows inside the same added block."""
    out = []
    for i, line in enumerate(hunk_added):
        if not _is_if(line):
            continue
        tail = " ".join(hunk_added[i:i + 4])
        out.append((line, bool(EXIT_RE.search(tail)) or bool(ERRCODE_RE.search(tail))))
    return out


def classify_condition(cond: str) -> List[str]:
    cats = []
    if OVERFLOW_TERM_RE.search(cond):
        cats.append("integer_overflow_signedness")
    if AUTH_TERM_RE.search(cond):
        cats.append("auth_access_or_path_validation")
    if EOF_RE.search(cond):
        cats.append("infinite_loop_resource_exhaustion")
    if LEFT_RE.search(cond):
        cats.append("bounds_check")
    if NULL_COND_RE.search(cond) and not ERRVAR_RE.search(cond):
        cats.append("null_pointer_dereference")
    if ERRVAR_RE.search(cond):
        cats.append("error_return_check")
    if re.search(r"<|>|<=|>=", cond.replace("->", "")) and SIZE_TERM_RE.search(cond):
        cats.append("bounds_check")
    if TYPE_TERM_RE.search(cond):
        cats.append("input_or_type_validation")
    if not cats and re.search(r"<|>|==|!=|<=|>=|!", cond.replace("->", "")):
        cats.append("input_or_type_validation")
    return cats


def collect_evidence(d: Diff) -> Evidence:
    ev = Evidence()
    rem_tok = Counter(t for l in d.removed for t in tokens(l))
    add_tok = Counter(t for l in d.added for t in tokens(l))
    rem_calls = Counter(c for l in d.removed for c in _calls(l))
    add_calls = Counter(c for l in d.added for c in _calls(l))
    new_calls = add_calls - rem_calls
    gone_calls = rem_calls - add_calls
    removed_ifs = [_cond(l) for l in d.removed if _is_if(l)]

    # 1. added guards with an exit (bounds, null, error, type, eof, overflow, auth)
    for hr, ha in d.hunks:
        hr_conds = list(dict.fromkeys(_cond(l) for l in hr if _is_if(l)))  # ordered: no hash-order dependence
        for line, has_exit in _guard_lines(ha):
            cond = _cond(line)
            if cond in hr_conds:
                continue
            old = next((c for c in hr_conds if difflib.SequenceMatcher(None, c, cond).ratio() > 0.6), None)
            if old is not None:
                # 2. modified condition
                o_t, n_t = tokens(old), tokens(cond)
                ops_old = [t for t in o_t if t in ("<", "<=", ">", ">=")]
                ops_new = [t for t in n_t if t in ("<", "<=", ">", ">=")]
                if ops_old != ops_new and len(ops_old) == len(ops_new) and SIZE_TERM_RE.search(cond):
                    ev.add("off_by_one_boundary", 3, f"comparison changed: {old} -> {cond}")
                    continue
                if (Counter(n_t) - Counter(o_t)) and set(o_t) <= set(n_t) and re.search(r"&&|\|\|", cond):
                    extra = " ".join(t for t in n_t if t not in set(o_t))
                    for c in classify_condition(extra) or ["input_or_type_validation"]:
                        ev.add(c, 2, f"condition strengthened: {cond}")
                    continue
                if re.search(r"[+-]\s*1\b", cond) and not re.search(r"[+-]\s*1\b", old):
                    ev.add("off_by_one_boundary", 2, f"boundary adjusted: {old} -> {cond}")
                    continue
                if (WIDE_CAST_RE.search(cond) and not WIDE_CAST_RE.search(old)) or (
                        OVERFLOW_TERM_RE.search(cond) and not OVERFLOW_TERM_RE.search(old)):
                    ev.add("integer_overflow_signedness", 2, f"overflow-safe condition: {cond}")
                    continue
                if SIZE_TERM_RE.search(cond) and re.search(r"<|>", cond.replace("->", "")):
                    ev.add("bounds_check", 1, f"bound condition rewritten: {cond}")
                continue
            assigned = re.match(r"^\s*\(\s*\w+\s*=\s*([A-Za-z_]\w*)\s*\(", cond)
            if assigned and assigned.group(1) in new_calls and gone_calls:
                # checking the return of a call that replaced another API is part of an API migration
                continue
            if not has_exit and not line.startswith("while"):
                # guards that wrap the risky statement instead of exiting: null tests and overflow tests
                if re.fullmatch(r"(\}\s*)?(else\s+)?if \( [\w\->.\[\] ]+ \) \{?", line) or NULL_COND_RE.search(cond):
                    ev.add("null_pointer_dereference", 2, f"null guard wraps use: {line[:90]}")
                elif OVERFLOW_TERM_RE.search(cond):
                    ev.add("integer_overflow_signedness", 2, f"overflow guard: {line[:90]}")
                continue
            for c in classify_condition(cond):
                ev.add(c, 3 if has_exit else 1, f"guard added: {line[:90]}")
        # continuation lines of a multi-line condition (no leading if) that add a test
        for line in ha:
            if _is_if(line) or line in hr:
                continue
            if re.search(r"(\|\||&&)\s*$|^\s*(\|\||&&)|\)\s*\)\s*\{?$", line) and re.search(r"<|>|==|!=", line.replace("->", "")):
                for c in classify_condition(line):
                    ev.add(c, 2, f"condition extended: {line[:90]}")
        # address masking keeps an index inside the mapped region
        for line in ha:
            if re.search(r"&\s*[\w\->.]*(mask|MASK)\w*|&\s*0x[0-9a-fA-F]+\s*[;)]", line) and not any(
                    re.search(r"(mask|MASK)", r) for r in hr):
                ev.add("bounds_check", 2, f"index masked: {line[:90]}")
    # bounds helpers / clamps added outside if-lines
    for l in d.added:
        if not _is_if(l) and LEFT_RE.search(l) and not LEFT_RE.search(" ".join(d.removed)):
            ev.add("bounds_check", 2, f"bounds helper added: {l[:90]}")
        if CLAMP_RE.search(l) and not CLAMP_RE.search(" ".join(d.removed)) and "=" in l:
            ev.add("bounds_check", 1, f"value clamped: {l[:90]}")

    # 3. release calls added -> leak; free + NULL reset / freep -> use-after-free/double free
    rel_new = [c for c in new_calls if RELEASE_CALL_RE.search(c + "(") and c not in NOT_RELEASE]
    if rel_new:
        freed = {m for l in d.added for m in re.findall(r"\w*free\w*\s*\(\s*&?\s*([\w\->.\[\]]+)", l)}
        null_reset = [l for l in d.added if re.search(r"=\s*NULL\s*;", l)
                      and any(l.startswith(f.split("->")[-1]) or f in l for f in freed)]
        if null_reset or any(c.endswith("freep") for c in rel_new) and any(
                c in gone_calls for c in ("av_free", "free", "g_free")):
            ev.add("use_after_free_double_free", 3, f"pointer cleared after free: {(null_reset or rel_new)[0]}")
        else:
            ev.add("memory_resource_leak", 3, f"release call added: {', '.join(sorted(rel_new))}")
    else:
        for l in d.added:
            if re.search(r"^[\w\->.\[\]]+\s*=\s*NULL\s*;", l) and not any(l == r for r in d.removed):
                target = l.split("=")[0].strip()
                if any(re.search(r"free\w*\s*\(\s*&?\s*" + re.escape(target), x) for x in d.after_lines):
                    ev.add("use_after_free_double_free", 3, f"dangling pointer cleared: {l[:90]}")
    gone_rel = [c for c in gone_calls if RELEASE_CALL_RE.search(c + "(")]
    if gone_rel and not rel_new and any(re.search(r"\b(" + "|".join(map(re.escape, gone_rel)) + r")\b", l)
                                        for l in d.after_lines):
        ev.add("use_after_free_double_free", 2, f"release moved: {', '.join(gone_rel)}")

    # 4. initialisation
    for l in d.added:
        m = INIT_RE.search(l)
        if m and m.group(1) in ("memset", "bzero", "explicit_bzero") and (
                re.search(r",\s*(0|0x0+|'\\0')\s*,", l) or m.group(1) != "memset"):
            ev.add("uninitialized_memory", 3, f"zero fill added: {l[:90]}")
        elif m and m.group(1) in ("av_mallocz", "g_malloc0", "g_new0", "calloc", "kzalloc", "av_calloc",
                                  "g_try_malloc0", "qemu_mallocz", "av_mallocz_array") and not INIT_RE.search(
                " ".join(d.removed) or "x"):
            ev.add("uninitialized_memory", 2, f"zeroing allocator: {l[:90]}")
    for r in d.removed:
        decl = re.match(r"^((?:const |static |unsigned |signed )*[A-Za-z_]\w*(?: \*)*) ([A-Za-z_]\w*) ;$", r)
        if decl:
            name = decl.group(2)
            if any(re.match(r"^" + re.escape(decl.group(1)) + r" " + name + r" = ", a) for a in d.added) or any(
                    re.search(r"\b" + name + r"\s*=\s*(\{\s*0\s*\}|0|NULL|\{\s*\})\s*[;,]", a) for a in d.added):
                ev.add("uninitialized_memory", 3, f"variable initialised: {name}")
    for a in d.added:
        if re.search(r"=\s*\{\s*0?\s*\}\s*;", a) and not any(re.search(r"=\s*\{\s*0?\s*\}", r) for r in d.removed):
            ev.add("uninitialized_memory", 2, f"aggregate zero-initialised: {a[:90]}")

    # 5. integer width / signedness
    for hr, ha in d.hunks:
        for r, a in zip(hr, ha):
            rt, at = tokens(r), tokens(a)
            r_types = [t for t in rt if t in INT_TYPES]
            a_types = [t for t in at if t in INT_TYPES]
            if r_types and a_types and r_types != a_types and \
                    [t for t in rt if t not in INT_TYPES] == [t for t in at if t not in INT_TYPES]:
                ev.add("integer_overflow_signedness", 3, f"integer type changed: {r[:60]} -> {a[:60]}")
            elif WIDE_CAST_RE.search(a) and not WIDE_CAST_RE.search(r) and difflib.SequenceMatcher(
                    None, rt, at).ratio() > 0.6:
                ev.add("integer_overflow_signedness", 2, f"widening cast added: {a[:90]}")
    # 6. buffer size / unsafe copy
    for c in gone_calls:
        if c in UNSAFE_COPY and any(SAFE_COPY_RE.search(a) for a in d.added):
            ev.add("buffer_size_or_unsafe_copy", 3, f"unsafe {c} replaced")
    for hr, ha in d.hunks:
        for r, a in zip(hr, ha):
            if re.search(r"\b(\w*alloc\w*|av_new_packet|av_realloc\w*|g_new\w*|\w*_alloc\w*)\s*\(", a) and \
                    PADDING_RE.search(a) and not PADDING_RE.search(r):
                ev.add("buffer_size_or_unsafe_copy", 3, f"allocation size enlarged: {a[:90]}")
            ra = re.search(r"\[\s*([^\]]+)\s*\]\s*;", r)
            aa = re.search(r"\[\s*([^\]]+)\s*\]\s*;", a)
            if ra and aa and ra.group(1) != aa.group(1) and re.sub(r"\[.*", "", r) == re.sub(r"\[.*", "", a):
                ev.add("buffer_size_or_unsafe_copy", 2, f"array size changed: {r[:50]} -> {a[:50]}")
            if re.search(r"\b(memcpy|memmove|memset|strncpy|read|fread|avio_read|bytestream2_get_buffer)\s*\(", a) \
                    and _calls(r)[:1] == _calls(a)[:1] and r != a and (CLAMP_RE.search(a) or SIZE_TERM_RE.search(a)):
                ev.add("buffer_size_or_unsafe_copy", 2, f"copy length changed: {a[:90]}")
            if re.search(r"\b(\w*alloc\w*|\w*Memory\w*|g_new\w*)\s*\(", a) and CLAMP_RE.search(a) and \
                    not CLAMP_RE.search(r) and _calls(r)[:2] == _calls(a)[:2]:
                ev.add("buffer_size_or_unsafe_copy", 3, f"allocation sized to the larger bound: {a[:90]}")
            # a length argument reduced by the bytes already consumed
            if _calls(r)[:1] == _calls(a)[:1] and _calls(a) and re.search(
                    r"\b(\w*len\w*|\w*size\w*|\w*length\w*|\w*count\w*)\s*-\s*\w+", a) and not re.search(
                    r"\b(\w*len\w*|\w*size\w*|\w*length\w*|\w*count\w*)\s*-\s*\w+", r):
                ev.add("bounds_check", 3, f"length reduced by consumed bytes: {a[:90]}")
    # a reachable abort/assert turned into an error return
    if any(re.match(r"^(abort|assert|g_assert|av_assert0|BUG|exit) \(", r) for r in d.removed) and any(
            re.match(r"^return\b", a) for a in d.added) or (any(re.match(r"^(abort|assert) \( (0|false) \)", r)
                                                             for r in d.removed) and not d.added):
        ev.add("input_or_type_validation", 3, "reachable abort/assert replaced by an error return")
    # 7. locking
    lock_new = [c for c in new_calls if LOCK_RE.search(c)]
    if lock_new:
        ev.add("concurrency_race_or_locking", 3, f"synchronisation added: {', '.join(sorted(lock_new))}")
    # 8. format string / injection
    for hr, ha in d.hunks:
        for r, a in zip(hr, ha):
            fr, fa = _calls(r)[:1], _calls(a)[:1]
            if fr and fa and fr[0] in FMT_FUNCS and fa[0] in FMT_FUNCS and '"%s"' in a and '"%s"' not in r:
                ev.add("format_string_or_injection", 3, "format string made constant")
    esc_new = [c for c in new_calls if ESCAPE_RE.search(c)]
    if esc_new:
        ev.add("format_string_or_injection", 2, f"escaping added: {', '.join(sorted(esc_new))}")
    # 9. loop termination
    for l in d.added:
        if (l.startswith("while (") or l.startswith("for (")) and EOF_RE.search(l):
            ev.add("infinite_loop_resource_exhaustion", 3, f"loop bounded by EOF: {l[:90]}")

    # C3: only guards were removed, nothing protective added
    if removed_ifs and not ev.cats and not any(_is_if(a) for a in d.added):
        ev.removed_guard_only = True
    # C4: every piece of evidence hangs on a call newly introduced from outside (not a known API)
    if ev.cats and set(ev.cats) <= {"memory_resource_leak", "input_or_type_validation"} and rel_new and all(
            not re.match(r"^(av_|g_|qemu_|free|close|fclose|object_unref|munmap)", c) for c in rel_new):
        ev.external_only = True
    return ev


# ---------------------------------------------------------------- verdict
@dataclass
class RuleVerdict:
    verdict: str
    confidence: str
    same_function_patch: bool
    clear_security_fix: bool
    self_contained: bool
    vuln_category: Optional[str]
    cwe_id: Optional[str]
    rule_trace: List[str]
    verified_fix_summary: str

    def as_dict(self) -> Dict:
        return dict(self.__dict__)


def pick_category(cats: Counter, hint: str = "") -> Optional[str]:
    if not cats:
        return None
    hints = {
        "use_after_free_double_free": r"use[- ]after[- ]free|double[- ]free|dangling",
        "memory_resource_leak": r"\bleak",
        "null_pointer_dereference": r"\bnull\b|segfault",
        "integer_overflow_signedness": r"integer overflow|signed|overflow.*(mult|add|int)|\bint\b.*overflow",
        "uninitialized_memory": r"uninit",
        "infinite_loop_resource_exhaustion": r"infinite loop|\bhang|\bDoS\b|denial",
        "off_by_one_boundary": r"off[- ]by[- ]one",
        "buffer_size_or_unsafe_copy": r"buffer (overflow|overrun)|heap overflow|stack overflow",
        "bounds_check": r"out[- ]of[- ]bounds|over-?read|\boob\b|bounds",
        "concurrency_race_or_locking": r"\brace\b|deadlock|lock",
        "format_string_or_injection": r"format string|inject",
    }
    for cat in CATEGORY_PRIORITY:
        if cat in cats and hint and re.search(hints.get(cat, r"$^"), hint, re.I):
            return cat
    top = max(cats.values())
    for cat in CATEGORY_PRIORITY:
        if cats.get(cat, 0) == top:
            return cat
    return None


def review(before: str, after: str, *, commit_message: Optional[str] = None,
           max_changed_lines: int = 30, max_hunks: int = 5) -> RuleVerdict:
    d = line_diff(before, after)
    trace: List[str] = []
    fn_b, fn_a = func_name(before), func_name(after)
    same_fn = fn_b is not None and fn_b == fn_a
    sig_b, sig_a = signature(before), signature(after)
    sig_changed = sig_b != sig_a
    diff_text = " ".join(d.removed + d.added)

    def out(verdict, conf, sec, selfc, cat, summary):
        return RuleVerdict(verdict, conf, same_fn and not sig_changed, sec, selfc, cat,
                           CATEGORY_TO_CWE.get(cat) if cat else None, trace, summary)

    if not same_fn:
        trace.append("C1 fail: function name differs")
        return out("reject", "high", False, False, None, f"Rule reject: function name {fn_b} != {fn_a}.")
    if TEST_NAME_RE.search(fn_b or ""):
        trace.append("C1 fail: test harness function")
        return out("reject", "high", False, True, None, f"Rule reject: {fn_b} is a test harness function.")
    if d.n_changed == 0:
        trace.append("C2 fail: no code change after normalisation")
        return out("reject", "high", False, True, None, "Rule reject: no token change after comment stripping.")
    if sig_changed:
        trace.append("C1 fail: signature reshaped (parameter/return change = API refactor)")
        return out("reject", "high", False, True, None, f"Rule reject: signature changed ({sig_b[:60]} -> {sig_a[:60]}).")
    if d.n_changed > max_changed_lines or len(d.hunks) > max_hunks:
        trace.append(f"C4 fail: {d.n_changed} changed lines in {len(d.hunks)} hunks exceed the minimal-patch budget")
        return out("reject", "high", False, True, None,
                   f"Rule reject: {d.n_changed} changed lines in {len(d.hunks)} hunks, not a minimal patch.")
    # build/feature/debug lines are not part of a fix: drop them, reject if nothing else changed
    keep_line = lambda l: not REFACTOR_DIFF_RE.search(l)
    d.hunks = [(list(filter(keep_line, r)), list(filter(keep_line, a))) for r, a in d.hunks]
    d.hunks = [(r, a) for r, a in d.hunks if r or a]
    d.removed = [l for r, _ in d.hunks for l in r]
    d.added = [l for _, a in d.hunks for l in a]
    if d.n_changed == 0:
        trace.append("C2 fail: only build/feature/debug lines changed")
        return out("reject", "high", False, True, None,
                   f"Rule reject: diff only touches {REFACTOR_DIFF_RE.search(diff_text).group(0)} lines.")

    ev = collect_evidence(d)
    # a leak fix alone is a security fix only when the leak is attacker-repeatable
    attacker = r"guest|malicious|crafted|remote|DoS|denial|per[- ]packet|unbounded|exhaust|CVE-"
    if set(ev.cats) == {"memory_resource_leak"} and not (commit_message and re.search(attacker, commit_message, re.I)):
        trace.append("C2 fail: leak fix with no attacker-repeatable path (one-off cleanup/error path)")
        return out("reject", "high", False, True, None,
                   f"Rule reject: {'; '.join(ev.notes[:1])} on a one-off cleanup or error path.")
    if ev.removed_guard_only:
        trace.append("C3 fail: a guard is removed and nothing protective is added")
        return out("reject", "high", False, True, None, "Rule reject: the change only removes a guard condition.")

    msg = commit_message or ""
    subject = msg.strip().splitlines()[0] if msg.strip() else ""
    body = "\n".join(msg.strip().splitlines()[1:])
    sec_subj = bool(SEC_SUBJECT_RE.search(subject)) if commit_message is not None else None
    sec_body = bool(SEC_SUBJECT_RE.search(body)) if commit_message is not None else None
    ref_msg = bool(REFACTOR_SUBJECT_RE.search(subject)) if commit_message is not None else None
    cat = pick_category(ev.cats, msg)
    strength = ev.cats.get(cat, 0) if cat else 0
    trace.append(f"evidence={dict(ev.cats)} sec_subject={sec_subj} sec_body={sec_body} refactor_subject={ref_msg}")
    note = "; ".join(ev.notes[:2])

    if commit_message is not None:          # Devign: diff evidence + commit message
        if ref_msg:
            trace.append("C2 fail: commit subject names a revert/refactor/warning/cleanup")
            return out("reject", "high", False, True, None, f"Rule reject: maintenance commit ({subject[:100]}).")
        if cat and sec_subj and not ev.external_only:
            trace.append("keep: security pattern in diff and security wording in commit subject")
            return out("keep", "high", True, True, cat, f"Rule keep ({cat}): {note}. Commit: {subject[:120]}")
        if cat and (sec_subj or sec_body):
            trace.append("borderline: diff pattern present, security impact stated only in the commit body or external")
            return out("borderline", "medium", True, False, cat, f"Rule borderline ({cat}): {note}; security impact not established from the function.")
        trace.append("C2 fail: no security pattern in the diff backed by the commit message")
        return out("reject", "high", False, True, None,
                   f"Rule reject: no security-fix evidence (diff: {note or 'none'}; commit: {subject[:100]}).")

    # ReVeal: diff evidence only
    if cat and strength >= 3 and not ev.external_only:
        trace.append("keep: strong security pattern in diff")
        return out("keep", "high", True, True, cat, f"Rule keep ({cat}): {note}.")
    if cat and (strength >= 2 or ev.external_only):
        trace.append("borderline: evidence depends on context outside the function")
        return out("borderline", "medium", True, False, cat, f"Rule borderline ({cat}): {note}; needs outside context.")
    trace.append("C2 fail: no security-fix pattern")
    return out("reject", "high", False, True, None, f"Rule reject: no security-fix pattern in diff ({note or 'none'}).")
