# -*- coding: utf-8 -*-
"""按卡片顺序校正课程目录页的章节链接（避免早期批量回填造成的错位）。

用法：python tools/link_chapters.py
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "tools" / "content"
WEB = ROOT / "web" / "courses"

CARD_RE = re.compile(r'<article class="card chapter-card reveal">.*?</article>', re.S)

for f in sorted(CONTENT.glob("*.json")):
    data = json.loads(f.read_text(encoding="utf-8"))
    course = data["course"]
    chapters = sorted(data["chapters"], key=lambda c: c["no"])
    dir_page = WEB / course["dir"] / (course["slug"] + ".html")
    if not dir_page.exists():
        print("missing dir page", dir_page)
        continue
    folder = WEB / course["dir"] / course["slug"]
    # 章节号 → 文件名：优先内容 JSON，其次用目录里实际存在的文件（早前手写的 CH-01..04）
    mapping = {c["no"]: "%s/%s-%s.html" % (course["slug"], c["no"], c["slug"]) for c in chapters}
    for fp in folder.glob("*.html"):
        no = fp.name[:2]
        if no.isdigit() and no not in mapping:
            mapping[no] = "%s/%s" % (course["slug"], fp.name)
    s = dir_page.read_text(encoding="utf-8")
    cards = CARD_RE.findall(s)
    fixed = 0
    for card in cards:
        m = re.search(r'<span class="code">CH-(\d+)</span>', card)
        if not m or m.group(1) not in mapping:
            print("NO FILE FOR", course["slug"], m.group(1) if m else "?")
            continue
        href = mapping[m.group(1)]
        if '<span class="soon">' in card:
            new_card = card.replace('<span class="soon">即将更新</span>',
                                    '<a href="%s">开始学习 →</a>' % href, 1)
        else:
            new_card = re.sub(r'<a href="[^"]*">', '<a href="%s">' % href, card, count=1)
        if new_card != card:
            s = s.replace(card, new_card, 1)
            fixed += 1
    dir_page.write_text(s, encoding="utf-8")
    print("%-16s cards=%-3d fixed=%d" % (course["slug"], len(cards), fixed))
