# -*- coding: utf-8 -*-
"""翻译手写页里未被 data-i 覆盖的零散中文（代码注释 .cm、字符串 .st、滑块标签 .ctrl、按钮等），
输出 tools/hand_misc_en.json，并由 tools/build_i18n_pages.py 写进 assets/i18n-pages.js 的 __EN_MISC 表。"""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / ".tmpcheck" / "res2.json"
OUT = ROOT / "tools" / "hand_misc_en.json"
CACHE = ROOT / "tools" / ".tr_misc.json"
CJK = re.compile(r"[\u4e00-\u9fff]")
PROTECT = [("\\n", "\u0001"), ("&lt;", "\u0002"), ("&gt;", "\u0003"), ("&amp;", "\u0004")]
FIX = [(r"\bsingle-chip computer\b", "microcontroller (MCU)"), (r"\bquantification\b", "quantization"),
       (r"\bmore clear\b", "clearer"), (r"\bin brackets\b", "in parentheses")]
def api(texts):
    url = ("https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=zh-CN&tl=en&" + "&".join("q=" + urllib.parse.quote(t) for t in texts))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    for k in range(4):
        try:
            o = json.loads(urllib.request.urlopen(req, timeout=25).read().decode("utf-8"))
            if isinstance(o, list) and len(o) == len(texts): return o
        except Exception: pass
        time.sleep(1.5 * (k + 1))
    return None
def prot(s):
    for a, b in PROTECT: s = s.replace(a, b)
    return s
def rest(s):
    for a, b in PROTECT: s = s.replace(b, a)
    return s
def main():
    keys = sorted(json.loads(RES.read_text(encoding="utf-8")).keys())
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    todo = [k for k in keys if k not in cache]
    print("keys", len(keys), "todo", len(todo), flush=True)
    for i in range(0, len(todo), 20):
        ch = todo[i:i+20]
        out = api([prot(t) for t in ch]) or ch
        for zh, en in zip(ch, out):
            en = rest(en if isinstance(en, str) else zh)
            for pat, rep in FIX: en = re.sub(pat, rep, en, flags=re.I)
            en = en.replace(" - ", " — ")
            cache[zh] = en
        CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
        print("  ", min(i+20, len(todo)), "/", len(todo), flush=True)
    out = {k: cache[k] for k in keys}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    bad = [k for k in keys if CJK.search(out[k])]
    print("done", len(out), "still CJK", len(bad))
    for k in bad[:10]: print("   BAD", k, "=>", out[k])
main()
