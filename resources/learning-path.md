# 学习路径 / Learning Path

## 中文版本

### 通用学习路径（4阶段）

#### 阶段1：基础课程（3-6个月）
**目标**：掌握数学、电路、程序设计基础

**前置条件**：高中数学基础

**学习资源**：
- `docs/fundamentals.md` - 通用基础课程说明
- `docs/electronic-info-fundamentals.md` - 电子信息工程基础课程（5门必修）
- `docs/robotics-fundamentals.md` - 机器人工程基础课程（5门必修）
- `docs/ai-fundamentals.md` - 人工智能基础课程（5门必修）

**里程碑**：完成嵌入式基础实验（STM32/Arduino GPIO、I2C、SPI）

---

#### 阶段2：核心课程（6-12个月）
**目标**：掌握核心课程（路线B：软件先学）

**前置条件**：阶段1完成

**学习资源**：
- `docs/core-courses.md` - 核心课程说明（按专业方向分类，总计14门）
- 电子信息工程核心课程（5门）：C语言→嵌入式系统→传感器技术→电机驱动控制FOC→原理图与PCB设计
- 机器人工程核心课程（4门）：机器人学/运动学与动力学→ROS→SLAM与导航→机械臂控制相关
- 人工智能核心课程（5门）：数据分析→机器学习（含强化学习）→深度学习→计算机视觉→自然语言处理

**里程碑**：完成FOC电机实验、桌面机器人实验、智能机械臂小车实验、人形陪伴机器人实验

---

#### 阶段3：实践课程（6-12个月）
**目标**：掌握4个实践产品（路线B：软件先学）

**前置条件**：阶段2完成

**学习资源**：
- `docs/practical-labs.md` - 实践课程说明（4个实践产品）
- FOC电机（STM32）实践产品
- 桌面机器人（对话聊天机器人）实践产品
- 智能机械臂小车（下位机STM32 + 上位机RK3566/RK3576跑ROS2）实践产品
- 1米左右的人形陪伴机器人带灵巧手实践产品

**里程碑**：完成4个实践产品（FOC电机→桌面机器人→智能机械臂小车→人形陪伴机器人）

---

### 专业方向学习路径（路线B：软件先学）

#### 电子信息工程路径（路线B）
**阶段1**：C语言 → 嵌入式系统 → 传感器技术 → 电机驱动控制FOC → 原理图与PCB设计
**阶段2**：中断处理系统、RTOS（在嵌入式系统中讲）→ FOC算法实现
**阶段3**：FOC电机实验 → 桌面机器人实验 → 智能机械臂小车实验
**阶段4**：人形陪伴机器人实验

#### 机器人工程路径（路线B）
**阶段1**：机器人学/运动学与动力学 → ROS → SLAM与导航 → 机械臂控制相关
**阶段2**：ROS导航 → 路径规划 → 轨迹规划 → 抓取控制
**阶段3**：桌面机器人实验 → 智能机械臂小车实验
**阶段4**：人形陪伴机器人实验（具身智能最难最全的部分）

#### 人工智能路径（路线B）
**阶段1**：数据分析 → 机器学习（含强化学习）→ 深度学习 → 计算机视觉 → 自然语言处理
**阶段2**：Transformer讲解 → Q-learning、策略梯度 → 图像处理、物体识别
**阶段3**：桌面机器人实验 → 智能机械臂小车实验（视觉抓取）
**阶段4**：人形陪伴机器人实验（VLA算法、世界模型，在实践课程中讲）

---

## English Version

### General Learning Path (4 stages)

#### Stage 1: Fundamentals (3-6 months)
**Goal**: Master mathematics, circuits, programming basics

**Prerequisites**: High school math foundation

**Learning Resources**:
- `docs/fundamentals.md` - General fundamentals course description
- `docs/electronic-info-fundamentals.md` - Electronic information fundamentals (5 required courses)
- `docs/robotics-fundamentals.md` - Robotics fundamentals (5 required courses)
- `docs/ai-fundamentals.md` - AI fundamentals (5 required courses)

**Milestone**: Complete embedded basics lab (STM32/Arduino GPIO, I2C, SPI)

---

#### Stage 2: Core Courses (6-12 months)
**Goal**: Master core courses (Path B: Software First)

**Prerequisites**: Stage 1 completed

**Learning Resources**:
- `docs/core-courses.md` - Core courses description (organized by major direction, total 14 courses)
- Electronic Information core courses (5 courses): C Language → Embedded Systems → Sensor Technology → Motor Driving Control FOC → Schematic and PCB Design
- Robotics core courses (4 courses): Robot Kinematics/Dynamics → ROS → SLAM and Navigation → Robot Arm Control
- AI core courses (5 courses): Data Analysis → Machine Learning (including Reinforcement Learning) → Deep Learning → Computer Vision → Natural Language Processing

**Milestone**: Complete FOC motor lab, desktop robot lab, intelligent robot arm car lab, humanoid companion robot lab

---

#### Stage 3: Practical Labs (6-12 months)
**Goal**: Master 4 practical products (Path B: Software First)

**Prerequisites**: Stage 2 completed

**Learning Resources**:
- `docs/practical-labs.md` - Practical labs description (4 practical products)
- FOC Motor (STM32) practical product
- Desktop Robot (Dialogue Chatbot) practical product
- Intelligent Robot Arm Car (lower computer STM32 + upper computer RK3566/RK3576 running ROS2) practical product
- 1-Meter Humanoid Companion Robot with Dexterous Hand practical product

**Milestone**: Complete 4 practical products (FOC motor → desktop robot → intelligent robot arm car → humanoid companion robot)

---

### Major-Specific Learning Paths (Path B: Software First)

#### Electronic Information Path (Path B)
**Stage 1**: C Language → Embedded Systems → Sensor Technology → Motor Driving Control FOC → Schematic and PCB Design
**Stage 2**: Interrupt handling system, RTOS (taught in embedded systems) → FOC algorithm implementation
**Stage 3**: FOC motor lab → Desktop robot lab → Intelligent robot arm car lab
**Stage 4**: Humanoid companion robot lab

#### Robotics Path (Path B)
**Stage 1**: Robot Kinematics/Dynamics → ROS → SLAM and Navigation → Robot Arm Control
**Stage 2**: ROS navigation → Path planning → Trajectory planning → Grasping control
**Stage 3**: Desktop robot lab → Intelligent robot arm car lab
**Stage 4**: Humanoid companion robot lab (hardest and most comprehensive part of embodied AI)

#### AI Path (Path B)
**Stage 1**: Data Analysis → Machine Learning (including Reinforcement Learning) → Deep Learning → Computer Vision → Natural Language Processing
**Stage 2**: Transformer explanation → Q-learning, policy gradients → Image processing, object recognition
**Stage 3**: Desktop robot lab → Intelligent robot arm car lab (visual grasping)
**Stage 4**: Humanoid companion robot lab (VLA algorithms, world models, taught in practical courses)