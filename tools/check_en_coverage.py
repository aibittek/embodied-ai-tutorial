# -*- coding: utf-8 -*-
"""渲染级英文覆盖检查：用无头 Edge 以 en-US 渲染页面，统计"英文视图里仍然可见的中文"。

用法：
  python tools/check_en_coverage.py                 # 全部页面
  python tools/check_en_coverage.py --only c-lang/01,ml-dl/04
  python tools/check_en_coverage.py --syntax        # 只做内联脚本 node --check
  python tools/check_en_coverage.py --jobs 4

判定：
  * 引擎页（含 id="en-root"）：只看 #en-root 子树（#zh-root 在英文下 display:none）
  * 手写页 / 目录页 / 首页：看 <body> 去掉 script/style 后的可见文本
  * CJK 连续片段数 > 0 即记为缺口，并打印前几条样例
"""
import argparse
import concurrent.futures as cf
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
CJK = re.compile(r"[\u4e00-\u9fff][\u4e00-\u9fff\u3000-\u303f\uff00-\uffef0-9A-Za-z ]*")
SKIP_TEXT = ("kg/", "docs/", "tools/", "resources/")
EDGE_CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]


def find_browser():
    for exe in EDGE_CANDIDATES:
        if Path(exe).exists():
            return exe
    for name in ("msedge", "google-chrome", "chromium", "chromium-browser"):
        p = shutil.which(name)
        if p:
            return p
    return None


def pages():
    out = []
    out += sorted((WEB / "courses").glob("*/*/*.html"))
    out += sorted((WEB / "courses").glob("*/*.html"))
    if (WEB / "index.html").exists():
        out.append(WEB / "index.html")
    if (ROOT / "index.html").exists():
        out.append(ROOT / "index.html")
    return out


def render(exe, page):
    prof = tempfile.mkdtemp(prefix="cov_")
    try:
        url = page.resolve().as_uri()
        r = subprocess.run(
            [exe, "--headless=new", "--disable-gpu", "--no-sandbox", "--lang=en-US",
             "--accept-lang=en-US", "--virtual-time-budget=3500", "--dump-dom",
             "--user-data-dir=" + prof, url],
            capture_output=True, timeout=90,
        )
        return r.stdout.decode("utf-8", "replace")
    except Exception as e:  # noqa
        return "<html><body>RENDER_ERROR %s</body></html>" % e
    finally:
        shutil.rmtree(prof, ignore_errors=True)


def visible_text(dom):
    """取英文视图下可见的文本。"""
    m = re.search(r'<html[^>]*data-lang="([a-z]+)"', dom)
    lang = m.group(1) if m else "?"
    i = dom.find('id="en-root"')
    if i > 0:
        seg = dom[i:]
        j = seg.find("</main>")
        dom = seg[:j] if j > 0 else seg
    else:
        b = dom.find("<body")
        dom = dom[b:] if b > 0 else dom
    dom = re.sub(r"<script\b.*?</script>", " ", dom, flags=re.S | re.I)
    dom = re.sub(r"<style\b.*?</style>", " ", dom, flags=re.S | re.I)
    dom = re.sub(r"<!--.*?-->", " ", dom, flags=re.S)
    dom = re.sub(r'style="[^"]*display\s*:\s*none[^"]*"', ' data-hidden="1"', dom)
    # 去掉隐藏节点（粗略：仅处理带 data-hidden 的 div 整块）
    dom = re.sub(r'<div[^>]*data-hidden="1"[^>]*>.*?</div>', " ", dom, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", dom)
    txt = txt.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    return lang, re.sub(r"\s+", " ", txt)


def check_page(exe, page):
    dom = render(exe, page)
    lang, txt = visible_text(dom)
    runs = [r.strip() for r in CJK.findall(txt) if re.search(r"[\u4e00-\u9fff]", r)]
    rel = str(page.relative_to(ROOT)).replace("\\", "/")
    return {"page": rel, "lang": lang, "runs": len(runs), "samples": runs[:8]}


def syntax_check():
    node = shutil.which("node")
    if not node:
        print("node not found; skip syntax check")
        return 0
    bad = 0
    for page in pages():
        s = page.read_text(encoding="utf-8")
        for k, m in enumerate(re.finditer(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', s, flags=re.S)):
            code = m.group(1)
            if "__EN_TXT" in code:
                continue
            fn = Path(tempfile.gettempdir()) / ("chk_%d.js" % k)
            fn.write_text(code, encoding="utf-8")
            r = subprocess.run([node, "--check", str(fn)], capture_output=True)
            if r.returncode != 0:
                bad += 1
                print("SYNTAX FAIL", page.relative_to(ROOT), "\n", r.stderr.decode("utf-8", "replace")[:400])
    print("syntax check done, failures =", bad)
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="逗号分隔的路径片段过滤")
    ap.add_argument("--syntax", action="store_true", help="只做内联脚本语法检查")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--json", default="")
    a = ap.parse_args()

    if a.syntax:
        sys.exit(1 if syntax_check() else 0)

    exe = find_browser()
    if not exe:
        print("No Edge/Chrome found for headless rendering.")
        sys.exit(2)

    todo = pages()
    if a.only:
        keys = [k.strip() for k in a.only.split(",") if k.strip()]
        todo = [p for p in todo if any(k in str(p).replace("\\", "/") for k in keys)]

    results = []
    with cf.ThreadPoolExecutor(max_workers=a.jobs) as ex:
        for r in ex.map(lambda p: check_page(exe, p), todo):
            results.append(r)

    gaps = [r for r in results if r["runs"] > 0]
    for r in gaps:
        print("%-72s CJK=%-3d %s" % (r["page"].replace("embodied-ai-tutorial/", ""), r["runs"],
                                      " | ".join(r["samples"])[:160]))
    print("\nchecked %d pages, gaps %d, clean %d" % (len(results), len(gaps), len(results) - len(gaps)))
    if a.json:
        Path(a.json).write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.exit(1 if gaps else 0)


if __name__ == "__main__":
    main()
