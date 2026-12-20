# 实践课程 / Practical Labs

## 中文版本

### 5个实践产品（路线B：软件先学）

---

### 1. 电机驱动开发板（STM32G）

#### 技术栈
- **硬件**：STM32 + BLDC motor
- **软件**：FOC算法实现、PWM控制
- **算法层**：电机驱动控制算法

#### 实践内容
- **电机驱动开发实验**：G431板的专用电机定时器、HRTIM 184ps、CORDIC/FMAC加速适合电机驱动开发
- **BLDC motor三相控制**：G431板的三相半桥栅驱+MOS适合BLDC motor的三相控制
- **无感FOC算法学习**：龙伯格观测器、滑模观测器、扩展卡尔曼滤波、高频注入算法
- **PCBA 驱动板设计流程**：原理图设计 → PCB 布局布线 → Gerber/打样 → 焊接与调试（对应核心课「电机驱动控制」模块3；先基于 G431 参考板验证，再自行改版打样）

#### 硬件清单（确定方案：火柴FOC G431板）
- 主控：火柴FOC G431板（STM32G431CBT6/CBU6，内置运放，三/单电阻采样可切换）
- 电机：BLDC motor（无刷电机，带霍尔传感器）
- 驱动：G431板自带三相半桥栅驱+MOS（EG2133，12-24V，最大采样10A）
- 编码器：AS5600/AS5047P磁编码器（IIC/ABI/SPI制式）
- 开发环境：STM32CubeMX + FreeRTOS

---

### 2. 平衡车（电机驱动控制实验）

#### 技术栈
- **硬件**：下位机STM32 + 上位机ESP32-S3/RK3566/RK3576
- **软件**：电机驱动控制算法、PID控制算法、上位机控制（WiFi远程操控）
- **算法层**：电机驱动控制算法、PID控制算法、上位机控制算法

#### 实践内容
- **平衡车实验**：2个无刷电机/直流电机驱动控制（STM32的PWM输出适合电机驱动控制）、电机驱动板设计（PCB设计/原理图绘制）、PID控制算法（位置环/速度环串级PID）
- **上位机控制**：ESP32-S3/RK3566/RK3576的WiFi能力适合远程操控、小程序交互、状态显示
- **电机驱动控制衔接**：第一个实验的电机驱动控制算法基础直接衔接平衡车的电机驱动控制
- **进阶小实验（选做）**：轮腿平衡/双足步态初探——增加腿部关节（轮腿式底盘）或双足平衡小平台，引入 IMU+编码器状态估计（EKF）、LQR/MPC 平衡控制，并在 Gazebo/MuJoCo 中做仿真与 RL 步态训练（衔接人形腿部平衡）

#### 硬件清单（确定方案：参考平衡车开源方案）
- 下位机：STM32开发板（STM32F407或火柴FOC G431板，电机驱动控制专用）
- 电机：2个无刷电机/直流电机（BLDC motor，带霍尔传感器）
- 驱动板：电机驱动板（L298N/DRV8825/TB6612FNG/DRV8833，根据功率选型）
- 轮子：2个轮子（平衡车轮子，或麦克纳姆轮用于差速控制）
- 上位机：ESP32-S3开发板（WiFi远程操控）或RK3566/RK3576开发板（跑ROS2/上位机控制）
- 开发环境：STM32CubeMX + FreeRTOS（下位机）+ ESP-IDF（上位机）

---

### 3. 桌面机器人（对话聊天机器人）

#### 技术栈
- **硬件**：ESP32 + Python服务端 + 小程序界面端
- **软件**：WiFi连接、语音交互
- **算法层**：AI算法（语音识别、对话生成）

#### 实践内容
- **桌面机器人实验**：参考小智AI开源方案（xiaozhi-esp32），ESP32-S3的WiFi/BLE能力适合连接AI服务器
- **语音交互架构**：端侧做唤醒词检测（ESP-SR）、麦克风采集、Opus编码、播放、屏幕显示；服务端做ASR、LLM、TTS
- **MCP协议控制**：设备端MCP把舵机/GPIO/灯光注册成工具，云端大模型下发结构化指令
- **小程序交互**：微信小程序通过BLE直连配网、舵机校准、动作下发、电量上报

#### 硬件清单（确定方案：参考小智AI开源方案）
- 主控：ESP32-S3 N16R8（16MB Flash + 8MB PSRAM，AI语音标准配置）
- 麦克风：INMP441 / ICS-43434（I2S数字麦克风，避免舵机串扰）
- 功放：MAX98357A（I2S功放，3.3V供电）
- 喇叭：8Ω 2-3W 或 4Ω 2-3W 腔体喇叭
- OLED屏：128×64 I2C SSD1306（表情显示）
- 舵机：2×MG90S（金属齿，180°定位型，云台水平+俯仰）或 4×SG92R（四足机器人）
- 开发板：ESP32-S3-DevKitC-1（WROOM N16R8模组，USB烧录）
- 服务端：小智AI官方服务器（xiaozhi.me，Qwen实时模型免费）或自建Python服务端

---



### 4. 智能机械臂小车

#### 技术栈
- **硬件**：下位机STM32 + 上位机RK3566/RK3576
- **软件**：ROS2、视觉抓取、SLAM导航规划
- **算法层**：计算机视觉算法、SLAM算法

#### 实践内容
- **智能机械臂小车实验**：
  - 下位机STM32：4麦克纳姆轮的无刷电机 + 6自由度机械臂的总线舵机 → STM32的PWM输出适合电机驱动控制
  - 上位机RK3566/RK3576：跑ROS2 → RK3566/RK3576的算力适合ROS2运行（视觉抓取、SLAM导航规划）
  - 激光雷达 + 深度相机：SLAM导航规划 + 视觉抓取 → 上位机的算力适合处理点云数据和图像数据
  - **语言指令导航（VLN 雏形）**：自然语言指令（如"去门口"）→ NLP/LLM 解析 → Nav2 路径规划执行，为视觉语言导航（VLN）打基础

#### 硬件清单
- 下位机STM32开发板（STM32F407）
- 上位机RK3566/RK3576开发板
- 4麦克纳姆轮的无刷电机
- 6自由度机械臂的总线舵机
- 激光雷达（RPLidar A1/A2）
- 深度相机（RealSense D435i）
- ROS2框架

---

### 5. 人形陪伴机器人（具身智能最难最全的部分）

#### 技术栈
- **硬件**：1米左右的人形本体 + 灵巧手
- **软件**：全身控制（WBC/MPC）、多模态感知融合、VLA算法
- **算法层**：VLA算法、世界模型

#### 实践内容
- **人形陪伴机器人实验**：
  - 人形本体：1米左右的人形本体 → 需要机器人驱动与控制（含机械臂关节动力学/本体结构设计）
  - 灵巧手：灵巧手 → 需要精密传动设计（行星滚柱丝杠、直线执行器）
  - 全身控制：WBC/MPC → 需要运动控制（轨迹规划、力控、全身平衡）
  - 多模态感知融合：视觉+触觉+本体感知 → 需要多模态感知融合算法
  - VLA算法：视觉语言模型 → 需要人工智能算法（VLA模型、世界模型）
  - **VLA 与模仿学习模块**：ACT/Diffusion Policy 模仿学习、VLM/VLA 策略、VLN 视觉语言导航、多模态感知融合（视觉+触觉+本体）

#### 硬件清单
- 1米左右的人形本体
- 灵巧手（精密传动组件）
- 全身控制算法（WBC/MPC）
- 多模态传感器（视觉+触觉+本体感知）
- VLA算法（AI服务器 + VLA模型）

---

## English Version

### 5 Practical Products (Path B: Software First)

---

### 1. Motor Driver Development Board (STM32G)

#### Tech Stack
- **Hardware**: STM32 + BLDC motor
- **Software**: FOC algorithm implementation, PWM control
- **Algorithm Layer**: Motor driving control algorithms

#### Practical Content
- **Motor Driver Development Lab**: G431 board's dedicated motor timers, HRTIM 184ps, CORDIC/FMAC acceleration suitable for motor driver development
- **BLDC Motor Three-Phase Control**: G431 board's three-phase half-bridge gate driver + MOS suitable for BLDC motor three-phase control
- **Sensorless FOC Algorithm Learning**: Luenberger observer, sliding mode observer, extended Kalman filter, high-frequency injection algorithms
- **PCBA Driver Board Flow**: schematic design → PCB layout/routing → Gerber/prototyping → soldering and debugging (corresponds to Module 3 of core course "Motor Driving Control"; verify on the G431 reference board first, then revise and prototype your own board)

#### Hardware List (Confirmed: Match FOC G431 Board)
- MCU: Match FOC G431 board (STM32G431CBT6/CBU6, built-in op-amps, triple/single resistor sampling switchable)
- Motor: BLDC motor (brushless motor with Hall sensor)
- Driver: G431 board built-in three-phase half-bridge gate driver + MOS (EG2133, 12-24V, max sampling 10A)
- Encoder: AS5600/AS5047P magnetic encoder (IIC/ABI/SPI format)
- Dev environment: STM32CubeMX + FreeRTOS

---

### 2. Balance Car (Motor Driver Control Experiment)

#### Tech Stack
- **Hardware**: Lower computer STM32 + Upper computer ESP32-S3/RK3566/RK3576
- **Software**: Motor driving control algorithm, PID control algorithm, upper computer control (WiFi remote control)
- **Algorithm Layer**: Motor driving control algorithms, PID control algorithms, upper computer control algorithms

#### Practical Content
- **Balance Car Lab**: 2 brushless/DC motors driver control (STM32's PWM output suitable for motor driving control), motor driver board design (PCB design/schematic drawing), PID control algorithm (position loop/speed loop cascade PID)
- **Upper Computer Control**: ESP32-S3/RK3566/RK3576's WiFi capability suitable for remote control, mini-program interaction, status display
- **Motor Driver Control Continuity**: First experiment's motor driving control algorithm foundation directly connects to balance car's motor driving control
- **Advanced mini-lab (optional)**: Wheel-legged balance / biped gait intro — add leg joints (wheel-legged chassis) or a small biped balance platform, introduce IMU+encoder state estimation (EKF), LQR/MPC balance control, and simulation + RL gait training in Gazebo/MuJoCo (bridges to humanoid legged balance)

#### Hardware List (Confirmed: Reference Balance Car Open-Source Solution)
- Lower computer: STM32 development board (STM32F407 or Match FOC G431 board, motor driving control dedicated)
- Motor: 2 brushless/DC motors (BLDC motor with Hall sensor)
- Driver board: Motor driver board (L298N/DRV8825/TB6612FNG/DRV8833, selected by power)
- Wheels: 2 wheels (balance car wheels, or mecanum wheels for differential control)
- Upper computer: ESP32-S3 development board (WiFi remote control) or RK3566/RK3576 development board (ROS2/upper computer control)
- Dev environment: STM32CubeMX + FreeRTOS (lower computer) + ESP-IDF (upper computer)

---

### 3. Desktop Robot (Dialogue Chatbot)

#### Tech Stack
- **Hardware**: ESP32 + Python server + mini-program interface
- **Software**: WiFi connection, voice interaction
- **Algorithm Layer**: AI algorithms (speech recognition, dialogue generation)

#### Practical Content
- **Desktop Robot Lab**: Reference XiaoZhi AI open-source solution (xiaozhi-esp32), ESP32-S3 WiFi/BLE suitable for connecting to AI servers
- **Voice Interaction Architecture**: Device-side wake-up detection (ESP-SR), mic capture, Opus encoding, playback, screen display; server-side ASR, LLM, TTS
- **MCP Protocol Control**: Device-side MCP registers servos/GPIO/LEDs as tools, cloud LLM dispatches structured commands
- **Mini-Program Interaction**: WeChat mini-program connects via BLE for provisioning, servo calibration, action dispatch, battery reporting

#### Hardware List (Confirmed: Reference XiaoZhi AI Open-Source Solution)
- MCU: ESP32-S3 N16R8 (16MB Flash + 8MB PSRAM, standard AI voice config)
- Microphone: INMP441 / ICS-43434 (I2S digital mic, avoids servo crosstalk)
- Amplifier: MAX98357A (I2S amp, 3.3V supply)
- Speaker: 8 ohm 2-3W or 4 ohm 2-3W cavity speaker
- OLED: 128x64 I2C SSD1306 (expression display)
- Servos: 2x MG90S (metal gears, 180 deg positioning, pan+tilt gimbal) or 4x SG92R (quadruped robot)
- Dev board: ESP32-S3-DevKitC-1 (WROOM N16R8 module, USB flashing)
- Server: XiaoZhi AI official server (xiaozhi.me, Qwen real-time model free) or custom Python server

---

### 4. Intelligent Robot Arm Car

#### Tech Stack
- **Hardware**: Lower computer STM32 + Upper computer RK3566/RK3576
- **Software**: ROS2, visual grasping, SLAM navigation planning
- **Algorithm Layer**: Computer vision algorithms, SLAM algorithms

#### Practical Content
- **Intelligent Robot Arm Car Lab**:
  - Lower computer STM32: 4 Mecanum wheel brushless motors + 6-DOF robot arm bus servos → STM32's PWM output suitable for motor driving control
  - Upper computer RK3566/RK3576: Running ROS2 → RK3566/RK3576's computing power suitable for ROS2 operation (visual grasping, SLAM navigation planning)
  - LiDAR + Depth camera: SLAM navigation planning + visual grasping → Upper computer's computing power suitable for processing point cloud data and image data
  - **Language-command navigation (VLN prototype)**: natural language command (e.g. "go to the door") → NLP/LLM parsing → Nav2 path planning and execution, laying the foundation for Vision-Language Navigation (VLN)

#### Hardware List
- Lower computer STM32 development board (STM32F407)
- Upper computer RK3566/RK3576 development board
- 4 Mecanum wheel brushless motors
- 6-DOF robot arm bus servos
- LiDAR (RPLidar A1/A2)
- Depth camera (RealSense D435i)
- ROS2 framework

---

### 5. Humanoid Companion Robot (Hardest and Most Comprehensive Part of Embodied AI)

#### Tech Stack
- **Hardware**: 1-meter humanoid body + dexterous hand
- **Software**: Whole-body control (WBC/MPC), multimodal perception fusion, VLA algorithms
- **Algorithm Layer**: VLA algorithms, world models

#### Practical Content
- **Humanoid Companion Robot Lab**:
  - Humanoid body: 1-meter humanoid body → requires robot motion and dynamics (body structure design)
  - Dexterous hand: dexterous hand → requires precision transmission design (planetary roller screws, linear actuators)
  - Whole-body control: WBC/MPC → requires motion control (trajectory planning, force control, whole-body balance)
  - Multimodal perception fusion: vision + tactile + proprioceptive → requires multimodal perception fusion algorithms
  - VLA algorithm: vision language model → requires AI algorithms (VLA model, world model)
  - **VLA & imitation learning module**: ACT/Diffusion Policy imitation learning, VLM/VLA policies, VLN vision-language navigation, multimodal perception fusion (vision + tactile + proprioception)

#### Hardware List
- 1-meter humanoid body
- Dexterous hand (precision transmission components)
- Whole-body control algorithms (WBC/MPC)
- Multimodal sensors (vision + tactile + proprioceptive)
- VLA algorithm (AI server + VLA model)