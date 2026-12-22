# -*- coding: utf-8 -*-
"""按 tools/content/*.json（中文）+ tools/content_en/*.json（英文）生成双语章节页。

用法：python tools/gen_chapters.py [--only slug1,slug2]
（目录页链接回填见 tools/link_chapters.py）
"""
import json, sys, html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "tools" / "content"
CONTENT_EN = ROOT / "tools" / "content_en"
WEB = ROOT / "web" / "courses"

EN_NAMES = {
    "ai-math": "AI Mathematics Foundation", "c-lang": "C Language Basics",
    "python": "Python Programming Basics (incl. Data Analysis)", "cpp": "C++ Programming Basics",
    "electronics": "Electronic Technology Basics", "robotics": "Fundamentals of Robotics",
    "embedded": "Embedded Systems (incl. C Language)", "motor": "Motor Driving Control (incl. Motor Science & PCBA)",
    "ros2": "ROS2 Basics", "nav": "Intelligent Perception & Navigation Control",
    "robot-control": "Robot Driving and Control", "ml-dl": "Machine Learning & Deep Learning",
    "cv": "Computer Vision", "rl": "Reinforcement Learning",
    "nlp": "Natural Language Processing", "edge-ai": "Edge AI Deployment & Optimization",
}

UI = {
    "zh": dict(meta="建议 30–45 分钟 · <b>先动手</b> 再看结论", h2d="这件事到底怎么回事",
               pit="容易踩的坑", quiz="自测一下", think="<b>先想再点开：</b>", reveal="点开看答案",
               sup="这一讲支撑什么", outline="返回课程目录", prev="← 上一讲 · ", nxt="下一讲 · ",
               total="共", tip_default="拖一拖 / 点一点，看数字和图形怎么变"),
    "en": dict(meta="Suggested 30–45 min · <b>try it</b> before the conclusion", h2d="What is really going on",
               pit="Common pitfalls", quiz="Quick check", think="<b>Think first, then reveal:</b>", reveal="Show answer",
               sup="Why this chapter matters", outline="Course outline", prev="← Previous · ", nxt="Next · ",
               total="of", tip_default="Drag / click to see numbers and shapes change"),
}

TOPBAR = '''<div class="topbar">
  <a class="logo" href="{home}" style="text-decoration:none;color:inherit"><span class="dot"></span><span data-zh="具身智能课程" data-en="Embodied AI Course">具身智能课程</span></a>
  <nav class="nav">
    <a href="{home}" data-zh="← 返回首页" data-en="← Home">← 返回首页</a>
    <a href="{outline}" data-zh="← 课程目录" data-en="← Course Outline">← 课程目录</a>
  </nav>
  <div class="controls">
    <div class="ctrl-group"><span class="ctrl-label" data-zh="风格" data-en="Theme">风格</span>
      <div class="dd-trigger" id="themeTrigger" data-theme="slate" data-label-zh="浅色" data-label-en="Light"><span class="dd-value" data-zh="浅色" data-en="Light">浅色</span><span class="dd-arrow">▾</span></div>
      <div class="dd-panel" id="themePanel">
        <div class="dd-item sel" data-theme="slate" data-label-zh="浅色" data-label-en="Light">浅色</div>
        <div class="dd-item" data-theme="midnight" data-label-zh="暗色" data-label-en="Dark">暗色</div>
        <div class="dd-item" data-theme="cyberpunk" data-label-zh="赛博" data-label-en="Cyber">赛博</div>
        <div class="dd-item" data-theme="aurora" data-label-zh="极光" data-label-en="Aurora">极光</div>
        <div class="dd-item" data-theme="terminal" data-label-zh="终端" data-label-en="Terminal">终端</div>
      </div>
    </div>
    <div class="ctrl-group"><span class="ctrl-label" data-zh="语言" data-en="Language">语言</span>
      <div class="dd-trigger" id="langTrigger" data-lang="zh" data-label-zh="中文" data-label-en="English"><span class="dd-value" data-zh="中文" data-en="English">中文</span><span class="dd-arrow">▾</span></div>
      <div class="dd-panel" id="langPanel">
        <div class="dd-item sel" data-lang="zh" data-label-zh="中文" data-label-en="Chinese">中文</div>
        <div class="dd-item" data-lang="en" data-label-zh="英文" data-label-en="English">English</div>
      </div>
    </div>
  </div>
</div>'''


def esc(s):
    return html.escape(str(s), quote=False)


def render_body(course, ch, ch_en, prev, nxt, lang, sfx, ui):
    fig = (ch.get("fig") or {}) if lang == "zh" else ((ch_en or {}).get("fig") or ch.get("fig") or {})
    cap = fig.get("cap", "")
    tip = fig.get("tip", ui["tip_default"])
    cfg = {k: v for k, v in fig.items() if k not in ("cap", "tip")}
    if lang == "en":
        cfg["lang"] = "en"
    cj = html.unescape(json.dumps(cfg, ensure_ascii=False)).replace("</", "<\\/")

    src = ch if lang == "zh" else (ch_en or ch)
    title = src.get("t", ch["t"])
    hook = src.get("hook", ch["hook"])
    q = src.get("q", ch["q"])
    why = src.get("why", ch["why"])
    idea = src.get("idea", ch["idea"])
    h2 = src.get("h2", ui["h2d"])
    fml = src.get("fml")
    steps = src.get("steps")
    pits = src.get("pit", [])
    quiz = src.get("quiz", ch["quiz"])
    app = src.get("app", "")
    why2 = src.get("why2")

    cname = course["name"] if lang == "zh" else EN_NAMES.get(course["slug"], course["name"])
    outline = "../%s.html" % course["slug"]

    parts = []
    parts.append('  <section class="sec">\n    <div class="no">01</div>\n    <h2>%s</h2>\n    <p>%s</p>' % (esc(q), why))
    parts.append('''    <figure class="fig">
      <svg id="fg%s" viewBox="0 0 660 380" role="img" aria-label="%s"></svg>
      <figcaption><span>%s</span><b id="cap%s">%s</b></figcaption>
    </figure>
    <div class="readout" id="ro%s"></div>
    <div class="ctrls" id="ctrl%s"></div>
    <div class="pbtns" id="pb%s"></div>''' % (sfx, esc(title), esc(tip), sfx, esc(cap), sfx, sfx, sfx))
    parts.append("  </section>")

    core = ['  <section class="sec">\n    <div class="no">02</div>\n    <h2>%s</h2>\n    <p>%s</p>' % (esc(h2), idea)]
    if fml:
        core.append('    <div class="fml">%s<i>%s</i></div>' % (esc(fml[0]), esc(fml[1])))
    if steps:
        core.append('    <ul>' + "".join("<li>%s</li>" % s for s in steps) + "</ul>")
    if why2:
        core.append('    <div class="why">%s</div>' % why2)
    core.append("  </section>")
    parts.append("\n".join(core))

    parts.append('  <section class="sec">\n    <div class="no">03</div>\n    <h2>%s</h2>\n    <ul>%s</ul>\n  </section>'
                 % (ui["pit"], "".join("<li>%s</li>" % p for p in pits)))

    parts.append('''  <section class="sec">
    <div class="no">04</div>
    <h2>%s</h2>
    <div class="try">%s%s</div>
    <details><summary style="cursor:pointer;color:var(--accent-blue);font-size:13.5px">%s</summary>
      <div class="fb good">%s</div>
    </details>
  </section>''' % (ui["quiz"], ui["think"], quiz[0], ui["reveal"], quiz[1]))

    navb = []
    if prev:
        navb.append('<a class="btn" href="%s">%s%s</a>' % (prev[1], ui["prev"], esc(prev[0])))
    navb.append('<a class="btn" href="%s">%s</a>' % (outline, ui["outline"]))
    if nxt:
        navb.append('<a class="btn pri" href="%s">%s%s →</a>' % (nxt[1], ui["nxt"], esc(nxt[0])))
    parts.append('''  <section class="sec" style="border-top:1px solid var(--border);padding-top:22px">
    <div class="no">05</div>
    <h2>%s</h2>
    <p>%s</p>
    <div class="pbtns" style="margin-top:16px">%s</div>
  </section>''' % (ui["sup"], app, "".join(navb)))

    if lang == "zh":
        kicker = "%s · %s · 第 %d 章 / 共 %d 章" % (course["code"], cname, int(ch["no"]), course["total"])
    else:
        kicker = "%s · %s · Chapter %d %s %d" % (course["code"], cname, int(ch["no"]), ui["total"], course["total"])

    hero = '''  <div class="hero">
    <div class="kicker">%s</div>
    <h1>%s</h1>
    <p class="sub">%s</p>
    <div class="meta">%s</div>
  </div>''' % (esc(kicker), esc(title), hook, ui["meta"])

    script = '''<script>
(function(){
  var CFG = %s;
  try{ EXF.mount({svg:'fg%s', ro:'ro%s', ctrl:'ctrl%s', pb:'pb%s', cfg:CFG}); }catch(e){ console.error(e); }
})();
</script>''' % (cj, sfx, sfx, sfx, sfx)

    title_tag = ("第%s章 %s · %s" % (ch["no"], title, cname)) if lang == "zh" else ("Chapter %s %s · %s" % (ch["no"], title, cname))
    return hero + "\n" + "\n".join(parts) + "\n" + script, title_tag


def render_page(course, ch, ch_en, prev, prev_en, nxt, nxt_en):
    zh_body, zh_title = render_body(course, ch, ch_en, prev, nxt, "zh", "", UI["zh"])
    en_body, en_title = render_body(course, ch, ch_en, prev_en, nxt_en, "en", "_en", UI["en"])
    home = "../../../index.html"
    outline = "../%s.html" % course["slug"]
    return '''<!DOCTYPE html>
<html lang="zh-CN" data-theme="slate" data-lang="zh">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="../../../assets/style.css">
<link rel="stylesheet" href="../../../assets/explorable.css">
<style>
  details{{margin:6px 0 0}}
  details summary{{list-style:none;outline:none}}
  details summary::-webkit-details-marker{{display:none}}
</style>
</head>
<body>
{topbar}

<main class="ex">
<div id="zh-root" data-title="{ztitle}">
{zh}
</div>
<div id="en-root" data-title="{etitle}" style="display:none">
{en}
</div>
</main>

<script src="../../../assets/ex-engines.js"></script>
<script src="../../../assets/site.js"></script>
<script src="../../../assets/i18n.js"></script>
</body>
</html>
'''.format(title=zh_title, ztitle=zh_title, etitle=en_title,
                 topbar=TOPBAR.format(home=home, outline=outline), zh=zh_body, en=en_body)


def main():
    args = sys.argv[1:]
    only = args[args.index("--only") + 1].split(",") if "--only" in args else None
    total = 0
    missing_en = []
    for f in sorted(CONTENT.glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        course = data["course"]
        if only and course["slug"] not in only:
            continue
        chapters = sorted(data["chapters"], key=lambda c: c["no"])
        enf = CONTENT_EN / f.name
        en_map = {}
        if enf.exists():
            en_data = json.loads(enf.read_text(encoding="utf-8"))
            en_map = {c["no"]: c for c in en_data["chapters"]}
        for c in chapters:
            if c["no"] not in en_map:
                missing_en.append("%s/%s" % (course["slug"], c["no"]))
        outdir = WEB / course["dir"] / course["slug"]
        outdir.mkdir(parents=True, exist_ok=True)
        for i, ch in enumerate(chapters):
            def nb(j, lang):
                c = chapters[j]
                if lang == "zh":
                    return (c["t"], "%s-%s.html" % (c["no"], c["slug"]))
                return (en_map.get(c["no"], {}).get("t", c["t"]), "%s-%s.html" % (c["no"], c["slug"]))
            prev = nb(i - 1, "zh") if i > 0 else None
            prev_en = nb(i - 1, "en") if i > 0 else None
            nxt = nb(i + 1, "zh") if i < len(chapters) - 1 else None
            nxt_en = nb(i + 1, "en") if i < len(chapters) - 1 else None
            page = render_page(course, ch, en_map.get(ch["no"]), prev, prev_en, nxt, nxt_en)
            (outdir / ("%s-%s.html" % (ch["no"], ch["slug"]))).write_text(page, encoding="utf-8")
            total += 1
        print("%-16s pages=%d (en=%d)" % (course["slug"], len(chapters), len(en_map)))
    print("TOTAL PAGES", total, "MISSING_EN", len(missing_en), missing_en[:10])


if __name__ == "__main__":
    main()
