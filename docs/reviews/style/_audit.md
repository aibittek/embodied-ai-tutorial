# 网页风格与显示 · 静态审计报告

- 生成：`python .agent/skills/web-style-reviewer/scripts/style_audit.py`
- 审计项：主题令牌对比度、硬编码颜色、SVG 可访问性、img alt、固定宽、基础结构、双语属性、外链资源

## 一、主题令牌对比度（WCAG AA 4.5）

| 主题 | 配对 | 对比度 | 判定 |
|---|---|---|---|
| slate | `--text-muted` / `--bg-base` | 2.45 | 偏低，需处理 |
| slate | `--text-muted` / `--bg-card` | 2.56 | 偏低，需处理 |
| slate | `--accent-amber` / `--bg-base` | 3.04 | 低于 4.5（见令牌表已知债） |
| slate | `--accent-teal` / `--bg-base` | 3.58 | 低于 4.5（见令牌表已知债） |
| slate | `--accent-rose` / `--bg-base` | 4.49 | 低于 4.5（见令牌表已知债） |
| midnight | `--text-muted` / `--bg-base` | 4.24 | 低于 4.5（见令牌表已知债） |
| midnight | `--text-muted` / `--bg-card` | 3.75 | 低于 4.5（见令牌表已知债） |
| cyberpunk | `--text-muted` / `--bg-base` | 4.05 | 低于 4.5（见令牌表已知债） |
| cyberpunk | `--text-muted` / `--bg-card` | 3.76 | 低于 4.5（见令牌表已知债） |
| aurora | `--text-muted` / `--bg-base` | 2.45 | 偏低，需处理 |
| aurora | `--text-muted` / `--bg-card` | 2.54 | 偏低，需处理 |
| aurora | `--accent-blue` / `--bg-base` | 2.68 | 偏低，需处理 |
| aurora | `--accent-amber` / `--bg-base` | 2.08 | 偏低，需处理 |
| aurora | `--accent-teal` / `--bg-base` | 2.45 | 偏低，需处理 |
| aurora | `--accent-rose` / `--bg-base` | 3.55 | 低于 4.5（见令牌表已知债） |
| aurora | `--accent-violet` / `--bg-base` | 4.09 | 低于 4.5（见令牌表已知债） |

> 完整表见 `.agent/skills/web-style-reviewer/references/design-tokens.md` §2。

## 二、页面结构/样式/可访问性发现

| # | 规则 | 严重度 | 页面 | 说明 |
|---|---|---|---|---|
| 1 | `W-EXCSS` | major | `web/courses/fundamentals/ai-math/01-vectors.html` | 章节页未引入 explorable.css |
| 2 | `W-SVG-A11Y` | major | `web/courses/core/embedded/01-what-is-embedded.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 340"） |
| 3 | `W-SVG-A11Y` | major | `web/courses/core/ml-dl/01-what-is-ml.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 360"） |
| 4 | `W-SVG-A11Y` | major | `web/courses/fundamentals/ai-math/01-vectors.html` | <svg> 缺 role=/aria-label（width="'+size+'" height="'+size+'" viewBox="0 0 '+size+' '+s） |
| 5 | `W-SVG-A11Y` | major | `web/courses/fundamentals/ai-math/02-matrices.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 420"） |
| 6 | `W-SVG-A11Y` | major | `web/courses/fundamentals/ai-math/02-matrices.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 300"） |
| 7 | `W-SVG-A11Y` | major | `web/courses/fundamentals/ai-math/03-eigen-svd-pca.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 320"） |
| 8 | `W-SVG-A11Y` | major | `web/courses/fundamentals/ai-math/03-eigen-svd-pca.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 340"） |
| 9 | `W-SVG-A11Y` | major | `web/courses/fundamentals/ai-math/04-tensor-conv.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 360"） |
| 10 | `W-SVG-A11Y` | major | `web/courses/fundamentals/c-lang/01-what-is-program.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 320"） |
| 11 | `W-SVG-A11Y` | major | `web/courses/fundamentals/c-lang/01-what-is-program.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 260"） |
| 12 | `W-SVG-A11Y` | major | `web/courses/fundamentals/c-lang/01-what-is-program.html` | <svg> 缺 role=/aria-label（id="f3" viewBox="0 0 660 190"） |
| 13 | `W-SVG-A11Y` | major | `web/courses/fundamentals/c-lang/01-what-is-program.html` | <svg> 缺 role=/aria-label（id="f4" viewBox="0 0 660 290"） |
| 14 | `W-SVG-A11Y` | major | `web/courses/fundamentals/c-lang/02-variables-and-types.html` | <svg> 缺 role=/aria-label（id="f3" viewBox="0 0 660 250"） |
| 15 | `W-SVG-A11Y` | major | `web/courses/fundamentals/c-lang/03-branch-and-loop.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 300"） |
| 16 | `W-SVG-A11Y` | major | `web/courses/fundamentals/c-lang/03-branch-and-loop.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 300"） |
| 17 | `W-SVG-A11Y` | major | `web/courses/fundamentals/c-lang/04-functions.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 300"） |
| 18 | `W-SVG-A11Y` | major | `web/courses/fundamentals/c-lang/04-functions.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 270"） |
| 19 | `W-SVG-A11Y` | major | `web/courses/fundamentals/cpp/01-c-to-cpp.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 300"） |
| 20 | `W-SVG-A11Y` | major | `web/courses/fundamentals/cpp/01-c-to-cpp.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 240"） |
| 21 | `W-SVG-A11Y` | major | `web/courses/fundamentals/cpp/01-c-to-cpp.html` | <svg> 缺 role=/aria-label（id="f3" viewBox="0 0 660 300"） |
| 22 | `W-SVG-A11Y` | major | `web/courses/fundamentals/cpp/01-c-to-cpp.html` | <svg> 缺 role=/aria-label（id="f4" viewBox="0 0 660 280"） |
| 23 | `W-SVG-A11Y` | major | `web/courses/fundamentals/cpp/02-classes-and-objects.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 300"） |
| 24 | `W-SVG-A11Y` | major | `web/courses/fundamentals/cpp/02-classes-and-objects.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 250"） |
| 25 | `W-SVG-A11Y` | major | `web/courses/fundamentals/cpp/03-ctor-dtor-raii.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 300"） |
| 26 | `W-SVG-A11Y` | major | `web/courses/fundamentals/cpp/03-ctor-dtor-raii.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 240"） |
| 27 | `W-SVG-A11Y` | major | `web/courses/fundamentals/cpp/04-inheritance-polymorphism.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 300"） |
| 28 | `W-SVG-A11Y` | major | `web/courses/fundamentals/electronics/01-what-is-electricity.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 360"） |
| 29 | `W-SVG-A11Y` | major | `web/courses/fundamentals/electronics/01-what-is-electricity.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 320"） |
| 30 | `W-SVG-A11Y` | major | `web/courses/fundamentals/electronics/01-what-is-electricity.html` | <svg> 缺 role=/aria-label（id="f3" viewBox="0 0 660 300"） |
| 31 | `W-SVG-A11Y` | major | `web/courses/fundamentals/electronics/02-series-parallel-divider.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 300"） |
| 32 | `W-SVG-A11Y` | major | `web/courses/fundamentals/electronics/02-series-parallel-divider.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 300"） |
| 33 | `W-SVG-A11Y` | major | `web/courses/fundamentals/electronics/02-series-parallel-divider.html` | <svg> 缺 role=/aria-label（id="f3" viewBox="0 0 660 320"） |
| 34 | `W-SVG-A11Y` | major | `web/courses/fundamentals/electronics/03-capacitor-inductor-rc.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 320"） |
| 35 | `W-SVG-A11Y` | major | `web/courses/fundamentals/electronics/03-capacitor-inductor-rc.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 280"） |
| 36 | `W-SVG-A11Y` | major | `web/courses/fundamentals/electronics/04-diode.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 320"） |
| 37 | `W-SVG-A11Y` | major | `web/courses/fundamentals/electronics/04-diode.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 280"） |
| 38 | `W-SVG-A11Y` | major | `web/courses/fundamentals/python/01-first-line.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 240"） |
| 39 | `W-SVG-A11Y` | major | `web/courses/fundamentals/python/02-variables-and-names.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 300"） |
| 40 | `W-SVG-A11Y` | major | `web/courses/fundamentals/python/02-variables-and-names.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 260"） |
| 41 | `W-SVG-A11Y` | major | `web/courses/fundamentals/python/03-containers.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 260"） |
| 42 | `W-SVG-A11Y` | major | `web/courses/fundamentals/python/03-containers.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 250"） |
| 43 | `W-SVG-A11Y` | major | `web/courses/fundamentals/python/04-conditions-loops-comprehensions.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 300"） |
| 44 | `W-SVG-A11Y` | major | `web/courses/fundamentals/robotics/01-what-is-robot.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 250"） |
| 45 | `W-SVG-A11Y` | major | `web/courses/fundamentals/robotics/01-what-is-robot.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 420"） |
| 46 | `W-SVG-A11Y` | major | `web/courses/fundamentals/robotics/02-pose-and-homogeneous-transform.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 340"） |
| 47 | `W-SVG-A11Y` | major | `web/courses/fundamentals/robotics/02-pose-and-homogeneous-transform.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 340"） |
| 48 | `W-SVG-A11Y` | major | `web/courses/fundamentals/robotics/02-pose-and-homogeneous-transform.html` | <svg> 缺 role=/aria-label（id="f3" viewBox="0 0 660 320"） |
| 49 | `W-SVG-A11Y` | major | `web/courses/fundamentals/robotics/03-rotation-representations.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 320"） |
| 50 | `W-SVG-A11Y` | major | `web/courses/fundamentals/robotics/03-rotation-representations.html` | <svg> 缺 role=/aria-label（id="f2" viewBox="0 0 660 300"） |
| 51 | `W-SVG-A11Y` | major | `web/courses/fundamentals/robotics/04-forward-kinematics-dh.html` | <svg> 缺 role=/aria-label（id="f1" viewBox="0 0 660 400"） |
| 52 | `W-EXTERNAL` | minor | `web/index.html` | 引用外部资源 https://github.com/aibittek/embodied-ai-tutorial |
| 53 | `W-FIXED-WIDTH` | minor | `web/courses/fundamentals/ai-math/01-vectors.html` | 固定 width:1060px（可能窄屏溢出） |
| 54 | `W-FIXED-WIDTH` | minor | `web/courses/fundamentals/ai-math/01-vectors.html` | 固定 width:860px（可能窄屏溢出） |
| 55 | `W-INLINE-STYLE` | minor | `web/courses/fundamentals/ai-math/01-vectors.html` | 页内 <style> 83 行（建议 ≤20，抽到共享 css） |

## 三、规则说明

- `W-HARDCOLOR`：内联/页内样式写死颜色 → 改用 `var(--token)`。
- `W-SVG-A11Y`：`<svg>` 缺 `viewBox`/`role="img"`/`aria-label`。
- `W-FIXED-WIDTH`：固定像素宽 > 400 → 改 `max-width`/百分比。
- `W-INLINE-STYLE`：页内 `<style>` 超 20 行 → 抽到共享 css。
- `W-STICKY`：正文出现 sticky → 违反单栏阅读原则。
- `W-SITEJS` / `W-EXCSS` / `W-VIEWPORT` / `W-THEME-ATTR`：主题/语言/布局基础设施缺失。
- `W-LABEL-I18N` / `W-PILL-I18N`：双语属性写法问题。
- `W-EXTERNAL`：引用外部资源（离线/隐私/可用性风险）。