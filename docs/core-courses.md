# 核心课程 / Core Courses

## 中文版本

### 课程顺序：路线B（软件先学）

---

### 电子信息工程核心课程（5门）

#### 1. C语言（第1位）
- **课程内容**：C语言基础、指针、内存管理
- **硬件**：STM32 + C语言开发环境
- **为什么是核心课程**：具身智能的"软件基础层"——先学C语言，才能上嵌入式系统

#### 2. 嵌入式系统（第2位）
- **课程内容**：STM32/Arduino开发、中断处理系统、RTOS（FreeRTOS）
- **硬件**：STM32（主硬件）+ FreeRTOS
- **为什么是核心课程**：具身智能的"硬件层"基础——在C语言基础上，学习嵌入式开发、中断处理、RTOS

#### 3. 传感器技术（第3位）
- **课程内容**：传感器驱动电路设计、数据标定校准、I2C/SPI传感器连接
- **硬件**：STM32 + 传感器（IMU、摄像头、激光雷达）
- **为什么是核心课程**：具身智能的"感知层"核心——在嵌入式系统基础上，学习传感器驱动电路设计

#### 4. 电机驱动控制（FOC）（第4位）
- **课程内容**：FOC算法实现、伺服电机控制、BLDC motor驱动
- **硬件**：STM32 + BLDC motor
- **为什么是核心课程**：具身智能的"执行层"核心——在传感器技术基础上，学习电机驱动控制算法

#### 5. 原理图与PCB设计（第5位）
- **课程内容**：原理图绘制、PCB布局、布线、电路仿真（KiCad、Altium Designer）
- **硬件**：PCB设计工具（KiCad、Altium Designer）
- **为什么是核心课程**：具身智能的"硬件设计层"核心——在电机驱动控制基础上，学习原理图绘制和PCB设计

---

### 机器人工程核心课程（4门）

#### 1. 机器人学/运动学与动力学（第1位）
- **课程内容**：机器人本体结构设计、关节模组设计、运动学与动力学分析
- **硬件**：机器人本体 + 关节模组
- **为什么是核心课程**：具身智能的"本体层"核心——先讲机器人学/运动学与动力学，才能上ROS

#### 2. ROS（机器人操作系统）（第2位）
- **课程内容**：ROS节点、消息、服务、导航框架
- **硬件**：上位机（RK3566/RK3576）跑ROS2
- **为什么是核心课程**：具身智能的"系统层"核心——在机器人学基础上，学习ROS框架

#### 3. SLAM与导航（第3位）
- **课程内容**：路径规划、SLAM算法、导航规划
- **硬件**：激光雷达 + 深度相机 + ROS2
- **为什么是核心课程**：具身智能的"导航层"核心——在ROS基础上，学习SLAM与导航

#### 4. 机械臂控制相关（第4位）
- **课程内容**：机械臂控制算法、轨迹规划、抓取控制
- **硬件**：6自由度机械臂 + 总线舵机
- **为什么是核心课程**：具身智能的"机械臂层"核心——在SLAM与导航基础上，学习机械臂控制

---

### 人工智能核心课程（5门）

#### 1. 数据分析（第1位）
- **课程内容**：数据分析基础、数据预处理、Python数据分析工具
- **硬件**：Python服务端 + 数据分析工具
- **为什么是核心课程**：具身智能的"数据处理层"基础——先讲数据分析，才能上机器学习

#### 2. 机器学习（包含强化学习）（第2位）
- **课程内容**：机器学习算法、神经网络基础、Q-learning、策略梯度
- **硬件**：Python服务端 + AI算法
- **为什么是核心课程**：具身智能的"决策层"基础——在数据分析基础上，学习机器学习算法（包含强化学习）

#### 3. 深度学习（第3位）
- **课程内容**：深度学习框架、Transformer讲解、神经网络架构
- **硬件**：Python服务端 + PyTorch/TensorFlow
- **为什么是核心课程**：具身智能的"深度决策层"核心——在机器学习基础上，学习深度学习框架和Transformer

#### 4. 计算机视觉（第4位）
- **课程内容**：图像处理、物体识别、3D视觉（点云处理）
- **硬件**：深度相机 + 计算机视觉算法
- **为什么是核心课程**：具身智能的"感知层"核心——在深度学习基础上，学习计算机视觉

#### 5. 自然语言处理（第5位）
- **课程内容**：NLP基础、文本处理、对话生成
- **硬件**：AI服务器 + NLP算法
- **为什么是核心课程**：具身智能的"交互层"核心——在计算机视觉基础上，学习自然语言处理

> **VLA算法和多模态感知融合放到后面实践课程时再讲。**

---

## English Version

### Course Order: Path B (Software First)

---

### Electronic Information Core Courses (5 courses)

#### 1. C Language (Position 1)
- **Course Content**: C language basics, pointers, memory management
- **Hardware**: STM32 + C language development environment
- **Why Core Course**: Foundation for embodied AI's "software base layer" — learn C language first, then embedded systems

#### 2. Embedded Systems (Position 2)
- **Course Content**: STM32/Arduino development, interrupt handling system, RTOS (FreeRTOS)
- **Hardware**: STM32 (main hardware) + FreeRTOS
- **Why Core Course**: Foundation for embodied AI's "hardware layer" — learn embedded development, interrupt handling, RTOS on C language foundation

#### 3. Sensor Technology (Position 3)
- **Course Content**: Sensor driving circuit design, data calibration, I2C/SPI sensor connection
- **Hardware**: STM32 + sensors (IMU, camera, LiDAR)
- **Why Core Course**: Core of embodied AI's "perception layer" — learn sensor driving circuit design on embedded systems foundation

#### 4. Motor Driving Control (FOC) (Position 4)
- **Course Content**: FOC algorithm implementation, servo motor control, BLDC motor driving
- **Hardware**: STM32 + BLDC motor
- **Why Core Course**: Core of embodied AI's "execution layer" — learn motor driving control algorithms on sensor technology foundation

#### 5. Schematic and PCB Design (Position 5)
- **Course Content**: Schematic drawing, PCB layout, routing, circuit simulation (KiCad, Altium Designer)
- **Hardware**: PCB design tools (KiCad, Altium Designer)
- **Why Core Course**: Core of embodied AI's "hardware design layer" — learn schematic drawing and PCB design on motor driving control foundation

---

### Robotics Core Courses (4 courses)

#### 1. Robot Kinematics/Dynamics (Position 1)
- **Course Content**: Robot body structure design, joint module design, kinematics and dynamics analysis
- **Hardware**: Robot body + joint modules
- **Why Core Course**: Core of embodied AI's "body layer" — learn robot kinematics/dynamics first, then ROS

#### 2. ROS (Robot Operating System) (Position 2)
- **Course Content**: ROS nodes, messages, services, navigation framework
- **Hardware**: Upper computer (RK3566/RK3576) running ROS2
- **Why Core Course**: Core of embodied AI's "system layer" — learn ROS framework on robot kinematics foundation

#### 3. SLAM and Navigation (Position 3)
- **Course Content**: Path planning, SLAM algorithms, navigation planning
- **Hardware**: LiDAR + depth camera + ROS2
- **Why Core Course**: Core of embodied AI's "navigation layer" — learn SLAM and navigation on ROS foundation

#### 4. Robot Arm Control (Position 4)
- **Course Content**: Robot arm control algorithms, trajectory planning, grasping control
- **Hardware**: 6-DOF robot arm + bus servos
- **Why Core Course**: Core of embodied AI's "robot arm layer" — learn robot arm control on SLAM and navigation foundation

---

### AI Core Courses (5 courses)

#### 1. Data Analysis (Position 1)
- **Course Content**: Data analysis basics, data preprocessing, Python data analysis tools
- **Hardware**: Python server + data analysis tools
- **Why Core Course**: Foundation for embodied AI's "data processing layer" — learn data analysis first, then machine learning

#### 2. Machine Learning (including Reinforcement Learning) (Position 2)
- **Course Content**: Machine learning algorithms, neural network basics, Q-learning, policy gradients
- **Hardware**: Python server + AI algorithms
- **Why Core Course**: Foundation for embodied AI's "decision layer" — learn machine learning algorithms (including reinforcement learning) on data analysis foundation

#### 3. Deep Learning (Position 3)
- **Course Content**: Deep learning frameworks, Transformer explanation, neural network architecture
- **Hardware**: Python server + PyTorch/TensorFlow
- **Why Core Course**: Core of embodied AI's "deep decision layer" — learn deep learning frameworks and Transformer on machine learning foundation

#### 4. Computer Vision (Position 4)
- **Course Content**: Image processing, object recognition, 3D vision (point cloud processing)
- **Hardware**: Depth camera + computer vision algorithms
- **Why Core Course**: Core of embodied AI's "perception layer" — learn computer vision on deep learning foundation

#### 5. Natural Language Processing (Position 5)
- **Course Content**: NLP basics, text processing, dialogue generation
- **Hardware**: AI server + NLP algorithms
- **Why Core Course**: Core of embodied AI's "interaction layer" — learn natural language processing on computer vision foundation

> **VLA algorithm and multimodal perception fusion will be taught in later practical courses.**