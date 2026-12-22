# 学习路径 / Learning Path

## 中文版本

### 通用学习路径（4阶段）

#### 阶段1：基础课程（3-6个月）
**目标**：掌握数学、电路、程序设计基础

**前置条件**：高中数学基础

**学习资源**：
- `docs/fundamentals.md` - 通用基础课程说明（6门，按依赖顺序）
- `docs/programming-fundamentals.md` - 编程语言基础（3门：C语言基础 / C++编程基础 / Python编程基础）
- `docs/electronic-info-fundamentals.md` - 电子技术基础（电子类，1门）
- `docs/robotics-fundamentals.md` - 机器人技术基础（运动控制类，1门）
- `docs/ai-fundamentals.md` - 人工智能数学基础（算法类，1门）

**基础课程依赖顺序（卡片标注类别：电子类 / 运动控制类 / 算法类）**：
1. ★ 人工智能数学基础（算法类）→ 2. Python编程基础（含数据分析）（算法类，前置：数学）→ 3. ★ 机器人技术基础（运动控制类，前置：线代；建议同步修电子技术基础）→ 4. ★ 电子技术基础（电子类）→ 5. C语言基础（电子类，含栈/队列/链表等数据结构）→ 6. C++编程基础（运动控制类，前置：C 语言）

**里程碑**：完成嵌入式基础实验（STM32/Arduino GPIO、I2C、SPI）

---

#### 阶段2：核心课程（6-12个月）
**目标**：掌握核心课程（路线B：软件先学）

**前置条件**：阶段1完成

**学习资源**：
- `docs/core-courses.md` - 核心课程说明（按专业方向分类，总计10门）
- 电子信息方向核心课程（2门）：嵌入式系统（含C语言基础与传感器驱动）→电机驱动控制（含电机学原理与驱动板PCBA设计）
- 机器人方向核心课程（3门）：ROS2基础→智能感知与导航控制→机器人驱动与控制
- 人工智能核心课程（5门）：机器学习与深度学习→计算机视觉→强化学习→自然语言处理（含Transformer/LLM）→端侧AI部署与优化

**推荐修读顺序**：基础 6 门（数学 → Python → 机器人技术基础 → 电子技术基础 → C → C++）→ 核心 10 门按依赖顺序（嵌入式系统〔电子类〕→ 电机驱动控制〔电子类〕→ 机器学习与深度学习〔算法类〕→ 计算机视觉〔算法类〕→ 强化学习〔算法类〕→ 自然语言处理〔算法类〕→ 端侧AI部署与优化〔算法类〕→ ROS2基础〔运动控制类〕→ 智能感知与导航控制〔运动控制类〕→ 机器人驱动与控制〔运动控制类〕）；实践穿插：电机驱动开发板（嵌入式+电机驱动控制后）→ 平衡车（机器人技术基础+电机驱动控制后）→ 桌面机器人（嵌入式+ML/DL+NLP+端侧后）→ 机械臂小车（ROS2+感知+CV+机器人驱动与控制后）→ 人形（全部，尤其RL+VLA）

**里程碑**：完成FOC电机实验、桌面机器人实验、智能机械臂小车实验、人形陪伴机器人实验

---

#### 阶段3：实践课程（6-12个月）
**目标**：掌握5个实践产品（路线B：软件先学）

**前置条件**：阶段2完成

**学习资源**：
- `docs/practical-labs.md` - 实践课程说明（5个实践产品）
- 电机驱动开发板（STM32G）实践产品
- 平衡车（电机驱动控制实验）实践产品
- 桌面机器人（对话聊天机器人）实践产品
- 智能机械臂小车（下位机STM32 + 上位机RK3566/RK3576跑ROS2）实践产品
- 1米左右的人形陪伴机器人带灵巧手实践产品

**里程碑**：完成5个实践产品（电机驱动开发板→平衡车→桌面机器人→智能机械臂小车→人形陪伴机器人）

---

### 专业方向学习路径（路线B：软件先学）

#### 电子信息方向路径（路线B）
**阶段1**：嵌入式系统（含C语言基础、传感器驱动电路设计与RTOS）→ 电机驱动控制（含电机学原理与驱动板设计）
**阶段3**：电机驱动开发板实验 → 平衡车实验 → 桌面机器人实验 → 智能机械臂小车实验
**阶段4**：人形陪伴机器人实验

#### 机器人方向路径（路线B）
**阶段1**：ROS2基础 → 智能感知与导航控制 → 机器人驱动与控制（含6自由度机械臂关节动力学）
**阶段2**：ROS2导航 → 路径规划 → 轨迹规划 → 抓取控制
**阶段3**：电机驱动开发板实验 → 平衡车实验 → 桌面机器人实验 → 智能机械臂小车实验
**阶段4**：人形陪伴机器人实验（具身智能最难最全的部分）

#### 人工智能路径（路线B）
**阶段1**：机器学习与深度学习 → 计算机视觉 → 强化学习 → 自然语言处理（含Transformer）→ 端侧AI部署与优化
**阶段2**：图像处理、物体识别 → Q-learning、策略梯度 → Transformer讲解
**阶段3**：桌面机器人实验 → 智能机械臂小车实验（视觉抓取）
**阶段4**：人形陪伴机器人实验（VLA算法、世界模型，在实践课程中讲）

---

## English Version

### General Learning Path (4 stages)

#### Stage 1: Fundamentals (3-6 months)
**Goal**: Master mathematics, circuits, programming basics

**Prerequisites**: High school math foundation

**Learning Resources**:
- `docs/fundamentals.md` - General fundamentals description (6 courses in dependency order)
- `docs/programming-fundamentals.md` - Programming language basics (3 courses: C / C++ / Python)
- `docs/electronic-info-fundamentals.md` - Electronic Technology Basics (Electronics, 1 course)
- `docs/robotics-fundamentals.md` - Fundamentals of Robotics (Motion Control, 1 course)
- `docs/ai-fundamentals.md` - AI Mathematics Foundation (Algorithm, 1 course)

**Foundation dependency order (cards tagged Electronics / Motion Control / Algorithm)**:
1. ★ AI Mathematics Foundation (Algorithm) → 2. C Language Basics (Electronics) → 3. Python Programming Basics (Algorithm) → 4. C++ Programming Basics (Motion Control, C recommended) → 5. ★ Electronic Technology Basics (Electronics) → 6. ★ Fundamentals of Robotics (Motion Control; prereq: linear algebra + Electronic Technology Basics)

**Milestone**: Complete embedded basics lab (STM32/Arduino GPIO, I2C, SPI)

---

#### Stage 2: Core Courses (6-12 months)
**Goal**: Master core courses (Path B: Software First)

**Prerequisites**: Stage 1 completed

**Learning Resources**:
- `docs/core-courses.md` - Core courses description (organized by major direction, total 10 courses)
- Electronic Information core courses (2 courses): Embedded Systems (incl. C Language Basics and sensor driving) → Motor Driving Control (incl. Motor Science and driver-board PCBA design)
- Robotics core courses (3 courses): ROS2 Basics → Intelligent Perception and Navigation Control → Robot Driving and Control (incl. 6-DOF arm joint dynamics)
- AI core courses (5 courses): Machine Learning & Deep Learning → Computer Vision → Reinforcement Learning → Natural Language Processing (incl. Transformer/LLM) → Edge AI Deployment & Optimization

**Recommended order**: 6 foundations (Math → C → Python → C++ → Electronic Technology Basics → Fundamentals of Robotics) → 10 core courses in dependency order (Embedded Systems [Electronics] → Motor Driving Control [Electronics] → ML & Deep Learning [Algorithm] → Computer Vision [Algorithm] → Reinforcement Learning [Algorithm] → NLP [Algorithm] → Edge AI Deployment [Algorithm] → ROS2 Basics [Motion Control] → Intelligent Perception & Navigation [Motion Control] → Robot Driving & Control [Motion Control]); labs interleaved: Motor Driver Dev Board (after Embedded + Motor Driving Control) → Balance Car (after Fundamentals of Robotics + Motor Driving Control) → Desktop Robot (after Embedded + ML/DL + NLP + Edge AI) → Robot Arm Car (after ROS2 + Perception + CV + Robot Driving & Control) → Humanoid (all, esp. RL + VLA)

**Milestone**: Complete FOC motor lab, desktop robot lab, intelligent robot arm car lab, humanoid companion robot lab

---

#### Stage 3: Practical Labs (6-12 months)
**Goal**: Master 5 practical products (Path B: Software First)

**Prerequisites**: Stage 2 completed

**Learning Resources**:
- `docs/practical-labs.md` - Practical labs description (5 practical products)
- Motor Driver Development Board (STM32G) practical product
- Balance Car (Motor Driver Control Experiment) practical product
- Desktop Robot (Dialogue Chatbot) practical product
- Intelligent Robot Arm Car (lower computer STM32 + upper computer RK3566/RK3576 running ROS2) practical product
- 1-Meter Humanoid Companion Robot with Dexterous Hand practical product

**Milestone**: Complete 5 practical products (Motor driver development board → Balance car → Desktop robot → Intelligent robot arm car → Humanoid companion robot)

---

### Major-Specific Learning Paths (Path B: Software First)

#### Electronic Information Direction Path (Path B)
**Stage 1**: Embedded Systems (incl. C Language Basics, sensor driving circuit design and RTOS) → Motor Driving Control (incl. Motor Science and driver board design)
**Stage 3**: Motor driver development board lab → Balance car lab → Desktop robot lab → Intelligent robot arm car lab
**Stage 4**: Humanoid companion robot lab

#### Robotics Direction Path (Path B)
**Stage 1**: ROS2 Basics → Intelligent Perception and Navigation Control → Robot Driving and Control (incl. 6-DOF arm joint dynamics)
**Stage 2**: ROS2 navigation → Path planning → Trajectory planning → Grasping control
**Stage 3**: Motor driver development board lab → Balance car lab → Desktop robot lab → Intelligent robot arm car lab
**Stage 4**: Humanoid companion robot lab (hardest and most comprehensive part of embodied AI)

#### AI Path (Path B)
**Stage 1**: Machine Learning & Deep Learning → Computer Vision → Reinforcement Learning → Natural Language Processing (incl. Transformer) → Edge AI Deployment & Optimization
**Stage 2**: Image processing, object recognition → Q-learning, policy gradients → Transformer explanation
**Stage 3**: Desktop robot lab → Intelligent robot arm car lab (visual grasping)
**Stage 4**: Humanoid companion robot lab (VLA algorithms, world models, taught in practical courses)