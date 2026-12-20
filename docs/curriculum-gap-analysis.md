# 实践课程倒推前置课程 · 缺口分析 / Reverse Prerequisite Gap Analysis

> 分析日期：2026-12-20
> 分析对象：现有课程体系（原8门基础 + 12门核心 + 5个实践产品；经必要性精简与方向融合后为 **3门基础（每方向1门融合基础课）+ 10门核心 + 5个实践产品**，见 `docs/course-necessity-analysis.md` 与 `docs/course-content-mapping.md`）
> 终极目标：通用复杂具身智能——腿式平衡底盘 + 机械臂 + 自主决策导航（VLN/VLA）+ MPC/WBC 全身控制

---

## 一、分析方法

从终极产品出发，先拆出它需要的能力模块，再对每个模块追问"这门能力由哪门课、哪个实验承载"，最后标注 **已覆盖 / 部分覆盖 / 缺失** 三档，得到缺口清单。

```
终极产品（人形） → 能力模块 → 所需理论/工具 → 核心课 → 基础课 → 实践产品
```

---

## 二、终极产品（人形）的能力分解

| # | 能力模块 | 人形上的具体体现 | 关键理论与工具 |
|---|----------|------------------|----------------|
| A | 本体结构 | 人形骨架、关节模组、灵巧手、精密传动 | 机构学、结构设计、减速器/丝杠选型、FEA |
| B | 驱动执行 | 关节无刷电机 FOC、力矩控制、总线舵机 | 电机学、FOC、CAN/RS485/EtherCAT、RTOS |
| C | 腿式平衡与全身控制 | 双足/轮腿平衡、行走、抗扰 | 状态估计（IMU+编码器 EKF）、LQR、MPC、WBC、强化学习 locomotion |
| D | 操作（臂/手） | 6自由度臂运动、抓取、力控 | 运动学/动力学、轨迹规划、逆解、阻抗控制、抓取 |
| E | 感知 | 视觉、点云、多模态融合（视觉+触觉+本体） | CV、3D视觉、多模态融合、状态估计 |
| F | 导航 | SLAM、Nav2、路径规划、语言导航 | ROS2、SLAM、路径规划、VLN（视觉语言导航） |
| G | 智能决策与交互 | VLA 策略、模仿学习、LLM 对话、任务规划 | 深度学习、CV、RL、Transformer/LLM、模仿学习、VLA/VLM、端侧部署 |
| H | 系统工程与工具 | ROS2 集成、仿真、数据闭环、硬件设计 | ROS2、Gazebo/MuJoCo/Isaac、数据采集与训练部署闭环、原理图/PCB |

---

## 三、现有课程对能力模块的覆盖度

### 3.1 基础课程（8门）

| 课程 | 方向 | 支撑的能力模块 | 评价 |
|------|------|----------------|------|
| 电子基础与分析 | 电子信息 | B | ✔ 入门足够 |
| 模拟电子技术 + 数字电子技术 | 电子信息 | B | ✔ |
| 信号与系统分析 | 电子信息 | B、E（滤波/DSP） | ✔ |
| 机械设计与 CAD | 机器人 | A | ✔ 机构/零件/建模/FEA 闭环 |
| 运动控制原理 | 机器人 | C、D | △ 有 PID/运动学/动力学/轨迹/力控/WBC 理论，但**没有明确 LQR/MPC 落地、状态估计** |
| 电机学 | 机器人 | B | ✔ 原理层 |
| 人工智能数学基础 | 人工智能 | G | ✔ |
| Python与数据分析 | 人工智能 | G、H | ✔ |

### 3.2 核心课程（12门）

| 课程 | 方向 | 支撑的能力模块 | 评价 |
|------|------|----------------|------|
| C 语言基础 | 电子信息 | B、H | ✔ |
| 嵌入式系统（含传感器驱动与RTOS） | 电子信息 | B、E | ✔ RTOS/传感器驱动；**△ 未明确 CAN/RS485/EtherCAT 总线** |
| 电机驱动控制 | 电子信息 | B | ✔ FOC/伺服/BLDC |
| 原理图与PCB设计 | 电子信息 | H | ✔ |
| ROS2基础 | 机器人 | F、H | ✔ 节点/消息/导航框架；**△ 未明确 Gazebo 仿真** |
| 智能感知与导航控制 | 机器人 | E、F | ✔ SLAM/路径规划 |
| 机器人驱动与控制（含机械臂关节动力学） | 机器人 | D、A | ✔ 臂动力学/轨迹/抓取；**△ 力控/阻抗控制、关节模组选型偏薄** |
| 机器学习与深度学习 | 人工智能 | G | ✔ |
| 计算机视觉 | 人工智能 | E、G | ✔ |
| 强化学习 | 人工智能 | G、C | △ 有 Q-learning/策略梯度；**缺 PPO/SAC、并行仿真训练、sim2real** |
| 自然语言处理（含Transformer） | 人工智能 | G | ✔ Transformer 基础 |
| 端侧AI部署与优化 | 人工智能 | G、H | ✔ 量化/推理加速；**△ 缺训练-部署数据闭环、VLA 模型部署** |

### 3.3 覆盖度总表

| 能力模块 | 覆盖度 | 说明 |
|----------|--------|------|
| A 本体结构 | ✔ | 机械设计与CAD + 机器人驱动与控制 |
| B 驱动执行 | ✔ | 电机学 + 电机驱动控制 + 嵌入式系统 |
| C 腿式平衡与全身控制 | **✘ 关键缺口** | 只有理论（运动控制原理的WBC/MPC），实践只有两轮PID（平衡车），缺状态估计、LQR/MPC落地、腿式平台、仿真、RL locomotion |
| D 操作 | ✔（力控△） | 机器人驱动与控制；力控/阻抗控制需加强 |
| E 感知 | ✔（多模态融合△） | CV + 智能感知与导航；多模态（视觉+触觉+本体）融合缺 |
| F 导航 | ✔（VLN✘） | ROS2 + 智能感知与导航；VLN 无承载 |
| G 智能决策与交互 | **△ 较大缺口** | ML/DL、CV、RL、NLP、端侧部署齐；缺**模仿学习（ACT/Diffusion Policy）、VLA/VLM、世界模型** |
| H 系统工程与工具 | **△ 缺口** | ROS2、PCB 有；缺**机器人仿真（Gazebo/MuJoCo/Isaac）**、数据采集与训练-部署闭环 |

---

## 四、实践产品链的能力映射

| 顺序 | 实践产品 | 承载能力 | 合理性 |
|------|----------|----------|--------|
| 1 | 电机驱动开发板（STM32G） | B 驱动执行（FOC、三相控制） | ✔ 人形关节驱动的微缩版 |
| 2 | 平衡车 | C 平衡控制（串级PID）、B 电机驱动、PCB | ✔ 控制入门，但只到**两轮 PID**，离腿式平衡差两级 |
| 3 | 桌面机器人（小智AI） | G 交互（ASR/LLM/TTS/MCP）、H 端侧部署 | ✔ 可作为人形头部/交互模块的雏形 |
| 4 | 智能机械臂小车 | D 操作（臂+抓取）、E/F 导航（SLAM/Nav2）、ROS2 | ✔ "导航简化版"合理；可加语言指令导航作为 VLN 雏形 |
| 5 | 人形陪伴机器人 | C+D+E+F+G+H 全栈 | ⚠ 需要前面所有缺口补齐后才成立 |

**结论：产品链方向合理，但从「平衡车（两轮PID）」到「人形（腿式MPC/WBC+RL）」跨度最大，中间缺 1~2 级台阶。**

---

## 五、缺口清单（按优先级）

### P0 — 不做人形就做不出来

1. **腿式平衡控制落地**：状态估计（IMU+关节编码器 EKF/UKF）、LQR、MPC、WBC 的实现；现有「运动控制原理」只到理论，「平衡车」只到两轮 PID。
2. **机器人仿真**：Gazebo / MuJoCo / Isaac Gym；RL locomotion、sim2real、低成本试错都依赖它，目前全链路缺失。
3. **强化学习进阶**：PPO/SAC、并行仿真训练、sim2real；现有强化学习课程偏 Q-learning/策略梯度基础。
4. **模仿学习与 VLA**：ACT / Diffusion Policy、VLM、VLA 策略、VLN（视觉语言导航）；现在只在「NLP（Transformer）」「计算机视觉」有零件，没有组装成 VLA/VLN 的课程或模块。

### P1 — 强烈建议补

5. **多模态感知融合**：视觉 + 触觉 + 本体感知融合（人形实验已提到，但核心课无承载）。
6. **通信总线与实时控制**：CAN / RS485 / EtherCAT、RTOS 实时性调优（嵌入式中只写了中断与 FreeRTOS）。
7. **力控 / 阻抗控制**：臂和腿的接触控制（现有「机器人驱动与控制」偏轨迹与抓取）。

### P2 — 可并入现有课程

8. **关节模组选型**：减速器/背隙/编码器/丝杠（可并入「机器人驱动与控制」或「机械设计与CAD」）。
9. **数据闭环**：机器人数据采集、标注、训练-部署闭环（可并入「端侧AI部署与优化」）。
10. **人形本体结构设计**：可并入「机械设计与CAD」的高阶案例。

---

## 六、两条修补路线

### 路线 1：最小改动（不加课，向现有课注水）

| 现有课程 | 补充内容 |
|----------|----------|
| 运动控制原理（基础） | 明确加入：状态空间/LQR、MPC、状态估计（EKF）与 WBC 并列 |
| 强化学习（核心） | 明确加入：PPO/SAC、并行仿真训练、sim2real |
| ROS2基础（核心） | 明确加入：Gazebo 仿真与 RViz 可视化 |
| 机器人驱动与控制（核心） | 明确加入：力控/阻抗控制、关节模组（减速器/编码器/背隙） |
| 端侧AI部署与优化（核心） | 明确加入：训练-量化-部署数据闭环、VLA/大模型端侧部署 |
| 嵌入式系统（核心） | 明确加入：CAN/RS485/EtherCAT 总线、RTOS 实时性 |
| 实践链 | 平衡车之后增加「轮腿平衡 / 双足步态」小实验；机械臂小车加语言指令导航（VLN 雏形）；人形实验内设 VLA/模仿学习模块 |

### 路线 2：加 3 门核心课（把人形做扎实）

1. **机器人仿真与 sim2real**：Gazebo/MuJoCo/Isaac Gym、域随机化、sim2real。
2. **机器人状态估计与全身控制**：EKF/UKF、LQR、MPC、WBC、腿式/轮腿平衡。
3. **模仿学习与 VLA**：ACT/Diffusion Policy、VLM、VLA 策略、VLN、多模态融合。

> 路线 1 改动小、见效快，但人形部分仍偏"实践课现场教"；路线 2 体系完整，核心课程总数变为 15 门（4+4+7 或 4+4+5+3 视方向归属）。

---

## 七、倒推依赖图（目标 → 课程）

```mermaid
flowchart TD
    H["人形陪伴机器人<br/>腿式平衡底盘 + 机械臂 + VLA/VLN + MPC"]
    H --> M1["腿式平衡 / 全身控制"]
    H --> M2["机械臂操作 / 抓取"]
    H --> M3["自主导航 / VLN"]
    H --> M4["多模态交互 / VLA"]
    H --> M5["驱动执行 / 关节模组"]
    H --> M6["本体结构 / 灵巧手"]

    M1 --> S1["运动控制原理（PID/运动学/动力学/WBC 理论）"]
    M1 --> G1["缺口: 状态估计 + LQR/MPC 落地"]
    M1 --> G2["缺口: 机器人仿真 + RL locomotion"]

    M2 --> S2["机器人驱动与控制（臂动力学/轨迹/抓取）"]
    M2 --> G3["缺口: 力控/阻抗/关节模组"]

    M3 --> S3["ROS2 基础 + 智能感知与导航控制"]
    M3 --> G4["缺口: VLN 视觉语言导航"]

    M4 --> S4["ML/DL + 计算机视觉 + 强化学习 + NLP(Transformer) + 端侧AI部署"]
    M4 --> G5["缺口: 模仿学习 / VLA / 多模态融合"]

    M5 --> S5["电机学 + 电机驱动控制 + 嵌入式系统"]
    M5 --> G6["缺口: CAN/RS485/EtherCAT 总线"]

    M6 --> S6["机械设计与 CAD + 机器人驱动与控制"]
```

---

## 八、总体结论

1. **基础层与执行层（B、A、D、E、F）基本满足**，电子信息、机器人、AI 三条线的主干课程是通的。
2. **最大缺口在 C（腿式平衡与全身控制）和 G（VLA/模仿学习）**：前者只有理论没有落地与仿真，后者只有零件（CV/RL/Transformer）没有组装。
3. **实践链"驱动板 → 平衡车 → 桌面机器人 → 机械臂小车 → 人形"方向正确**，但需要在平衡车与人形之间补一级腿式/轮腿平衡与仿真训练；机械臂小车可加 VLN 雏形；桌面机器人可作为人形头部/交互模块复用。
4. 建议优先按 **路线 1** 把仿真、状态估计/LQR/MPC、PPO/sim2real、VLA/模仿学习、总线与力控写进现有课程说明；若目标明确要做通用人形，再按 **路线 2** 独立成课。

---

## 九、路线1落地状态（2026-12-20 已执行）

| 课程/实验 | 已写入的内容 |
|-----------|--------------|
| 运动控制原理（基础） | 状态空间/LQR、MPC、状态估计（EKF/UKF）与 WBC 并列 |
| 嵌入式系统（核心） | CAN/RS485/EtherCAT 总线、RTOS 实时性调优 |
| ROS2基础（核心） | Gazebo 仿真与 RViz 可视化 |
| 智能感知与导航控制（核心） | 多模态感知融合（视觉+触觉+本体感知）、视觉语言导航（VLN） |
| 机器人驱动与控制（核心） | 力控/阻抗控制、关节模组（减速器/编码器/背隙） |
| 计算机视觉（核心） | 多模态大模型（VLM）基础 |
| 强化学习（核心） | PPO/SAC、并行仿真训练、sim2real |
| 端侧AI部署与优化（核心） | 训练-量化-部署数据闭环、VLA/大模型端侧部署 |
| 平衡车（实践） | 进阶小实验（选做）：轮腿平衡/双足步态初探（EKF、LQR/MPC、Gazebo/MuJoCo 仿真、RL 步态训练） |
| 智能机械臂小车（实践） | 语言指令导航（VLN 雏形：自然语言指令→NLP/LLM 解析→Nav2 执行） |
| 人形陪伴机器人（实践） | VLA 与模仿学习模块（ACT/Diffusion Policy、VLM/VLA 策略、VLN、多模态感知融合） |

同步文件：`docs/core-courses.md`、`docs/robotics-fundamentals.md`、`docs/practical-labs.md`、`docs/practical-course-dependency.md`、`README.md`、`README.en.md`。

---

## English Summary

- Method: decompose the target humanoid (legged balancing base + arms + VLA/VLN + MPC/WBC) into capability modules, map each to existing courses, mark covered / partial / missing.
- Covered well: structure (Mechanical Design & CAD), drive (Motor Science + Motor Driving Control + Embedded Systems), manipulation (Robot Driving & Control), perception/navigation (CV + Intelligent Perception & Navigation + ROS2), AI basics (ML/DL, CV, RL, NLP, Edge AI).
- **Critical gaps**: (1) legged balance & whole-body control implementation — state estimation, LQR/MPC, WBC, RL locomotion; (2) robot simulation (Gazebo/MuJoCo/Isaac) and sim2real; (3) imitation learning & VLA/VLM/VLN; (4) multimodal perception fusion; (5) fieldbus (CAN/RS485/EtherCAT) and force/impedance control.
- Lab chain is sound in direction, but a leg/legged or wheel-legged balancing step and simulation/RL training are needed between the Balance Car and the Humanoid. The Desktop Robot can serve as the humanoid's head/interaction module.
- Two repair paths: minimal (inject topics into existing courses, no new courses) or add 3 core courses (Robot Simulation & sim2real; State Estimation & Whole-Body Control; Imitation Learning & VLA).
