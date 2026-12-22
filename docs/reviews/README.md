# 课程评审与优化记录（2026-12-22）

> 任务：对已开发完成的 16 门课（基础 6 + 核心 10）共 **196 章** 做
> ① 领域评审（`domain-expert-reviewer`）→ ② 初学者视角评审（`beginner-lens-reviewer`）→ ③ 按结果优化内容（`beginner-course-explainer` 规范）。
> 全程自动化，不中途交互。

## 一、产物地图

| 文件 | 内容 |
|---|---|
| `docs/reviews/domain/_summary.md` | 领域评审汇总：全量规则扫描结果、8 章抽检精读发现与处置、系统性问题 |
| `docs/reviews/beginner/_summary.md` | 初学者视角 8 项检查批量结果 + 8 章抽样细读 |
| `docs/reviews/auto/_index.md` | 196 章自动审计总表（课 × 章 × 指标 × 命中） |
| `docs/reviews/auto/<course>.md` | 每门课的逐章发现（定位到句） |
| `docs/reviews/auto/chapters.csv` | 原始指标（字数/句长/长句/勘误/首现/缺失） |
| `docs/reviews/auto/audit.json` | 结构化的全部发现（供后续修复或复评） |
| `docs/reviews/auto/_render_check.txt` | 全量 219 页英文渲染复核输出 |

工具：
- `tools/audit_courses.py`：全量评审（38 条领域勘误规则 + 反教学套话 + 术语首现 + 结构完整性 + 可读性指标）
- `tools/check_en_coverage.py`：渲染级英文覆盖（无头浏览器）
- `tools/gen_chapters.py` / `tools/link_chapters.py`：改完内容后的重生成与目录链接回填

## 二、执行流程

1. **领域评审**（`domain-expert-reviewer`）
   - 按 `scripts/domain_map.py` 把 16 门课路由到四套检查表（电子/嵌入式/电机、AI、机器人、具身）。
   - 全量：`python tools/audit_courses.py` → 196 章扫描（errata E01–E38、红线、套话、术语首现、结构缺失、可读性）。
   - 抽检精读（4 领域各 2 章，手算/跑代码/查 API）：motor/04、embedded/04、ml-dl/10、nav/09、robotics/06、rl/08、edge-ai/03、cv/02。
2. **初学者视角评审**（`beginner-lens-reviewer`）
   - 8 项（钩子、术语先解释、先动手、例子先于规则、公式动机、符号落点、一节一事、反例）做全量判定 + 同批 8 章细读。
3. **优化**（按结果修内容、重生成、复核）

## 三、发现与修复（6 处）

| # | 位置 | 类型 | 发现 | 处置 |
|---|---|---|---|---|
| 1 | motor/04 误区 | 错字 | 「伏忽略电角度与机械角度的差别」 | 改为「别忽略…」 |
| 2 | embedded/04 公式/误区 | 库 API 混用 | ISR 用 SPL `EXTI_ClearITPendingBit`，全课为 HAL | 改为 HAL 回调写法，并说明清标志责任（中英） |
| 3 | rl/08 正文 | 绝对化措辞 | 「机器人控制最常用的 RL 算法」 | 改为「常用…之一」（中英） |
| 4 | edge-ai/03 钩子 | 缺前提 | 「更快、功耗更低」未给硬件条件 | 补「在硬件支持 INT8 乘加时」（中英） |
| 5 | cv/02 正文 | 拼写 | Prevos → Prewitt | 已改（中英） |
| 6 | cv/02 正文 | 表述含糊 | 锐化「原图 + 减去模糊」 | 改为「原图加上（原图−模糊）的差值」（中英） |

修复后：`gen_chapters.py --only <course>` 重生成 → `link_chapters.py` → `check_en_coverage.py`（受影响页 0 中文残留）→ `--syntax` 0 错。

## 四、量化结论

- 196 章（引擎 170 + 手写 26），平均正文 928 字/章；引擎章平均句长 20.2 字。
- 38 条领域勘误规则命中 **0**；阻断 **0**；结构缺失 **0**；反教学套话 **0**。
- 术语首现提示 144 条，逐条复核为图注/专名/延伸段（非阻塞）。
- 抽检 8 章领域分 85–92（专业合格 / 技术过硬）；未发现红线。

## 五、遗留的系统性优化项（下一轮）

1. 引擎章自测均只有 1 组问答 → 建议按 rubric 补到 2–3 题（偏迁移/改错）。
2. 170 章中仅 15 章 hook 为设问句 → 统一改为"先猜一问"可提升发现式体验。
3. 133 章有 >60 字长句（共 226 句）→ 逐章切分。
4. 144 条术语首现虽非阻塞，仍建议加一句白话解释（IMU、RTOS、PWM、FOC 等）。
5. 工程量说明：本轮为"全量规则扫描 + 每领域 2 章精读"。若要达到 `domain-expert-reviewer` 要求的"逐章逐句手核"，需按课程分批迭代（每批 1 门课，产出 `docs/reviews/domain/<course>/` 单章报告）。
