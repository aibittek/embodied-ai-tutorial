import io

p = "web/index.html"
s = open(p, encoding="utf-8").read()

# 改第一个实验的标签：STM32G474 -> STM32G431（火柴方案主控）
old1 = """      <div class="meta">
        <span class="tag" data-zh="STM32G474" data-en="STM32G474">STM32G474</span><span class="tag teal" data-zh="BLDC motor" data-en="BLDC motor">BLDC motor</span><span class="tag amber" data-zh="电机驱动板" data-en="Motor Driver Board">电机驱动板</span>
      </div>"""
new1 = """      <div class="meta">
        <span class="tag" data-zh="火柴FOC G431" data-en="Match FOC G431">火柴FOC G431</span><span class="tag teal" data-zh="BLDC motor" data-en="BLDC motor">BLDC motor</span><span class="tag amber" data-zh="无感FOC" data-en="Sensorless FOC">无感FOC</span>
      </div>"""

assert old1 in s, "old1 not found"
s = s.replace(old1, new1)

# 改第一个实验的描述内容
old2 = """      <p data-zh="电机驱动控制板：STM32G的定时器中断、PWM输出适合电机驱动控制。BLDC motor三相控制，电机驱动板设计。"
         data-en="Motor driver control board: STM32G timer interrupts, PWM output suitable for motor control. BLDC motor three-phase control, motor driver board design.">电机驱动控制板：STM32G的定时器中断、PWM输出适合电机驱动控制。BLDC motor三相控制，电机驱动板设计。</p>"""
new2 = """      <p data-zh="电机驱动开发板（确定方案：火柴FOC G431板）：G431板的专用电机定时器、HRTIM 184ps、CORDIC/FMAC加速适合电机驱动开发。三相半桥栅驱+MOS，无感FOC算法学习。"
         data-en="Motor driver development board (confirmed: Match FOC G431 board): G431 board's dedicated motor timers, HRTIM 184ps, CORDIC/FMAC acceleration suitable for motor driver development. Three-phase half-bridge gate driver + MOS, sensorless FOC algorithm learning.">电机驱动开发板（确定方案：火柴FOC G431板）：G431板的专用电机定时器、HRTIM 184ps、CORDIC/FMAC加速适合电机驱动开发。三相半桥栅驱+MOS，无感FOC算法学习。</p>"""

assert old2 in s, "old2 not found"
s = s.replace(old2, new2)

open(p, "w", encoding="utf-8").write(s)
print("web/index.html replaced")