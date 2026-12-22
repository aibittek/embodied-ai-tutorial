# 基础课程 / Fundamentals

> 6 门基础课，按依赖顺序排列：数学（算法类）→ Python（算法类）→ 机器人技术基础（运动控制类）→ 电子技术基础（电子类）→ C（电子类）→ C++（运动控制类）
> 每门课标注类别：电子类 / 运动控制类 / 算法类；编程语言详见 `docs/programming-fundamentals.md`

## 中文版本

### ★ 人工智能数学基础（算法类）
- **模块1 高等数学**：微积分、常微分方程
- **模块2 线性代数**：向量、矩阵运算、向量空间、矩阵变换
- **模块3 概率论与数理统计**：随机变量、概率分布、参数估计、假设检验
- **前置**：无（高中数学）｜支撑：Python、机器人技术基础、ML/DL、CV、RL、NLP

### Python编程基础（含数据分析）（算法类）
- **内容**：Python 基础语法、数据结构、函数与模块、NumPy/Pandas/Matplotlib、数据预处理与数据分析工具
- **前置**：人工智能数学基础（建议）｜支撑：ML/DL、CV、RL、NLP、ROS2、端侧AI

### ★ 机器人技术基础（运动控制类）
- **模块1 机器人导论**：齐次变换矩阵、D-H 参数、正/逆运动学、雅可比矩阵、动力学
- **模块2 机械原理与结构**：机构学、零件设计、轴承/减速器选型、SolidWorks 建模、工程图纸、FEA 基础
- **模块3 运动控制原理**：反馈系统、PID、稳定性分析、状态空间/LQR、MPC、状态估计（EKF/UKF）、轨迹规划、力控、WBC 理论
- **前置**：人工智能数学基础（线代）；建议同步修电子技术基础｜支撑：ROS2、感知导航、机器人驱动与控制

### ★ 电子技术基础（电子类）
- **模块1 电路分析**：元器件识别（电阻/电容/电感/二极管/三极管）、欧姆定律、基尔霍夫定律、串联并联电路
- **模块2 模拟电子**：放大器、滤波器、运算放大器
- **模块3 数字电子**：逻辑门、时序电路、寄存器
- **模块4 信号与滤波基础**：采样定理、滤波实现、FFT 基础
- **前置**：无（建议先修数学）｜支撑：嵌入式系统、电机驱动控制（PCBA）、机器人技术基础

### C语言基础（电子类）
- **内容**：语法、数据类型、流程控制、函数、指针、内存管理、结构体与数据结构（栈/队列/链表/环形缓冲/查找排序）
- **前置**：无（建议先修 Python）｜支撑：嵌入式系统、电机驱动控制（单片机/嵌入式用 C/C++）

### C++编程基础（运动控制类）
- **内容**：C++ 语法、类与对象、继承/多态、STL 容器与算法、内存管理、模板基础
- **前置**：C语言基础｜支撑：ROS2、嵌入式、算法工程（ROS 用 C++/Python）

---

## English Version

> 6 foundation courses in dependency order: Math (Algorithm) → Python (Algorithm) → Fundamentals of Robotics (Motion Control) → Electronic Technology Basics (Electronics) → C (Electronics) → C++ (Motion Control)
> Each course is tagged Electronics / Motion Control / Algorithm; languages see `docs/programming-fundamentals.md`

### ★ AI Mathematics Foundation (Algorithm)
- **Module 1 Advanced Mathematics**: Calculus, ordinary differential equations
- **Module 2 Linear Algebra**: Vectors, matrix operations, vector spaces, matrix transformations
- **Module 3 Probability & Statistics**: Random variables, probability distributions, parameter estimation, hypothesis testing
- **Prereq**: none (high school math) | Supports: Python, Fundamentals of Robotics, ML/DL, CV, RL, NLP

### Python Programming Basics (incl. Data Analysis) (Algorithm)
- **Content**: Python syntax, data structures, functions and modules, NumPy/Pandas/Matplotlib, data preprocessing and data analysis tools
- **Prereq**: AI Mathematics Foundation (recommended) | Supports: ML/DL, CV, RL, NLP, ROS2, Edge AI

### ★ Fundamentals of Robotics (Motion Control)
- **Module 1 Robot Introduction**: Homogeneous transformation matrices, D-H parameters, forward/inverse kinematics, Jacobian matrices, dynamics
- **Module 2 Mechanical Principles & Structure**: Mechanism design, component design, bearing/reducer selection, SolidWorks modeling, engineering drawings, FEA basics
- **Module 3 Motion Control Principles**: Feedback systems, PID, stability analysis, state-space/LQR, MPC, state estimation (EKF/UKF), trajectory planning, force control, WBC theory
- **Prereq**: AI Mathematics Foundation (linear algebra); Electronic Technology Basics recommended in parallel | Supports: ROS2, Perception & Navigation, Robot Driving & Control

### ★ Electronic Technology Basics (Electronics)
- **Module 1 Circuit Analysis**: Component identification (resistor/capacitor/inductor/diode/transistor), Ohm's law, Kirchhoff's laws, series/parallel circuits
- **Module 2 Analog Electronics**: Amplifiers, filters, operational amplifiers
- **Module 3 Digital Electronics**: Logic gates, sequential circuits, registers
- **Module 4 Signal & Filtering Basics**: Sampling theorem, filter implementation, FFT basics
- **Prereq**: none (math recommended) | Supports: Embedded Systems, Motor Driving Control (PCBA), Fundamentals of Robotics

### C Language Basics (Electronics)
- **Content**: syntax, data types, control flow, functions, pointers, memory management, structs and data structures (stack/queue/linked list/ring buffer, search & sort)
- **Prereq**: none (Python recommended) | Supports: Embedded Systems, Motor Driving Control (MCU/embedded use C/C++)

### C++ Programming Basics (Motion Control)
- **Content**: C++ syntax, classes and objects, inheritance/polymorphism, STL containers and algorithms, memory management, template basics
- **Prereq**: C Language Basics | Supports: ROS2, Embedded, algorithm engineering (ROS uses C++/Python)
