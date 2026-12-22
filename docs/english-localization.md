# 英文版本地化说明（English Localization）

> 技能入口：`.agent/skills/en-course-localizer/SKILL.md`（英文课程本地化专家，已链接到 `~/.workbuddy/skills/en-course-localizer`）。

## 1. 为什么做这个技能

原来的英文版由批量机翻产出：外壳（导航/主题/语言下拉）和正文有了英文，但
- 语言选择不跨页保持（在目录切了 English，点进章节又变回中文）；
- 个别段落/标题/图轴标签仍是中文（机翻漏字段）；
- 26 个手写章节页的**交互图、读数、按钮、代码注释**是脚本里写死的中文。

所以建一个"专家团队"技能：把中文源按**专业术语表 + 英文教学文风**重写成英文，而不是逐句机翻。

## 2. 专家团队（六类角色）

| 角色 | 负责 | 代表术语 |
|---|---|---|
| 编程语言 / CS | C/C++/Python 语义、编译、内存 | dereference、undefined behavior、RAII |
| 算法与数据结构 | 复杂度、栈/队列/链表/哈希 | LIFO/FIFO、amortized O(1)、binary search |
| 体系结构 / 嵌入式硬件 | MCU、总线、中断、RTOS | ISR、preemption、ring buffer、flash（不是 burn） |
| 电子 / 机器人控制 | 电路、运动学、控制 | potential difference、homogeneous transformation、Jacobian、singularity |
| AI / 数学 | 线代、概率、优化、ML/CV/NLP/RL/端侧 | tensor、gradient、cross-entropy、quantization、distillation |
| 英文教学写作编辑 | 学习者语气、句长、去中式英语 | 主动语态、第二人称、sentence case 标题 |

配套文件：
- `references/glossary.md`：分域术语表（约 300 条，首选译法唯一，✗ 标注禁用译法）
- `references/expert-team.md`：每个角色的审校清单 + 打回示例
- `references/style-guide.md`：英文教学文风规范
- `references/pipeline.md`：本仓库的注入机制与命令
- `scripts/check_en_coverage.py`：渲染级中文残留检查

## 3. 本轮修复与改造

| 项目 | 处理 |
|---|---|
| 语言/主题不跨页 | `web/assets/site.js` 用 `localStorage`（`pp_lang` / `pp_theme`）保存；语言变化后 `location.reload()`，让脚本按新语言重绘 |
| 顶栏"风格/语言"标签 | 全站 205 个页面补 `data-zh/data-en`；生成器模板同步修正 |
| 引擎页漏译 23 个字段 | `tools/content_en/{c-lang,ml-dl}.json` 按术语表补译（struct/enum、堆、梯度下降、逻辑回归/交叉熵），重生成页面 |
| 手写页静态文本漏块 | `tools/make_en_pages.py` 的块级正则 `<li` 误匹配 `<link`，导致其后的 h1/p/h2 整段被跳过 → 加 `\b` 修正，`--force` 重注入全部手写页与目录页 |
| 手写页内联脚本中文 | 481 个片段 → `T('中文','English')`（`tools/i18n_hand_scripts.py` + `tools/hand_script_en.json`），对象字面量键改成计算属性 `[T(...)]` |
| 代码注释/滑块标签/按钮 | 211 条零散文本 → `tools/hand_misc_en.json`，由 `tools/build_i18n_pages.py` 写进 `assets/i18n-pages.js` 的 `__EN_MISC`，按文本节点精确替换 |
| 目录页英文脚本 404 | 注入路径按页面深度计算（目录页 `../../assets/`，章节页 `../../../assets/`） |
| 首页"开始学习"与胶囊标签 | 补 `data-en`，胶囊内文字包一层 `span[data-zh][data-en]` |

## 4. 校验

```bash
python tools/gen_chapters.py            # 重生成 170 个引擎章节页
python tools/link_chapters.py           # 目录页链接按章节号回填
python tools/check_en_coverage.py --syntax   # 内联脚本 node --check
python tools/check_en_coverage.py --jobs 6   # 无头 Edge 以 en-US 渲染 219 页，统计可见中文
```

判定标准：**英文视图里可见中文残留 = 0**。

## 5. 已知取舍

- 手写页内联脚本的 481 条译文与 211 条零散文本目前是"术语表约束的初稿"（术语后处理 + 人工抽修），仍可继续用本技能逐条润色：改 `tools/hand_script_en.json` / `tools/hand_misc_en.json` 后跑
  `python tools/i18n_hand_scripts.py --apply`（只对未改造页面生效，已改造页面需改页面内英文参数）与 `python tools/build_i18n_pages.py`。
- `tools/content_en/*.json` 里的长段落仍是早期机翻稿，可按 `references/glossary.md` 逐章替换为专家译稿；改完重跑 `gen_chapters.py` 即可。
