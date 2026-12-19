# Open Embodied AI Tutorial

> 简体中文 · English

## Project Overview

This is a globally open embodied AI course repository, containing university curriculum (fundamentals → core courses → practical labs) + hardware kits + open-source projects.

## Course Structure (Organized by Major Direction)

### Three-Major Combination
This repository covers three major directions' core capabilities:
- **Electronic Information Engineering** → Hardware (circuits, signal systems, motor driving control)
- **Robotics Engineering** → Motion Control (mechanical design, automatic control theory, motor science)
- **Artificial Intelligence** → Algorithms (advanced mathematics, linear algebra, probability theory, deep learning)

### Fundamentals (Organized by Major Direction)

#### Electronic Information Fundamentals (5 required courses)
1. **Circuit Analysis**: Kirchhoff's laws, circuit theorems
2. **Analog Electronics**: Amplifiers, filters, operational amplifiers
3. **Digital Electronics**: Logic gates, sequential circuits, registers
4. **Signal Systems**: Fourier transform, filtering, sampling
5. **Digital Signal Processing (DSP)**: Discrete signal processing, FFT, filtering algorithms

#### Robotics Fundamentals (5 required courses)
1. **Mechanical Design Fundamentals**: Mechanism theory, component design, bearing selection
2. **Engineering Drawing (CAD)**: 3D drawing, engineering drawings
3. **Theoretical Mechanics/Material Mechanics**: Statics, dynamics, stress analysis
4. **Automatic Control Theory**: Feedback systems, PID control, stability analysis
5. **Motor Science**: DC motors, AC motors, motor principles

#### AI Fundamentals (5 required courses)
1. **Advanced Mathematics**: Calculus, ordinary differential equations
2. **Linear Algebra**: Matrix operations, vector spaces
3. **Probability Theory and Mathematical Statistics**: Random variables, probability distributions
4. **Python Programming**: Basic syntax, data structures
5. **C++ Programming**: Pointers, memory management

> **Total: 15 required fundamental courses**, covering three major directions' core capabilities.

### Core Courses (Organized by Major Direction, Path B: Software First)

#### Electronic Information Core Courses (5 courses)
1. **C Language**: C language basics, pointers, memory management
2. **Embedded Systems**: STM32/Arduino development, interrupt handling system, RTOS (FreeRTOS)
3. **Sensor Technology**: Sensor driving circuit design, data calibration
4. **Motor Driving Control (FOC)**: FOC algorithm implementation, servo motor control
5. **Schematic and PCB Design**: Schematic drawing, PCB layout, routing, circuit simulation

#### Robotics Core Courses (4 courses)
1. **Robot Kinematics/Dynamics**: Robot body structure design, joint module design, kinematics and dynamics analysis
2. **ROS (Robot Operating System)**: ROS nodes, messages, services, navigation framework
3. **SLAM and Navigation**: Path planning, SLAM algorithms, navigation planning
4. **Robot Arm Control**: Robot arm control algorithms, trajectory planning, grasping control

#### AI Core Courses (5 courses)
1. **Data Analysis**: Data analysis basics, data preprocessing, Python data analysis tools
2. **Machine Learning (including Reinforcement Learning)**: Machine learning algorithms, neural network basics, Q-learning, policy gradients
3. **Deep Learning**: Deep learning frameworks, Transformer explanation, neural network architecture
4. **Computer Vision**: Image processing, object recognition, 3D vision (point cloud processing)
5. **Natural Language Processing**: NLP basics, text processing, dialogue generation

> VLA algorithm and multimodal perception fusion will be taught in later practical courses.

> **Total: 14 core courses**, covering three major directions' core capabilities. Path B: Software First (C Language → Embedded Systems → Sensor Technology → Motor Driving Control FOC → Schematic and PCB Design).

### Practical Labs (4 Practical Products, Path B: Software First)

#### 1. FOC Motor (STM32)
| Tech Stack | Hardware | Software | Algorithm Layer |
|-------------|----------|----------|-----------------|
| **FOC Motor Control** | **STM32** + BLDC motor | FOC algorithm implementation, PWM control | Motor driving control algorithm |

- **Practical Content**: FOC motor control lab, BLDC motor three-phase control, motor driver board design
- **Hardware List**: STM32 development board (STM32F407), BLDC motor (brushless motor), motor driver board (L298N, DRV8825), PCB design tools (KiCad, Altium Designer)

#### 2. Desktop Robot (Dialogue Chatbot) — **ESP32**
| Tech Stack | Hardware | Software | Algorithm Layer |
|-------------|----------|----------|-----------------|
| **Desktop Robot** | **ESP32** + Python server + mini-program interface | WiFi connection, voice interaction | AI algorithm (speech recognition, dialogue generation) |

- **Practical Content**: Desktop robot lab, Python server, mini-program interface
- **Hardware List**: ESP32 development board (ESP32 DevKit), Python server (PyTorch/TensorFlow), mini-program interface (WeChat mini program), AI server (OpenAI API or other AI service)

#### 3. Intelligent Robot Arm Car — **Lower Computer STM32 + Upper Computer RK3566/RK3576**
| Tech Stack | Hardware | Software | Algorithm Layer |
|-------------|----------|----------|-----------------|
| **Intelligent Robot Arm Car** | **Lower computer STM32** + **Upper computer RK3566/RK3576** | ROS2, visual grasping, SLAM navigation planning | Computer vision algorithm, SLAM algorithm |

- **Practical Content**: Intelligent robot arm car lab (4 Mecanum wheel brushless motors + 6-DOF robot arm bus servos + LiDAR + depth camera)
- **Hardware List**: Lower computer STM32 development board (STM32F407), Upper computer RK3566/RK3576 development board, 4 Mecanum wheel brushless motors, 6-DOF robot arm bus servos, LiDAR (RPLidar A1/A2), depth camera (RealSense D435i), ROS2 framework

#### 4. Humanoid Companion Robot (Hardest and Most Comprehensive Part of Embodied AI)
| Tech Stack | Hardware | Software | Algorithm Layer |
|-------------|----------|----------|-----------------|
| **Humanoid Companion Robot** | 1-meter humanoid body + dexterous hand | Whole-body control (WBC/MPC), multimodal perception fusion, VLA algorithms | VLA algorithm, world model |

- **Practical Content**: Humanoid companion robot lab (body structure design + precision transmission design + whole-body control + multimodal perception fusion + VLA algorithms)
- **Hardware List**: 1-meter humanoid body, dexterous hand (precision transmission components), whole-body control algorithm (WBC/MPC), multimodal sensors (vision + tactile + proprioception), VLA algorithm (AI server + VLA model)

> **Total: 4 practical products**, covering all capabilities of embodied AI. Path B: Software First (FOC motor → desktop robot → intelligent robot arm car → humanoid companion robot).

## Getting Started

1. Clone the repository: `git clone https://github.com/aibittek/embodied-ai-tutorial.git`
2. Follow the learning path in `resources/learning-path.md` (general path + major-specific paths, Path B: Software First)
3. Complete core courses in `docs/core-courses.md` (organized by major direction, total 14 courses)
4. Complete practical products in `docs/practical-labs.md` (4 practical products)

## Contributing

- Report issues via GitHub Issues
- Submit PRs for course improvements
- Contribute translations (English ↔ Chinese)

## License

MIT License - allows free use, modification, and distribution