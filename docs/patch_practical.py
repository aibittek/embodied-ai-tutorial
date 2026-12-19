import io

p = "docs/practical-labs.md"
s = open(p, encoding="utf-8").read()

# 中文版本第一个实验的硬件清单改成火柴方案
old1 = """#### 硬件清单
- STM32开发板（STM32F407）
- BLDC motor（无刷电机）
- 电机驱动板（L298N、DRV8825）
- PCB设计工具（KiCad、Altium Designer）"""
new1 = """#### 硬件清单（确定方案：火柴FOC G431板）
- 主控：火柴FOC G431板（STM32G431CBT6/CBU6，内置运放，三/单电阻采样可切换）
- 电机：BLDC motor（无刷电机，带霍尔传感器）
- 驱动：G431板自带三相半桥栅驱+MOS（EG2133，12-24V，最大采样10A）
- 编码器：AS5600/AS5047P磁编码器（IIC/ABI/SPI制式）
- 开发环境：STM32CubeMX + FreeRTOS"""

assert old1 in s, "old1 not found"
s = s.replace(old1, new1)

# 中文版本第一个实验的实践内容也同步更新
old2 = """#### 实践内容
- **电机驱动开发实验**：STM32G的定时器中断、PWM输出适合电机驱动开发
- **BLDC motor三相控制**：STM32的PWM输出适合BLDC motor的三相控制
- **电机驱动板设计**：PCB设计（原理图绘制、PCB布局）"""
new2 = """#### 实践内容
- **电机驱动开发实验**：G431板的专用电机定时器、HRTIM 184ps、CORDIC/FMAC加速适合电机驱动开发
- **BLDC motor三相控制**：G431板的三相半桥栅驱+MOS适合BLDC motor的三相控制
- **无感FOC算法学习**：龙伯格观测器、滑模观测器、扩展卡尔曼滤波、高频注入算法"""

assert old2 in s, "old2 not found"
s = s.replace(old2, new2)

# English version第一个实验的硬件清单改成火柴方案
old3 = """#### Hardware List
- STM32 development board (STM32F407)
- BLDC motor (brushless motor)
- Motor driver board (L298N, DRV8825)
- PCB design tools (KiCad, Altium Designer)"""
new3 = """#### Hardware List (Confirmed: Match FOC G431 Board)
- MCU: Match FOC G431 board (STM32G431CBT6/CBU6, built-in op-amps, triple/single resistor sampling switchable)
- Motor: BLDC motor (brushless motor with Hall sensor)
- Driver: G431 board built-in three-phase half-bridge gate driver + MOS (EG2133, 12-24V, max sampling 10A)
- Encoder: AS5600/AS5047P magnetic encoder (IIC/ABI/SPI format)
- Dev environment: STM32CubeMX + FreeRTOS"""

assert old3 in s, "old3 not found"
s = s.replace(old3, new3)

# English version第一个实验的实践内容也同步更新
old4 = """#### Practical Content
- **Motor Driver Development Lab**: STM32G's timer interrupts and PWM output suitable for motor driver development
- **BLDC Motor Three-Phase Control**: STM32's PWM output suitable for BLDC motor three-phase control
- **Motor Driver Board Design**: PCB design (schematic drawing, PCB layout)"""
new4 = """#### Practical Content
- **Motor Driver Development Lab**: G431 board's dedicated motor timers, HRTIM 184ps, CORDIC/FMAC acceleration suitable for motor driver development
- **BLDC Motor Three-Phase Control**: G431 board's three-phase half-bridge gate driver + MOS suitable for BLDC motor three-phase control
- **Sensorless FOC Algorithm Learning**: Luenberger observer, sliding mode observer, extended Kalman filter, high-frequency injection algorithms"""

assert old4 in s, "old4 not found"
s = s.replace(old4, new4)

open(p, "w", encoding="utf-8").write(s)
print("docs/practical-labs.md replaced")