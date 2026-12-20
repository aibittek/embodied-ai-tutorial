# Open Embodied AI Tutorial

> 简体中文 · English

## Project Overview

This is a globally open embodied AI course repository, containing university curriculum (fundamentals → core courses → practical labs) + hardware kits + open-source projects.

## Course Structure (Organized by Major Direction)

### Three-Major Combination
This repository covers three major directions' core capabilities:
- **Electronic Information Direction** → Hardware (Electronic Technology Basics → Embedded Systems → Motor Driving Control)
- **Robotics Direction** → Motion Control (Fundamentals of Robotics → ROS2 / Perception & Navigation / Robot Driving & Control)
- **Artificial Intelligence** → Algorithms (AI Mathematics Foundation → ML/DL, CV, RL, NLP, Edge AI Deployment)

### Fundamentals (One merged foundation course per direction)

#### Electronic Information Direction Fundamentals (1 required course)
1. ★ **Electronic Technology Basics**: Circuit analysis (component identification, Ohm's law, Kirchhoff's laws, series/parallel circuits), analog electronics (amplifiers, filters, operational amplifiers), digital electronics (logic gates, sequential circuits, registers), signal & filtering basics (sampling theorem, filter implementation, FFT basics)

#### Robotics Direction Fundamentals (1 required course)
1. ★ **Fundamentals of Robotics**: Robot Introduction (homogeneous transformation matrices, D-H parameters, forward/inverse kinematics, Jacobian matrices, dynamics); Mechanical Principles & Structure (mechanism theory, component design, bearing/reducer selection, SolidWorks modeling, engineering drawings, FEA basics); Motion Control Principles (feedback systems, PID, stability analysis, state-space/LQR, MPC, state estimation EKF/UKF, trajectory planning, force control, WBC theory)

#### AI Direction Fundamentals (1 required course)
1. ★ **AI Mathematics Foundation (incl. Python & Data Analysis)**: Advanced Mathematics (calculus, ordinary differential equations); Linear Algebra (vectors, matrix operations, matrix transformations); Probability & Statistics (random variables, probability distributions, parameter estimation, hypothesis testing); Python & Data Analysis (Python syntax, data structures, NumPy/Pandas, data preprocessing and analysis tools)

> ★ **Key fundamentals**: all three direction foundation courses are ★ key. Former "Mechanical Design & CAD" and "Motion Control Principles" merged into "Fundamentals of Robotics"; former "Python & Data Analysis" merged into "AI Mathematics Foundation"; former "Motor Science" merged into the core course "Motor Driving Control".

> **Total: 3 required fundamental courses** (one per direction), covering three major directions' core capabilities.

### Core Courses (Organized by Direction, Path B: Software First)

#### Electronic Information Direction Core Courses (2 courses)
1. **Embedded Systems (incl. C Language Basics)**: Module 1 C Language Basics (syntax, pointers, memory management); Module 2 Embedded Development (STM32/Arduino, interrupts); Module 3 RTOS (FreeRTOS, incl. real-time tuning); Module 4 Bus Communication (CAN/RS485/EtherCAT); Module 5 Sensor Driving & Upper Computer (I2C/SPI, IMU/camera/LiDAR calibration, embedded Linux and RK3566/RK3576)
2. **Motor Driving Control (incl. Motor Science & Driver Board Design)**: Module 1 Motor Science (DC/AC/servo motors, equivalent circuits); Module 2 Motor Driving Control (servo control, BLDC driving, FOC algorithm implementation); Module 3 Driver Board Design (PCBA: schematic → PCB layout/routing → Gerber, circuit simulation, KiCad/Altium Designer)

#### Robotics Direction Core Courses (3 courses)
1. **ROS2 Basics**: ROS2 nodes, messages, services, navigation framework, Gazebo simulation and RViz visualization
2. **Intelligent Perception and Navigation Control**: Path planning, SLAM algorithms, navigation planning, intelligent perception, multimodal perception fusion (vision + tactile + proprioception), Vision-Language Navigation (VLN)
3. **Robot Driving and Control**: 6-DOF robot arm joint dynamics analysis, robot driving control algorithms, trajectory planning, grasping control, force/impedance control, joint modules (reducers/encoders/backlash)

#### AI Core Courses (5 courses)
1. **Machine Learning & Deep Learning**: Machine learning algorithms, neural network basics, deep learning frameworks, neural network architecture, imitation learning basics (behavior cloning, ACT/Diffusion Policy concepts, prerequisite for VLA)
2. **Computer Vision**: Image processing, object recognition, 3D vision (point cloud processing), multimodal large models (VLM) basics
3. **Reinforcement Learning**: Q-learning, policy gradients, PPO/SAC, parallel simulation training (Isaac Gym/MuJoCo), sim2real
4. **Natural Language Processing**: NLP basics, text processing, dialogue generation, Transformer explanation, large language model (LLM) basics
5. **Edge AI Deployment & Optimization**: Model quantization, inference acceleration, embedded deployment (TensorRT, ONNX Runtime), training-quantization-deployment data loop, VLA/large model edge deployment (multimodal inference)

> VLA/imitation learning foundations are taught in "Machine Learning & Deep Learning" (imitation learning), "Computer Vision" (VLM), "Natural Language Processing" (LLM) and "Edge AI Deployment & Optimization" (VLA edge deployment); end-to-end integration is done in the Humanoid lab. Multimodal perception fusion is taught in "Intelligent Perception and Navigation Control" and the Humanoid lab.

> **Total: 10 core courses**, covering three major directions' core capabilities. Path B: Software First (Embedded Systems with C language and sensor driving → Motor Driving Control with motor science and driver-board PCBA design).

### Practical Labs (5 Practical Products, Path B: Software First)

#### 1. Motor Driver Development Board (STM32G)
| Tech Stack | Hardware | Software | Algorithm Layer |
|-------------|----------|----------|-----------------|
| **Motor Driver Development Board** | **STM32G** + BLDC motor | Motor driving control algorithm, sensorless FOC algorithm | Motor driving control algorithm, sensorless FOC algorithm |

- **Practical Content**: Motor driver development lab (G431 board's dedicated motor timers, HRTIM 184ps, CORDIC/FMAC acceleration), BLDC motor three-phase control (three-phase half-bridge gate driver + MOS), sensorless FOC algorithm learning (Luenberger observer, sliding mode observer, extended Kalman filter, high-frequency injection algorithms), PCBA driver board flow (schematic → PCB layout/routing → Gerber/prototyping → soldering and debugging)
- **Hardware List**: MCU Match FOC G431 board (STM32G431CBT6/CBU6, built-in op-amps, triple/single resistor sampling switchable), BLDC motor (brushless motor with Hall sensor), Driver G431 board built-in three-phase half-bridge gate driver + MOS (EG2133, 12-24V, max sampling 10A), Encoder AS5600/AS5047P magnetic encoder, Dev environment STM32CubeMX + FreeRTOS

#### 2. Balance Car (Motor Driver Control Experiment) — **Lower Computer STM32 + Upper Computer ESP32-S3/RK3566/RK3576**
| Tech Stack | Hardware | Software | Algorithm Layer |
|-------------|----------|----------|-----------------|
| **Balance Car** | **Lower computer STM32** + **Upper computer ESP32-S3/RK3566/RK3576** | Motor driving control algorithm, PID control algorithm, upper computer control (WiFi remote control) | Motor driving control algorithms, PID control algorithms, upper computer control algorithms |

- **Practical Content**: Balance car lab (2 brushless/DC motors driver control, motor driver board design, PID control algorithm position loop/speed loop cascade PID), upper computer control (ESP32-S3/RK3566 WiFi remote control/mini-program interaction/status display), advanced mini-lab (optional: wheel-legged balance/biped gait intro, IMU+encoder state estimation EKF, LQR/MPC, Gazebo/MuJoCo simulation and RL gait training)
- **Hardware List**: Lower computer STM32 development board (STM32F407 or Match FOC G431 board), Motor 2 brushless/DC motors (BLDC motor with Hall sensor), Driver board motor driver board (L298N/DRV8825/TB6612FNG/DRV8833), Wheels 2 wheels (balance car wheels or mecanum wheels), Upper computer ESP32-S3 development board or RK3566/RK3576 development board, Dev environment STM32CubeMX + FreeRTOS (lower computer) + ESP-IDF (upper computer)

#### 3. Desktop Robot (Dialogue Chatbot) — **ESP32-S3**
| Tech Stack | Hardware | Software | Algorithm Layer |
|-------------|----------|----------|-----------------|
| **Desktop Robot** | **ESP32-S3** + Python server + mini-program interface | WiFi/BLE connection, voice interaction, MCP protocol control | AI algorithm (speech recognition, dialogue generation) |

- **Practical Content**: Desktop robot lab (reference XiaoZhi AI open-source solution xiaozhi-esp32), voice interaction architecture (device-side wake-up detection/mic capture/Opus encoding/playback/screen display, server-side ASR/LLM/TTS), MCP protocol control, mini-program interaction (BLE direct provisioning/servo calibration/action dispatch/battery reporting)
- **Hardware List**: MCU ESP32-S3 N16R8 (16MB Flash + 8MB PSRAM), Microphone INMP441/ICS-43434, Amplifier MAX98357A, Speaker 8 ohm/4 ohm cavity speaker, OLED 128x64 SSD1306, Servos 2x MG90S or 4x SG92R, Dev board ESP32-S3-DevKitC-1, Server XiaoZhi AI official server or custom Python server

---

#### 4. Intelligent Robot Arm Car — **Lower Computer STM32 + Upper Computer RK3566/RK3576**
| Tech Stack | Hardware | Software | Algorithm Layer |
|-------------|----------|----------|-----------------|
| **Intelligent Robot Arm Car** | **Lower computer STM32** + **Upper computer RK3566/RK3576** | ROS2, visual grasping, SLAM navigation planning | Computer vision algorithm, SLAM algorithm |

- **Practical Content**: Intelligent robot arm car lab (4 Mecanum wheel brushless motors + 6-DOF robot arm bus servos + LiDAR + depth camera), language-command navigation (VLN prototype: natural language command → NLP/LLM parsing → Nav2 execution)
- **Hardware List**: Lower computer STM32 development board (STM32F407), Upper computer RK3566/RK3576 development board, 4 Mecanum wheel brushless motors, 6-DOF robot arm bus servos, LiDAR (RPLidar A1/A2), depth camera (RealSense D435i), ROS2 framework

#### 5. Embodied AI Humanoid Companion Robot
| Tech Stack | Hardware | Software | Algorithm Layer |
|-------------|----------|----------|-----------------|
| **Humanoid Companion Robot** | 1-meter humanoid body + dexterous hand | Whole-body control (WBC/MPC), multimodal perception fusion, VLA algorithms | VLA algorithm, world model |

- **Practical Content**: Humanoid companion robot lab (body structure design + precision transmission design + whole-body control + multimodal perception fusion + VLA algorithms), VLA & imitation learning module (ACT/Diffusion Policy, VLM/VLA policies, VLN vision-language navigation)
- **Hardware List**: 1-meter humanoid body, dexterous hand (precision transmission components), whole-body control algorithm (WBC/MPC), multimodal sensors (vision + tactile + proprioception), VLA algorithm (AI server + VLA model)

> **Total: 5 practical products**, covering all capabilities of embodied AI. Path B: Software First (motor driver development board → balance car → desktop robot → intelligent robot arm car → embodied AI humanoid companion robot).

## Getting Started

1. Clone the repository: `git clone https://github.com/aibittek/embodied-ai-tutorial.git`
2. Follow the learning path in `resources/learning-path.md` (general path + major-specific paths, Path B: Software First)
3. Complete core courses in `docs/core-courses.md` (organized by direction, total 10 courses)
4. Complete practical products in `docs/practical-labs.md` (5 practical products)

## Contributing

- Report issues via GitHub Issues
- Submit PRs for course improvements
- Contribute translations (English ↔ Chinese)

## License

MIT License - allows free use, modification, and distribution