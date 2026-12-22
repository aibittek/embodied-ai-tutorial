# -*- coding: utf-8 -*-
"""给早前手写的 26 个章节页补英文：把静态文本块翻译后以 data-i 索引注入。

用法：python tools/make_en_pages.py [--force]
（JS 生成的读数/图内文字仍为中文，属已知限制）
"""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web" / "courses"
CACHE = ROOT / "tools" / ".tr_cache2.json"
CJK = re.compile(r"[\u4e00-\u9fff]")

cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}

BLOCK = re.compile(r"<(h1|h2|h3|h4|p|li|button|figcaption|footer|summary)\b([^>]*)>(.*?)</\1>", re.S)
DIV = re.compile(r'<div(\s+class="(?:try|why|fml|kicker|meta|sub|nn|cap|foot|subhead|section-head)"[^>]*)>(.*?)</div>', re.S)
SPAN = re.compile(r'<span(\s+class="(?:ct|cx|pt|pn|cap|sub|tag)"[^>]*)>(.*?)</span>', re.S)
MARK = "<!-- en-i18n -->"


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


def translate(texts):
    todo = [t for t in texts if t not in cache]
    for i in range(0, len(todo), 25):
        chunk = todo[i:i + 25]
        out = api_batch(chunk)
        if out is None:
            out = []
            for t in chunk:
                r = api_batch([t])
                out.append(r[0] if r else t)
        for t, r in zip(chunk, out):
            cache[t] = r if isinstance(r, str) and r.strip() else t
        CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
    return {t: cache.get(t, t) for t in texts}


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


def clean(s):
    s = re.sub(r' data-i="\d+"', "", s)
    s = re.sub(r'<!-- en-i18n -->\s*', "", s)
    s = re.sub(r'<script>window\.__EN_TXT = .*?</script>\s*', "", s, flags=re.S)
    s = re.sub(r'<script src="\.\./\.\./\.\./assets/i18n-pages\.js"></script>\s*', "", s)
    return s


def tag_of(m):
    head = m.group(0)
    k = 1
    while k < len(head) and head[k] not in " \t\n>":
        k += 1
    return head[1:k]


def find_blocks(s):
    cand = []
    for m in BLOCK.finditer(s):
        inner = m.group(3)
        if CJK.search(strip_tags(inner)) and not re.search(r"<(p|li|div|h[1-4]|button)\b", inner):
            cand.append((m.start(), m.end(), tag_of(m), m.group(2), inner))
    for rx in (DIV, SPAN):
        for m in rx.finditer(s):
            inner = m.group(2)
            if CJK.search(strip_tags(inner)) and not re.search(r"<(p|li|div|h[1-4]|button)\b", inner):
                cand.append((m.start(), m.end(), tag_of(m), m.group(1), inner))
    cand.sort(key=lambda b: b[0])
    out = []
    for b in cand:
        if out and b[0] < out[-1][1]:
            continue
        out.append(b)
    return out


def main():
    force = "--force" in sys.argv
    pages = sorted(list(WEB.glob('*/*/*.html')) + list(WEB.glob('fundamentals/*.html')) + list(WEB.glob('core/*.html')))
    for p in pages:
        s = p.read_text(encoding="utf-8")
        if 'id="en-root"' in s:
            continue
        if MARK in s and not force:
            continue
        s = clean(s)
        blocks = find_blocks(s)
        texts = list(dict.fromkeys(b[4] for b in blocks))
        tr = translate(texts) if texts else {}
        html, mapping = s, {}
        for idx in range(len(blocks) - 1, -1, -1):
            st, en, tag, attrs, inner = blocks[idx]
            html = html[:st] + '<%s%s data-i="%d">%s</%s>' % (tag, attrs, idx, inner, tag) + html[en:]
            mapping[str(idx)] = tr.get(inner, inner)
        tm = re.search(r"<title>(.*?)</title>", html, re.S)
        zh_title = tm.group(1).strip() if tm else ""
        en_title = translate([zh_title])[zh_title] if (zh_title and CJK.search(zh_title)) else zh_title
        payload = json.dumps(mapping, ensure_ascii=False).replace("</", "<\\/")
        inject = (MARK + "\n<script>window.__EN_TXT = %s;window.__ZH_TITLE = %s;window.__EN_TITLE = %s;</script>\n"
                  "<script src=\"%sassets/i18n-pages.js\"></script>\n" % ("../../../" if len(p.relative_to(WEB).parts) == 3 else "../../")
                  % (payload, json.dumps(zh_title, ensure_ascii=False).replace("</", "<\\/"),
                     json.dumps(en_title, ensure_ascii=False).replace("</", "<\\/")))
        html = html.replace("</body>", inject + "</body>", 1)
        p.write_text(html, encoding="utf-8")
        print("localized", p.relative_to(WEB), "blocks", len(blocks))


if __name__ == "__main__":
    main()
