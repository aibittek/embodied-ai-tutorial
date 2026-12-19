import io

p = "docs/practical-labs.md"
s = open(p, encoding="utf-8").read()

# 改标题：从"4个实践产品"改成"5个实践产品"
old1 = "### 4个实践产品（路线B：软件先学）"
new1 = "### 5个实践产品（路线B：软件先学）"
assert old1 in s, "old1 not found"
s = s.replace(old1, new1)

# 改第三个实验编号：从"### 3. 智能机械臂小车"改成"### 4. 智能机械臂小车"
old2 = "### 3. 智能机械臂小车"
new2 = "### 4. 智能机械臂小车"
assert old2 in s, "old2 not found"
s = s.replace(old2, new2)

# 改第四个实验编号：从"### 4. 人形陪伴机器人"改成"### 5. 人形陪伴机器人"
old3 = "### 4. 人形陪伴机器人（具身智能最难最全的部分）"
new3 = "### 5. 人形陪伴机器人（具身智能最难最全的部分）"
assert old3 in s, "old3 not found"
s = s.replace(old3, new3)

# 在第二个实验之后插入第三个实验（平衡车）
# 找到第二个实验结束后的分隔符，插入平衡车实验
insert_point = s.find("#### 硬件清单（确定方案：参考小智AI开源方案）")
# 找到硬件清单结束后的分隔符
end_idx = s.find("---", insert_point)
# 在分隔符之后插入平衡车实验
balance_car_section = """
### 3. 平衡车（电机驱动控制实验）

#### 技术栈
- **硬件**：下位机STM32 + 上位机ESP32-S3/RK3566/RK3576
- **软件**：电机驱动控制算法、PID控制算法、上位机控制（WiFi远程操控）
- **算法层**：电机驱动控制算法、PID控制算法、上位机控制算法

#### 实践内容
- **平衡车实验**：2个无刷电机/直流电机驱动控制（STM32的PWM输出适合电机驱动控制）、电机驱动板设计（PCB设计/原理图绘制）、PID控制算法（位置环/速度环串级PID）
- **上位机控制**：ESP32-S3/RK3566/RK3576的WiFi能力适合远程操控、小程序交互、状态显示
- **电机驱动控制衔接**：第一个实验的电机驱动控制算法基础直接衔接平衡车的电机驱动控制

#### 硬件清单（确定方案：参考平衡车开源方案）
- 下位机：STM32开发板（STM32F407或火柴FOC G431板，电机驱动控制专用）
- 电机：2个无刷电机/直流电机（BLDC motor，带霍尔传感器）
- 驱动板：电机驱动板（L298N/DRV8825/TB6612FNG/DRV8833，根据功率选型）
- 轮子：2个轮子（平衡车轮子，或麦克纳姆轮用于差速控制）
- 上位机：ESP32-S3开发板（WiFi远程操控）或RK3566/RK3576开发板（跑ROS2/上位机控制）
- 开发环境：STM32CubeMX + FreeRTOS（下位机）+ ESP-IDF（上位机）

---

"""
# 插入平衡车实验
s = s[:end_idx + 3] + balance_car_section + s[end_idx + 3:]

open(p, "w", encoding="utf-8").write(s)
print("docs/practical-labs.md third experiment inserted")