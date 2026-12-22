# 核心课程 / Core Courses

## 中文版本

### 课程顺序：路线B（软件先学）

### 核心课程依赖顺序总表（10门；卡片标注 电子类 / 运动控制类 / 算法类）

| 序 | 课程 | 类别 | 前置 | 支撑实践 |
|----|------|------|------|----------|
| 01 | 嵌入式系统（含传感器驱动与RTOS） | 电子类 | C语言基础、电子技术基础 | Lab1-5 |
| 02 | 电机驱动控制（含电机学与驱动板PCBA） | 电子类 | 嵌入式系统、电子技术基础 | Lab1/Lab2/Lab5 |
| 03 | 机器学习与深度学习 | 算法类 | 人工智能数学基础、Python编程基础 | Lab3/Lab4/Lab5 |
| 04 | 计算机视觉 | 算法类 | 机器学习与深度学习、Python编程基础 | Lab4/Lab5 |
| 05 | 强化学习 | 算法类 | 机器学习与深度学习、Python编程基础 | Lab5 |
| 06 | 自然语言处理 | 算法类 | 机器学习与深度学习、Python编程基础 | Lab3/Lab4/Lab5 |
| 07 | 端侧AI部署与优化 | 算法类 | ML/DL、CV 或 NLP、嵌入式系统 | Lab3/Lab4/Lab5 |
| 08 | ROS2基础 | 运动控制类 | C++/Python编程基础、机器人技术基础 | Lab4/Lab5 |
| 09 | 智能感知与导航控制 | 运动控制类 | ROS2基础、计算机视觉 | Lab4/Lab5 |
| 10 | 机器人驱动与控制 | 运动控制类 | 机器人技术基础、电机驱动控制、ROS2基础 | Lab4/Lab5 |

> 基础课程（6门，按依赖顺序）：★人工智能数学基础（算法类）→ C语言基础（电子类）→ Python编程基础（算法类）→ C++编程基础（运动控制类）→ ★电子技术基础（电子类）→ ★机器人技术基础（运动控制类）。

---

### 电子信息方向核心课程（2门）

#### 1. 嵌入式系统（含 C 语言基础）（第1位）
- **课程内容（5 个模块）**：
  - **模块1 C 语言基础**：基础语法、指针、内存管理
  - **模块2 嵌入式开发**：STM32/Arduino 开发、中断处理系统
  - **模块3 RTOS**：FreeRTOS（任务调度、同步互斥、实时性调优）
  - **模块4 总线通信**：CAN / RS485 / EtherCAT
  - **模块5 传感器驱动与上位机**：I2C/SPI 传感器连接、IMU/摄像头/激光雷达数据标定；嵌入式 Linux 与 RK3566/RK3576 上位机基础
- **硬件**：STM32 + 传感器（IMU、摄像头、激光雷达）+ FreeRTOS + RK3566/RK3576
- **为什么是核心课程**：具身智能的"软件基础层 + 硬件层"——先学C语言，再学习嵌入式开发、中断处理、RTOS、总线通信、传感器驱动与上位机

#### 2. 电机驱动控制（含电机学原理与驱动板设计）（第2位）
- **课程内容（3 个模块）**：
  - **模块1 电机学原理**：直流/交流/伺服电机、电机等效电路
  - **模块2 电机驱动控制**：伺服电机控制、BLDC motor 驱动、FOC 算法实现
  - **模块3 驱动板设计（PCBA）**：原理图绘制 → PCB 布局布线 → Gerber 输出、电路仿真（KiCad、Altium Designer，聚焦驱动板 PCBA）
- **硬件**：STM32 + BLDC motor + PCB设计工具
- **为什么是核心课程**：具身智能的"执行层"核心——从电机原理到 FOC 算法实现，再到驱动板原理图与 PCB 设计（PCBA 内容在本核心课讲授，实践课 Lab1/Lab2 做真实打样与调试）

---

### 机器人方向核心课程（3门）

#### 1. ROS2基础（第1位）
- **课程内容**：ROS2节点、消息、服务、导航框架、Gazebo仿真与RViz可视化
- **硬件**：上位机（RK3566/RK3576）跑ROS2
- **为什么是核心课程**：具身智能的"系统层"核心——先讲ROS2框架与仿真工具，才能上智能感知与导航（仿真支撑后续腿式/RL训练），并支撑人形/VLA 实验的仿真验证

#### 2. 智能感知与导航控制（第2位）
- **课程内容**：路径规划、SLAM算法、导航规划、智能感知、多模态感知融合（视觉+触觉+本体感知）、视觉语言导航（VLN）
- **硬件**：激光雷达 + 深度相机 + ROS2
- **为什么是核心课程**：具身智能的"导航层"核心——在ROS2基础上，学习智能感知、导航控制与视觉语言导航（VLN）

#### 3. 机器人驱动与控制（第3位）
- **课程内容**：6自由度机械臂关节动力学分析、机器人驱动控制算法、轨迹规划、抓取控制、力控/阻抗控制、关节模组（减速器/编码器/背隙）
- **硬件**：6自由度机械臂 + 总线舵机
- **为什么是核心课程**：具身智能的"驱动控制层"核心——在智能感知基础上，学习机器人驱动、力控与关节模组（机械臂专属动力学并入本门）

---

### 人工智能核心课程（5门）

#### 1. 机器学习与深度学习（第1位）
- **课程内容（4 个模块）**：
  - **模块1 机器学习**：监督/无监督学习、模型评估
  - **模块2 神经网络基础**：MLP、CNN、RNN/Transformer 基础
  - **模块3 深度学习框架**：PyTorch/TensorFlow、训练与调参
  - **模块4 模仿学习基础**：行为克隆（BC）、ACT / Diffusion Policy 概念（为 VLA 做前置）
- **硬件**：Python服务端 + PyTorch/TensorFlow
- **为什么是核心课程**：具身智能的"决策层"核心——在人工智能数学基础（含Python与数据分析）基础上，学习机器学习、深度学习框架与模仿学习基础

#### 2. 计算机视觉（第2位）
- **课程内容**：图像处理、物体识别、3D视觉（点云处理）、多模态大模型（VLM）基础
- **硬件**：深度相机 + 计算机视觉算法
- **为什么是核心课程**：具身智能的"感知层"核心——在深度学习基础上，学习计算机视觉与多模态大模型基础

#### 3. 强化学习（第3位）
- **课程内容**：Q-learning、策略梯度、PPO/SAC、并行仿真训练（Isaac Gym/MuJoCo）、sim2real
- **硬件**：Python服务端 + AI算法 + GPU仿真
- **为什么是核心课程**：具身智能的"控制决策核心"——在计算机视觉基础上，学习强化学习算法（含PPO/SAC与并行仿真训练，用于机器人运控/人形步态）

#### 4. 自然语言处理（第4位）
- **课程内容**：NLP基础、文本处理、对话生成、Transformer 讲解、大语言模型（LLM）基础
- **硬件**：AI服务器 + NLP算法 + Transformer/LLM 模型
- **为什么是核心课程**：具身智能的"交互层"核心——在强化学习基础上，学习自然语言处理（含Transformer与LLM基础）

#### 5. 端侧AI部署与优化（第5位）
- **课程内容**：模型量化、推理加速、嵌入式部署（TensorRT、ONNX Runtime）、训练-量化-部署数据闭环、VLA/大模型端侧部署（多模态推理）
- **硬件**：嵌入式开发板（STM32/RK3566/RK3576）+ AI推理框架
- **为什么是核心课程**：具身智能的"落地部署层"核心——在深度学习基础上，学习模型量化、端侧推理加速与训练-部署闭环（覆盖视觉模型+对话模型+LLM/VLA模型部署）

---

## English Version

### Course Order: Path B (Software First)

### Core Course Dependency Order (10 courses; tagged Electronics / Motion Control / Algorithm)

| # | Course | Category | Prerequisite | Supports Labs |
|---|--------|----------|--------------|---------------|
| 01 | Embedded Systems (incl. Sensor Driving & RTOS) | Electronics | C Language Basics, Electronic Technology Basics | Lab1-5 |
| 02 | Motor Driving Control (incl. Motor Science & Driver Board PCBA) | Electronics | Embedded Systems, Electronic Technology Basics | Lab1/Lab2/Lab5 |
| 03 | Machine Learning & Deep Learning | Algorithm | AI Mathematics Foundation, Python Basics | Lab3/Lab4/Lab5 |
| 04 | Computer Vision | Algorithm | Machine Learning & Deep Learning, Python Basics | Lab4/Lab5 |
| 05 | Reinforcement Learning | Algorithm | Machine Learning & Deep Learning, Python Basics | Lab5 |
| 06 | Natural Language Processing | Algorithm | Machine Learning & Deep Learning, Python Basics | Lab3/Lab4/Lab5 |
| 07 | Edge AI Deployment & Optimization | Algorithm | ML/DL, CV or NLP, Embedded Systems | Lab3/Lab4/Lab5 |
| 08 | ROS2 Basics | Motion Control | C++/Python Basics, Fundamentals of Robotics | Lab4/Lab5 |
| 09 | Intelligent Perception & Navigation Control | Motion Control | ROS2 Basics, Computer Vision | Lab4/Lab5 |
| 10 | Robot Driving & Control | Motion Control | Fundamentals of Robotics, Motor Driving Control, ROS2 Basics | Lab4/Lab5 |

> Foundations (6 courses, dependency order): ★ AI Mathematics Foundation (Algorithm) → C Language Basics (Electronics) → Python Programming Basics (Algorithm) → C++ Programming Basics (Motion Control) → ★ Electronic Technology Basics (Electronics) → ★ Fundamentals of Robotics (Motion Control).

---

### Electronic Information Direction Core Courses (2 courses)

#### 1. Embedded Systems (incl. C Language Basics) (Position 1)
- **Course Content (5 modules)**:
  - **Module 1 C Language Basics**: basic syntax, pointers, memory management
  - **Module 2 Embedded Development**: STM32/Arduino development, interrupt handling system
  - **Module 3 RTOS**: FreeRTOS (task scheduling, synchronization/mutex, real-time tuning)
  - **Module 4 Bus Communication**: CAN / RS485 / EtherCAT
  - **Module 5 Sensor Driving & Upper Computer**: I2C/SPI sensor connection, IMU/camera/LiDAR data calibration; embedded Linux and RK3566/RK3576 upper-computer basics
- **Hardware**: STM32 + sensors (IMU, camera, LiDAR) + FreeRTOS + RK3566/RK3576
- **Why Core Course**: Foundation for embodied AI's "software base layer + hardware layer" — learn C language first, then embedded development, interrupt handling, RTOS, bus communication, sensor driving and upper computer

#### 2. Motor Driving Control (incl. Motor Science & Driver Board Design) (Position 2)
- **Course Content (3 modules)**:
  - **Module 1 Motor Science**: DC/AC/servo motors, motor equivalent circuits
  - **Module 2 Motor Driving Control**: servo motor control, BLDC motor driving, FOC algorithm implementation
  - **Module 3 Driver Board Design (PCBA)**: schematic drawing → PCB layout/routing → Gerber output, circuit simulation (KiCad, Altium Designer, focused on driver board PCBA)
- **Hardware**: STM32 + BLDC motor + PCB design tools
- **Why Core Course**: Core of embodied AI's "execution layer" — from motor principles to FOC algorithm implementation and driver board schematic/PCB design (PCBA content is taught in this core course; labs 1/2 do real prototyping and debugging)

---

### Robotics Direction Core Courses (3 courses)

#### 1. ROS2 Basics (Position 1)
- **Course Content**: ROS2 nodes, messages, services, navigation framework, Gazebo simulation and RViz visualization
- **Hardware**: Upper computer (RK3566/RK3576) running ROS2
- **Why Core Course**: Core of embodied AI's "system layer" — learn ROS2 framework and simulation tools first, then intelligent perception & navigation (simulation supports later legged/RL training and humanoid/VLA lab validation)

#### 2. Intelligent Perception and Navigation Control (Position 2)
- **Course Content**: Path planning, SLAM algorithms, navigation planning, intelligent perception, multimodal perception fusion (vision + tactile + proprioception), Vision-Language Navigation (VLN)
- **Hardware**: LiDAR + depth camera + ROS2
- **Why Core Course**: Core of embodied AI's "navigation layer" — learn intelligent perception, navigation control and VLN on ROS2 foundation

#### 3. Robot Driving and Control (Position 3)
- **Course Content**: 6-DOF robot arm joint dynamics analysis, robot driving control algorithms, trajectory planning, grasping control, force/impedance control, joint modules (reducers/encoders/backlash)
- **Hardware**: 6-DOF robot arm + bus servos
- **Why Core Course**: Core of embodied AI's "driving control layer" — learn robot driving, force control and joint modules on intelligent perception foundation (arm-specific dynamics merged into this course)

---

### AI Core Courses (5 courses)

#### 1. Machine Learning & Deep Learning (Position 1)
- **Course Content (4 modules)**:
  - **Module 1 Machine Learning**: supervised/unsupervised learning, model evaluation
  - **Module 2 Neural Network Basics**: MLP, CNN, RNN/Transformer basics
  - **Module 3 Deep Learning Frameworks**: PyTorch/TensorFlow, training and tuning
  - **Module 4 Imitation Learning Basics**: behavior cloning (BC), ACT / Diffusion Policy concepts (prerequisite for VLA)
- **Hardware**: Python server + PyTorch/TensorFlow
- **Why Core Course**: Core of embodied AI's "decision layer" — learn machine learning, deep learning frameworks and imitation learning basics on AI mathematics foundation (incl. Python & data analysis)

#### 2. Computer Vision (Position 2)
- **Course Content**: Image processing, object recognition, 3D vision (point cloud processing), multimodal large models (VLM) basics
- **Hardware**: Depth camera + computer vision algorithms
- **Why Core Course**: Core of embodied AI's "perception layer" — learn computer vision and multimodal large model basics on deep learning foundation

#### 3. Reinforcement Learning (Position 3)
- **Course Content**: Q-learning, policy gradients, PPO/SAC, parallel simulation training (Isaac Gym/MuJoCo), sim2real
- **Hardware**: Python server + AI algorithms + GPU simulation
- **Why Core Course**: Core of embodied AI's "control decision layer" — learn reinforcement learning algorithms (incl. PPO/SAC and parallel simulation training, used for robot locomotion/humanoid gaits) on computer vision foundation

#### 4. Natural Language Processing (Position 4)
- **Course Content**: NLP basics, text processing, dialogue generation, Transformer explanation, large language model (LLM) basics
- **Hardware**: AI server + NLP algorithms + Transformer/LLM models
- **Why Core Course**: Core of embodied AI's "interaction layer" — learn natural language processing (incl. Transformer and LLM basics) on reinforcement learning foundation

#### 5. Edge AI Deployment & Optimization (Position 5)
- **Course Content**: Model quantization, inference acceleration, embedded deployment (TensorRT, ONNX Runtime), training-quantization-deployment data loop, VLA/large model edge deployment (multimodal inference)
- **Hardware**: Embedded dev board (STM32/RK3566/RK3576) + AI inference framework
- **Why Core Course**: Core of embodied AI's "deployment layer" — learn model quantization, edge inference acceleration and training-deployment loop on deep learning foundation (covering vision + dialogue + LLM/VLA model deployment)

> **VLA algorithm and multimodal perception fusion**: foundations are taught in ML/DL (imitation learning), CV (VLM), NLP (Transformer/LLM) and Edge AI Deployment (VLA edge deployment); end-to-end integration is done in the Humanoid lab.