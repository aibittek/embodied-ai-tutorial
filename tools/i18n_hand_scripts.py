# -*- coding: utf-8 -*-
"""把手写章节页内联脚本里的中文界面文字改成双语 T('中文','English')。

用法：
  python tools/i18n_hand_scripts.py --dump            # 列出所有待译片段（zh）
  python tools/i18n_hand_scripts.py --apply           # 按 tools/hand_script_en.json 替换
  python tools/i18n_hand_scripts.py --apply --only c-lang/01

规则：
  * 只处理 <script> 内、字符串字面量里含中文的部分；注释原样保留；
  * 已有 T( 的页面跳过（幂等）；
  * 译文表缺条目时列出并跳过该片段（不猜）。
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web" / "courses"
DICT = ROOT / "tools" / "hand_script_en.json"
CJK = re.compile(r"[\u4e00-\u9fff]")
MARK = "function T(zh,en)"
HELPER = ("var EN=document.documentElement.getAttribute('data-lang')==='en';"
          "function T(zh,en){return EN?en:zh;}\n")

SCRIPT_RX = re.compile(r'(<script(?![^>]*\bsrc=)[^>]*>)(.*?)(</script>)', re.S)


def hand_pages():
    for p in sorted(WEB.glob("*/*/*.html")):
        s = p.read_text(encoding="utf-8")
        if 'id="en-root"' not in s:
            yield p


def scan(code):
    """返回 [(start, end, quote, inner)]：字符串字面量中含 CJK 的位置（跳过注释）。"""
    out = []
    i, n = 0, len(code)
    while i < n:
        c = code[i]
        if c == "/" and i + 1 < n and code[i + 1] == "/":
            j = code.find("\n", i)
            i = n if j < 0 else j + 1
            continue
        if c == "/" and i + 1 < n and code[i + 1] == "*":
            j = code.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        if c in "'\"`":
            q = c
            j = i + 1
            while j < n:
                if code[j] == "\\":
                    j += 2
                    continue
                if code[j] == q:
                    break
                j += 1
            inner = code[i + 1:j]
            if CJK.search(inner):
                out.append((i, j + 1, q, inner))
            i = j + 1
            continue
        i += 1
    return out


def esc_en(s, q):
    s = s.replace("\\", "\\\\")
    if q == "'":
        s = s.replace("'", "\\'")
    elif q == '"':
        s = s.replace('"', '\\"')
    return s


def collect(pages):
    seen = {}
    for p, code in pages:
        for _, _, _, inner in scan(code):
            seen.setdefault(inner, []).append(str(p.relative_to(WEB)).replace("\\", "/"))
    return seen


def load_pages(only=""):
    res = []
    for p in hand_pages():
        rel = str(p.relative_to(WEB)).replace("\\", "/")
        if only and not any(k in rel for k in only.split(",")):
            continue
        s = p.read_text(encoding="utf-8")
        for m in SCRIPT_RX.finditer(s):
            code = m.group(2)
            if "__EN_TXT" in code or MARK in code:
                continue
            res.append((p, code))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--only", default="")
    a = ap.parse_args()

    pages = load_pages(a.only)
    seen = collect(pages)

    if a.dump:
        for k in sorted(seen, key=lambda x: (-len(x), x)):
            print(f"{len(k):3d}  {k}")
        print(f"\nunique fragments: {len(seen)}  in {len(pages)} scripts", file=sys.stderr)
        return

    if not a.apply:
        ap.print_help()
        return

    tbl = json.loads(DICT.read_text(encoding="utf-8")) if DICT.exists() else {}
    missing = sorted(k for k in seen if k not in tbl)
    if missing:
        print("MISSING translations (%d):" % len(missing))
        for k in missing[:40]:
            print("   ", k)
        if len(missing) > 40:
            print("    ...")
        return

    for p in sorted(set(pg for pg, _ in pages)):
        s = p.read_text(encoding="utf-8")
        changed = False

        def fix(m):
            nonlocal changed
            head, code, tail = m.group(1), m.group(2), m.group(3)
            if "__EN_TXT" in code or MARK in code:
                return m.group(0)
            spans = scan(code)
            if not spans:
                return m.group(0)
            for st, en_, q, inner in reversed(spans):
                tr = tbl[inner]
                call = "T(%s%s%s,%s%s%s)" % (q, inner, q, q, esc_en(tr, q), q)
                # 对象字面量的键：T(...) 不能直接当键名，改写成计算属性 [T(...)]
                k = en_
                while k < len(code) and code[k] in " \t\n\r":
                    k += 1
                j = st - 1
                while j >= 0 and code[j] in " \t\n\r":
                    j -= 1
                if k < len(code) and code[k] == ":" and code[k:k + 2] != "::" and j >= 0 and code[j] in "{,":
                    call = "[" + call + "]"
                code = code[:st] + call + code[en_:]
            code = HELPER + code
            changed = True
            return head + code + tail

        s2 = SCRIPT_RX.sub(fix, s)
        if changed:
            p.write_text(s2, encoding="utf-8")
            print("patched", p.relative_to(WEB))


if __name__ == "__main__":
    main()
