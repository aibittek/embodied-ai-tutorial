# -*- coding: utf-8 -*-
"""为手写章节页内联脚本的中文界面文字生成英文初稿（供 tools/i18n_hand_scripts.py --apply 使用）。

流程：抽取片段 → 保护占位符（\\n、&lt; 等）→ 批量翻译 → 术语表后修正 → 校验（无 CJK、标签数一致）→ 写 tools/hand_script_en.json
用法：python tools/mt_hand_scripts.py [--retranslate]
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import i18n_hand_scripts as H  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "tools" / "hand_script_en.json"
CACHE = ROOT / "tools" / ".tr_hand.json"
CJK = re.compile(r"[\u4e00-\u9fff]")

PROTECT = [("\\n", "\u0001"), ("&lt;", "\u0002"), ("&gt;", "\u0003"), ("&amp;", "\u0004"),
           ("&nbsp;", "\u0005"), ("\\u", "\u0006")]

# 术语表后修正（机翻常见错译 → 课程统一译法）
FIX = [
    (r"\bsingle-chip computer\b", "microcontroller (MCU)"),
    (r"\bsingle chip microcomputer\b", "microcontroller (MCU)"),
    (r"\bquantification\b", "quantization"),
    (r"\bback propagation\b", "backpropagation"),
    (r"\bmore clear\b", "clearer"),
    (r"\bin brackets\b", "in parentheses"),
    (r"\bthe fitting\b", "overfitting"),
    (r"\bover-fitting\b", "overfitting"),
    (r"\bthe stack is backward\b", "the stack is last in"),
    (r"\bteam\b(?=[^a-zA-Z])", "queue"),
]


def api_batch(texts):
    url = ("https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=zh-CN&tl=en&"
           + "&".join("q=" + urllib.parse.quote(t) for t in texts))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    for attempt in range(4):
        try:
            out = json.loads(urllib.request.urlopen(req, timeout=25).read().decode("utf-8"))
            if isinstance(out, list) and len(out) == len(texts):
                return out
        except Exception:
            pass
        time.sleep(1.5 * (attempt + 1))
    return None


def protect(s):
    for a, b in PROTECT:
        s = s.replace(a, b)
    return s


def restore(s):
    for a, b in PROTECT:
        s = s.replace(b, a)
    return s


def tag_sig(s):
    return sorted(re.findall(r"</?([a-zA-Z][a-zA-Z0-9]*)", s))


def ok(zh, en):
    return (not CJK.search(en)) and tag_sig(zh) == tag_sig(en) and len(en.strip()) > 0


def fix_terms(en):
    for pat, rep in FIX:
        en = re.sub(pat, rep, en, flags=re.I if pat.startswith(r"\b(?!") else 0)
    # 统一破折号与空格
    en = en.replace(" - ", " — ")
    en = re.sub(r"\s+([,.;:!?])", r"\1", en)
    return en


def main():
    force = "--retranslate" in sys.argv
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    frags = sorted(H.collect(H.load_pages()))
    todo = [f for f in frags if force or f not in cache]
    print("fragments", len(frags), "todo", len(todo))
    for i in range(0, len(todo), 20):
        chunk = todo[i:i + 20]
        out = api_batch([protect(t) for t in chunk])
        if out is None:
            out = []
            for t in chunk:
                r = api_batch([protect(t)])
                out.append(r[0] if r else t)
        for zh, en in zip(chunk, out):
            en = fix_terms(restore(en if isinstance(en, str) else zh))
            cache[zh] = en
        CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
        print("  done", min(i + 20, len(todo)), "/", len(todo), flush=True)

    bad = [f for f in frags if not ok(f, cache.get(f, ""))]
    good = {f: cache[f] for f in frags if f not in bad}
    OUT.write_text(json.dumps(good, ensure_ascii=False, indent=0), encoding="utf-8")
    print("ok", len(good), "bad", len(bad))
    for f in bad[:15]:
        print("  BAD:", f[:80], "=>", cache.get(f, "")[:100])


if __name__ == "__main__":
    main()
