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

### Fundamentals (6 courses, listed in dependency order; cards are tagged Electronics / Motion Control / Algorithm)

| # | Course | Category | Prerequisite | Notes |
|---|--------|----------|--------------|-------|
| FND-01 | ★ **AI Mathematics Foundation** | Algorithm | none (high school math) | Advanced Mathematics (calculus/ODEs), Linear Algebra (vectors/matrices/transformations), Probability & Statistics (random variables/distributions/parameter estimation/hypothesis testing) |
| FND-02 | **Python Programming Basics (incl. Data Analysis)** | Algorithm | AI Mathematics Foundation (recommended) | Python syntax/data structures, NumPy/Pandas/Matplotlib, data preprocessing and analysis |
| FND-03 | ★ **Fundamentals of Robotics** | Motion Control | AI Mathematics Foundation (linear algebra); Electronics recommended in parallel | Robot Introduction (homogeneous transforms/D-H/forward & inverse kinematics/Jacobian/dynamics) + Mechanical Principles & Structure (mechanisms/components/bearings & reducers/SolidWorks/engineering drawings/FEA) + Motion Control Principles (PID/LQR/MPC/EKF-UKF/trajectory planning/force control/WBC) |
| FND-04 | ★ **Electronic Technology Basics** | Electronics | none (math recommended) | Circuit analysis (components/Ohm/Kirchhoff/series-parallel) + analog electronics (amplifiers/filters/op-amps) + digital electronics (logic gates/sequential circuits/registers) + signal & filtering basics (sampling/filtering/FFT) |
| FND-05 | **C Language Basics** | Electronics | none (Python recommended) | Syntax, pointers, memory management, structs and data structures (stack/queue/linked list/ring buffer/search & sort) (MCU/embedded use C/C++) |
| FND-06 | **C++ Programming Basics** | Motion Control | C Language Basics | C++ syntax, classes/objects, STL, memory management, templates (ROS uses C++/Python) |

> ★ **Key fundamentals**: AI Mathematics Foundation, Electronic Technology Basics, Fundamentals of Robotics. Former "Mechanical Design & CAD" and "Motion Control Principles" merged into "Fundamentals of Robotics"; Python split out as an independent language course (C / C++ / Python, three language basics).

> **Total: 6 fundamental courses** (Math 1 + Languages 3 + Electronics 1 + Control 1).

### Core Courses (10 courses, listed in dependency order; cards are tagged Electronics / Motion Control / Algorithm)

| # | Course | Category | Prerequisite | Supports Labs |
|---|--------|----------|--------------|---------------|
| CORE-01 | **Embedded Systems (incl. Sensor Driving & RTOS)** | Electronics | C Language Basics, Electronic Technology Basics | Lab1-5 |
| CORE-02 | **Motor Driving Control (incl. Motor Science & Driver Board PCBA)** | Electronics | Embedded Systems, Electronic Technology Basics | Lab1/Lab2/Lab5 |
| CORE-03 | **Machine Learning & Deep Learning** | Algorithm | AI Mathematics Foundation, Python Basics | Lab3/Lab4/Lab5 |
| CORE-04 | **Computer Vision** | Algorithm | Machine Learning & Deep Learning, Python Basics | Lab4/Lab5 |
| CORE-05 | **Reinforcement Learning** | Algorithm | Machine Learning & Deep Learning, Python Basics | Lab5 |
| CORE-06 | **Natural Language Processing** | Algorithm | Machine Learning & Deep Learning, Python Basics | Lab3/Lab4/Lab5 |
| CORE-07 | **Edge AI Deployment & Optimization** | Algorithm | ML/DL, CV or NLP, Embedded Systems | Lab3/Lab4/Lab5 |
| CORE-08 | **ROS2 Basics** | Motion Control | C++/Python Basics, Fundamentals of Robotics | Lab4/Lab5 |
| CORE-09 | **Intelligent Perception & Navigation Control** | Motion Control | ROS2 Basics, Computer Vision | Lab4/Lab5 |
| CORE-10 | **Robot Driving & Control** | Motion Control | Fundamentals of Robotics, Motor Driving Control, ROS2 Basics | Lab4/Lab5 |

> Module details see `docs/core-courses.md`; VLA/imitation learning foundations are taught in ML/DL (imitation learning), CV (VLM), NLP (LLM), Edge AI Deployment (VLA deployment); end-to-end integration is in the Humanoid lab; multimodal fusion is in "Intelligent Perception & Navigation Control" and the Humanoid lab.

> **Total: 10 core courses**, covering three major directions' core capabilities.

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