# 实践课程依赖关系图 / Practical Course Dependency Graph

## 中文版本

### 图类型
- 架构图（课程→产品依赖关系） · 受众：学习者 · 粒度：课程级

### 图代码

```mermaid
flowchart TD
    subgraph Fund["基础课程"]
        B4["电子技术基础（电路+数模电+信号与滤波）"]
        B2["机器人技术基础（机器人导论+机械结构+运动控制原理）"]
        B5["人工智能数学基础（高数/线代/概率统计+Python与数据分析）"]
    end
    subgraph Core["核心课程"]
        C2["嵌入式系统（含C语言基础、传感器驱动与RTOS）"]
        C3["电机驱动控制（含电机学原理与驱动板设计）"]
        C5["ROS2 基础"]
        C6["智能感知与导航控制"]
        C7["计算机视觉"]
        C8["自然语言处理"]
        C9["端侧 AI 部署"]
        C10["机器人驱动与控制（含6自由度机械臂关节动力学）"]
        C11["机器学习与深度学习"]
        C12["强化学习（PPO/SAC/sim2real）"]
    end
    subgraph Labs["实践产品（路线 B 渐进顺序）"]
        P1["1. 电机驱动开发板"] -->|进阶| P2["2. 平衡车"]
        P2 -->|进阶| P3["3. 桌面机器人"]
        P3 -->|进阶| P4["4. 智能机械臂小车"]
        P4 -->|进阶| P5["5. 人形陪伴机器人"]
    end

    B4 -->|电路/驱动板基础| P1
    B5 -->|数学/数据基础| P3
    B5 -->|数学/数据基础| P5
    C2 -->|开发平台| P1
    C2 -->|开发平台| P2
    C2 -->|开发平台| P3
    C2 -->|传感器驱动/编码器标定| P1
    C3 -->|电机原理/算法/驱动板| P1
    C3 -->|电机驱动算法| P2
    C3 -->|驱动板设计| P2
    B2 -->|串级 PID| P2
    B2 -->|WBC/MPC 理论| P5
    C8 -->|语音对话生成| P3
    C9 -->|端侧语音推理| P3
    C11 -->|深度学习模型| P3
    C5 -->|ROS2 节点/消息| P4
    C6 -->|SLAM/路径规划| P4
    C7 -->|视觉抓取/点云| P4
    C7 -->|多模态感知| P5
    C11 -->|VLA基础模型| P5
    C12 -->|步态/决策训练| P5
    B2 -->|本体结构设计| P5
    C10 -->|机械臂关节动力学/驱动控制| P5
```

### 关键设计点
- **电机驱动控制（含电机学原理与驱动板设计）+ 嵌入式系统（含C语言基础、传感器驱动与RTOS）**：支撑第一个实践产品「电机驱动开发板」——电机原理是 FOC 算法的理论前提，电机驱动控制包含算法实现与驱动板设计，嵌入式系统是开发平台。电机驱动控制算法直接衔接平衡车的电机驱动控制。
- **运动控制原理 + 电机驱动控制**：支撑「平衡车」的串级 PID（位置环/速度环）和电机驱动控制，并支撑「人形陪伴机器人」的 WBC/MPC 全身控制理论。
- **嵌入式系统（含传感器驱动） + 电机驱动控制（含驱动板设计）**：支撑「平衡车」的驱动板设计与编码器标定。
- **嵌入式系统 + 机器学习与深度学习 + NLP + 端侧 AI 部署**：支撑「桌面机器人」的语音交互架构（端侧唤醒/ASR/LLM/TTS）。桌面机器人建立在平衡车的上位机WiFi/ESP32能力基础上。
- **ROS2 基础 + 智能感知与导航 + 计算机视觉**：支撑「智能机械臂小车」的 SLAM 导航与视觉抓取。
- **机械设计与 CAD + 机器人驱动与控制（含机械臂关节动力学） + 计算机视觉 + 机器学习与深度学习 + 强化学习**：支撑「人形陪伴机器人」的本体结构、关节模组、多模态感知融合与 VLA/步态训练。
- **电子技术基础 + 机器人技术基础 + 人工智能数学基础（含Python与数据分析）**：基础层支撑全部 5 个实践产品；PCBA（原理图+PCB）在「电机驱动控制」模块3讲授，Lab1/Lab2 做打样调试。
- **产品链箭头**：标注「进阶」——电机驱动开发板积累的电机驱动控制基础直接衔接平衡车，平衡车的PID/电机控制/上位机WiFi能力衔接桌面机器人，桌面机器人的语音交互能力衔接机械臂小车，机械臂小车的ROS2/视觉/导航能力是人形机器人的前置。
- **路线1补充**：平衡车后设「轮腿平衡/双足步态」进阶小实验（EKF 状态估计、LQR/MPC、Gazebo/MuJoCo 仿真与 RL 步态训练），补齐平衡车到人形的腿部平衡台阶；机械臂小车加语言指令导航（VLN 雏形）；人形实验内设 VLA 与模仿学习模块（ACT/Diffusion Policy、VLM/VLA、VLN、多模态感知融合）。

---

## English Version

### Diagram Type
- Architecture diagram (course-to-product dependencies) · Audience: learners · Granularity: course level

```mermaid
flowchart TD
    subgraph Fund["Fundamentals"]
        B4["Electronic Technology Basics (circuits + analog/digital + signal & filtering)"]
        B2["Fundamentals of Robotics (Robot Introduction + mechanical structure + motion control principles)"]
        B5["AI Mathematics Foundation (math/probability + Python & data analysis)"]
    end
    subgraph Core["Core Courses"]
        C2["Embedded Systems (incl. C Language Basics, sensor driving & RTOS)"]
        C3["Motor Driving Control (incl. Motor Science & driver board design)"]
        C5["ROS2 Basics"]
        C6["Intelligent Perception & Navigation"]
        C7["Computer Vision"]
        C8["Natural Language Processing"]
        C9["Edge AI Deployment"]
        C10["Robot Driving & Control (incl. 6-DOF arm joint dynamics)"]
        C11["Machine Learning & Deep Learning"]
        C12["Reinforcement Learning (PPO/SAC/sim2real)"]
    end
    subgraph Labs["Practical Products (Path B Progressive Order)"]
        P1["1. Motor Driver Dev Board"] -->|advance to| P2["2. Balance Car"]
        P2 -->|advance to| P3["3. Desktop Robot"]
        P3 -->|advance to| P4["4. Intelligent Robot Arm Car"]
        P4 -->|advance to| P5["5. Humanoid Companion Robot"]
    end

    B4 -->|circuits/driver board basics| P1
    B5 -->|math/data basics| P3
    B5 -->|math/data basics| P5
    C2 -->|dev platform| P1
    C2 -->|dev platform| P2
    C2 -->|dev platform| P3
    C2 -->|sensor driving/encoder calibration| P1
    C3 -->|motor principles/algorithms/driver board| P1
    C3 -->|motor driving algorithm| P2
    C3 -->|driver board design| P2
    B2 -->|cascade PID| P2
    B2 -->|WBC/MPC theory| P5
    C8 -->|voice dialogue generation| P3
    C9 -->|edge-side voice inference| P3
    C11 -->|deep learning models| P3
    C5 -->|ROS2 nodes/messages| P4
    C6 -->|SLAM/path planning| P4
    C7 -->|visual grasping/point cloud| P4
    C7 -->|multimodal perception| P5
    C11 -->|VLA foundation models| P5
    C12 -->|gait/decision training| P5
    B2 -->|body structure design| P5
    C10 -->|arm joint dynamics/driving control| P5
```

### Key Design Points
- **Motor Driving Control (incl. Motor Science & driver board design) + Embedded Systems (incl. C Language Basics, sensor driving & RTOS)** support the first lab "Motor Driver Dev Board" — motor principles are the theoretical prerequisite for FOC algorithms, motor driving control includes algorithm implementation and driver board design, embedded systems is the dev platform. Motor driving control algorithms directly connect to the Balance Car's motor driving control.
- **Motion Control Principles + Motor Driving Control** support the Balance Car's cascade PID (position/speed loops) and motor driving control, and support the Humanoid's WBC/MPC whole-body control theory.
- **Embedded Systems (with sensor driving) + Motor Driving Control (with driver board design)** support the Balance Car's driver board design and encoder calibration.
- **Embedded Systems + Machine Learning & Deep Learning + NLP + Edge AI Deployment** support the Desktop Robot's voice interaction architecture. The Desktop Robot builds on the Balance Car's upper-computer WiFi/ESP32 capability.
- **ROS2 Basics + Intelligent Perception & Navigation + Computer Vision** support the Robot Arm Car's SLAM navigation and visual grasping.
- **Mechanical Design & CAD + Robot Driving & Control (incl. arm joint dynamics) + Computer Vision + Machine Learning & Deep Learning + Reinforcement Learning** support the Humanoid's body structure, joint modules, multimodal perception fusion, and VLA/gait training.
- **Electronic Technology Basics + Fundamentals of Robotics + AI Mathematics Foundation (incl. Python & Data Analysis)** are the foundation layer supporting all 5 labs; PCBA (schematic + PCB) is taught in Module 3 of "Motor Driving Control", prototyped/debugged in Labs 1/2.
- **Product chain arrows** marked "advance" — Motor Driver Dev Board's motor driving control foundation directly connects to Balance Car, Balance Car's PID/motor control/upper-computer WiFi capability connects to Desktop Robot, Desktop Robot's voice interaction capability connects to Robot Arm Car, Robot Arm Car's ROS2/vision/navigation capability is prerequisite for the Humanoid.
- **Path 1 additions**: after Balance Car, an optional "wheel-legged balance / biped gait" mini-lab (EKF state estimation, LQR/MPC, Gazebo/MuJoCo simulation and RL gait training) bridges the gap to legged balance; Robot Arm Car adds language-command navigation (VLN prototype); Humanoid lab includes a VLA & imitation learning module (ACT/Diffusion Policy, VLM/VLA, VLN, multimodal perception fusion).