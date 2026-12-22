# AGENTS.md - 项目说明文件

## 项目名称
**Embodied AI Tutorial**（具身智能教程仓库）

## 项目定位
面向全球用户的开源具身智能课程体系，覆盖三大方向：
- **电子信息工程**：硬件与电机控制
- **机器人工程**：运动控制与 ROS
- **人工智能**：AI 算法

## 课程体系结构

### 基础课程（6门，按依赖顺序；卡片标注 电子类 / 运动控制类 / 算法类）
1. ★ 人工智能数学基础（算法类）：高等数学 + 线性代数 + 概率论与数理统计
2. Python编程基础（含数据分析）（算法类，前置：数学）
3. ★ 机器人技术基础（运动控制类，前置：线代；建议同步修电子技术基础）
4. ★ 电子技术基础（电子类）：电路分析 + 模拟电子 + 数字电子 + 信号与滤波基础
5. C语言基础（电子类，含栈/队列/链表/环形缓冲/查找排序等数据结构）
6. C++编程基础（运动控制类，前置：C 语言）

### 核心课程（10门，按前后依赖顺序）
- 电子类：1. 嵌入式系统（含C语言基础、传感器驱动与RTOS、总线）→ 2. 电机驱动控制（含电机学原理与驱动板PCBA设计）
- 算法类：3. 机器学习与深度学习（含模仿学习基础）→ 4. 计算机视觉（含VLM基础）→ 5. 强化学习（含PPO/SAC/sim2real）→ 6. 自然语言处理（含Transformer/LLM）→ 7. 端侧AI部署与优化（含VLA端侧部署）
- 运动控制类：8. ROS2基础 → 9. 智能感知与导航控制 → 10. 机器人驱动与控制

### 实践课程（5个产品，路线B：软件先学）
1. 电机驱动开发板（STM32G + BLDC）
2. 平衡车（电机驱动控制实验）
3. 桌面机器人（ESP32-S3 + Python服务端 + 小程序）
4. 智能机械臂小车（下位机STM32 + 上位机RK3566/RK3576，ROS2，4麦克纳姆轮 + 6DOF机械臂 + 激光雷达 + 深度相机）
5. 人形陪伴机器人（1米本体 + 灵巧手，WBC/MPC + VLA）

## 硬件选型
- **核心课程**：STM32（主推）
- **实践课程**：ESP32（阶段2）、RK3566/RK3576（上位机）

## 软件栈
- FreeRTOS、ROS2、PyTorch/TensorFlow、KiCad/Altium Designer、OpenAI API、微信小程序

## 中英文双语
仓库提供中文和英文两套文档，面向全球用户。

**强制规则（自 2026-12-22 起）：英文版一律由 `.agent/skills/en-course-localizer/` 生成，不再用裸机翻顶替。**
- 任何中文课程内容的新增或修改（`tools/content/*.json`、手写章节页 HTML、目录页、首页卡片、大纲），必须**同步交付英文**：
  1. 先读 `en-course-localizer/SKILL.md`，按其六类专家分工与 `references/glossary.md` 术语表翻译，文风按 `references/style-guide.md`；
  2. 引擎页改 `tools/content_en/<course>.json` → `python tools/gen_chapters.py --only <slug>` → `python tools/link_chapters.py`；
  3. 手写页静态文本：改 `tools/hand_misc_en.json` / 重跑 `make_en_pages.py`；内联脚本中文必须用 `T('中文','English')` 包住（`tools/i18n_hand_scripts.py` + `tools/hand_script_en.json`）；新增零散界面词写入 `tools/hand_misc_en.json` 后 `python tools/build_i18n_pages.py`；
- 语言/主题靠 `localStorage` 跨页保持，切换语言会整页重载（`web/assets/site.js`），新页面的内联脚本必须能在重载后按 `data-lang` 输出对应语言。
- 交付前必须通过：`python tools/check_en_coverage.py --syntax` 与 `python tools/check_en_coverage.py`，**英文视图可见中文残留必须为 0**（219 页基线）。
- 现有英文译文如需提升质量（机翻稿 → 专家稿），同样走这个技能与术语表，而不是另起炉灶。

## Agent Skills 目录结构（唯一源：`.agent/skills/`）
所有项目技能统一放在 **`.agent/skills/<skill-name>/`**（目录名统一为 `.agent/` 单数，不新建 `.agents/`）。
单个技能结构：`SKILL.md`（frontmatter: name/description）+ `references/` + `examples/`。

**规则**：
1. `.agent/skills/` 是技能的唯一源（single source of truth），技能文件只改这里，不在其它目录复制第二份。
2. 任何智能体/客户端应用的技能目录都用**链接**指向 `.agent/skills/`，不复制：
   - WorkBuddy 用户级：`~/.workbuddy/skills/<skill-name>` → 目录联接/软链指向 `.agent/skills/<skill-name>`
   - WorkBuddy 工作区级（可选）：`<workspace>/.workbuddy/skills/<skill-name>` → 同上
   - Claude Code：`<repo>/.claude/skills` → 目录联接/软链指向 `<repo>/.agent/skills`
   - 其它智能体应用的 skills 目录同理：只链接，不复制
3. Windows 建目录联接（无需管理员）：
   `New-Item -ItemType Junction -Path "<目标技能目录>" -Target "<repo>\.agent\skills\<skill-name>"`
   macOS/Linux：`ln -s "<repo>/.agent/skills/<skill-name>" "<目标>"`（整目录可 `ln -s "<repo>/.agent/skills" "<目标>/skills"`）
4. 新增/修改技能后：只改 `.agent/skills/` 源；如新增技能，需在对应客户端目录补建链接，并**新开会话/重启**刷新斜杠菜单。

当前 `.agent/skills/` 内技能：
- `ui-style-manager`（界面风格管理器 · 管理界面风格约束，后续生成界面时跟随约束）
- `course-outline-researcher`（课程大纲研究员 · 给课程名+简介，联网调研同类课程、做覆盖度对比与取舍，输出章节大纲/前置/后续应用/讲解方法/来源）
- `beginner-course-explainer`（初学者课程讲解 · 依据大纲或课程名+简介，按科普+图解方案逐章讲解；含 3B1B 发现式等讲法模式与网页交互式规范）
- `web-explorable-article`（可探索图文 · 把一个原理/一章课程做成**单栏文章式**交互网页：图随正文内联、每节一张独立互动图 + 读者动手（拖/猜/勾/挑战）；**不做视频、不做幻灯片、不做两栏 sticky 常驻图**。用户要“用网页展示原理/课程”“精致的交互页”时使用）
- `web-style-reviewer`（网页风格与显示审核专家 · 页面模板：章节页/目录页/首页/组件类；设计令牌与五主题对比度基线；八维视觉评分 100 分 + 7 条阻断项 + 5 主题×3 宽度×2 语言抽检矩阵；`scripts/style_audit.py` 静态审计，基线报告 `docs/reviews/style/_audit.md`）
- `beginner-lens-reviewer`（初学者视角审稿 · 以零基础读者身份逐段审读课程页，标出术语过早/缺先行动作/跳跃/无动机公式/一节多概念，给出逐句修改与复评分；交付课程内容前必过一遍）
- `en-course-localizer`（英文课程本地化专家 · 把中文课程内容本地化为专业英文：编程语言/算法/体系结构/电子机器人/AI 数学五类专家接力 + 英文教学编辑润色 + 统一术语表 `references/glossary.md` + 文风规范；配套 `tools/check_en_coverage.py` 渲染级校验，英文视图中文残留必须为 0）
- `course-quality-reviewer`（课程质量评审专家 · 八维量表 100 分：正确性 20 / 认知起点 15 / 动机与发现式 15 / 讲解深度 15 / 互动图 10 / 结构与节奏 10 / 检测与迁移 10 / 语言可读性 5；证据到句、问题分级、阻断一票否决、给改法、复判与复评；支持预检队列 `scripts/review_queue.py` + 分层抽样）
- `domain-expert-reviewer`（技术领域课程评审专家 · 电子信息 / 人工智能 / 机器人 / 具身智能四方向；四套领域检查表 + `errata.md` 高频勘误库 + `verification.md` 动手核验；T1–T6 领域专项评分与红线一票否决；`scripts/domain_map.py` 做课程→领域路由）
- `beginner-sim-learner`（高中水平初学者试用专家 · 预设画像 A「刚高中毕业、理科中等」并严守知识白名单，按 0 激活→1 预读先猜→2 逐节读→3 动手→4 自测先答→5 复盘→6 讲解路径审计 真的学一遍；除预测/卡点/误解/自测错误答案/前置缺口外，还判断讲解步骤与逻辑是否容易理解：讲解链 + 四性（顺序/连续/粒度/显式）+ 断点 + 逻辑自检 + 可理解性三档 顺/勉强/掉线；不评分，只给证据）
- （全局技能 `architecture-diagram-v2` 位于用户级 `~/.workbuddy/skills/`，不随仓库分发）

## 界面风格约束（UI Style Manager）
> 新建/改版任何网页前先读 `web-style-reviewer`（模板 + 令牌 + 清单）；交付前跑 `python .agent/skills/web-style-reviewer/scripts/style_audit.py` 并按清单截图抽检（5 主题 × 1440/1024/390 × 中英）。
后续生成任何界面内容时，跟随 `.agent/skills/ui-style-manager/SKILL.md` 约束：
- 主题配色约束（5种主题：slate/midnight/cyberpunk/aurora/terminal，用CSS变量引用）
- 下拉样式约束（跟随主题配色，用CSS变量引用）
- 字体规范约束（Noto Sans CJK SC / Segoe UI / monospace）
- 动画规范约束（reveal/card/pulse/pill动画，跟随主题配色）
- 中英文切换约束（data-zh/data-en + navigator.language系统判断）

默认配置：默认主题 slate（浅色科技风）、默认语言 zh（中文）、风格切换器右上角下拉 `<select>`、语言切换器右上角下拉 `<select>`、系统语言判断 navigator.language 自动判断中文/英文。

## Git 配置
- `.gitignore` 忽略 `.agent/` 和 `.claude/` 目录
- MIT License
- Public visibility

## 讲解风格约定（科普 + 图解 + 初学者）
当用户要求讲解课程内容/算法时，默认按以下方式：
- 受众：零基础初学者（高中数学基础、Python 入门即可），少术语、不堆证明。
- 每讲固定结构：①一句话结论 ②生活/机器人场景类比 ③图解（优先用内联 SVG/示意图/流程图/曲线图，标注输入/输出/变量）④数学定义与公式（逐符号解释）⑤算法步骤 ⑥手算小例子 ⑦常见误区 ⑧一道自测题 ⑨与后续课程的关系。
- 图解要求：每个知识点至少 1 张图；用颜色区分输入/输出/参数；文字用图中箭头或图外说明，图后配「看图说话」三句话。
- 难度控制：一次只讲一个概念（800-1200 字）；先直觉后公式；不展开测度论/泛函等过度数学。
- 学习顺序：先给初学者路线图（阶段 → 每阶段图 + 小实验），再逐讲展开；每次先列大纲，经确认后再展开细节。
## 课程质量门（交付前必过）
新增或大改课程章节后，按顺序过两道门，再交付：
1. **试学**（`beginner-sim-learner`，画像 A：刚高中毕业、理科中等）：六步试学 + **讲解路径审计**（讲解链、四性：顺序/连续/粒度/显式、断点、逻辑自检）→ 写 `docs/learner-logs/<course>/<nn>-<slug>.md`，更新 `docs/learner-state.md`（掌握表 / 误解表 / 悬空问题 / 前置缺口）；判定"卡住/掉线"或出现"补错链" → 先改内容。
2. **领域技术评审**（`domain-expert-reviewer`）：按 `scripts/domain_map.py` 路由到检查表与勘误库，动手核验公式/代码/量级，按 T1–T6 打分 → `docs/reviews/domain/`；有红线或 < 80 → 先修技术问题。
3. **教学法评审**（`course-quality-reviewer`）：先跑预检 `python .agent/skills/course-quality-reviewer/scripts/review_queue.py`，再按八维量表精评 → 报告写入 `docs/reviews/<course>/`；总分 < 80 或出现阻断缺陷 → 打回修改并复评。
- 批量体检（16 门课）：预检全量 + 每门课至少 3 章精评（CH-01、中间章、最后一章）+ 自动标记/低分章全评；避免只评"好写的章"。
- 评审只给证据与改法，不由作者自评；试学与评审分开做（先试学拿证据，再评审判分）。
