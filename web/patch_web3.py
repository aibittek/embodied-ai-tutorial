import io

p = "web/index.html"
s = open(p, encoding="utf-8").read()

# 改标题：从"实践课程 · 4个产品"改成"实践课程 · 5个产品"
old1 = """    <h2><span class="idx">LAB</span><span data-zh="实践课程 · 4个产品" data-en="Practical Labs · 4 products">实践课程 · 4个产品</span></h2>"""
new1 = """    <h2><span class="idx">LAB</span><span data-zh="实践课程 · 5个产品" data-en="Practical Labs · 5 products">实践课程 · 5个产品</span></h2>"""
assert old1 in s, "old1 not found"
s = s.replace(old1, new1)

# 改副标题：从"电机驱动开发板 → 桌面机器人 → 智能机械臂小车 → 具身智能人形陪伴机器人"改成"电机驱动开发板 → 桌面机器人 → 平衡车 → 智能机械臂小车 → 具身智能人形陪伴机器人"
old2 = """    <span class="sub" data-zh="电机驱动开发板 → 桌面机器人 → 智能机械臂小车 → 具身智能人形陪伴机器人"
         data-en="Motor Driver Development Board → Desktop Robot → Smart Robot Arm Car → Embodied AI Humanoid Companion">电机驱动开发板 → 桌面机器人 → 智能机械臂小车 → 具身智能人形陪伴机器人</span>"""
new2 = """    <span class="sub" data-zh="电机驱动开发板 → 桌面机器人 → 平衡车 → 智能机械臂小车 → 具身智能人形陪伴机器人"
         data-en="Motor Driver Development Board → Desktop Robot → Balance Car → Smart Robot Arm Car → Embodied AI Humanoid Companion">电机驱动开发板 → 桌面机器人 → 平衡车 → 智能机械臂小车 → 具身智能人形陪伴机器人</span>"""
assert old2 in s, "old2 not found"
s = s.replace(old2, new2)

# 改描述：从"四个渐进式实践产品"改成"五个渐进式实践产品"
old3 = """  <p class="desc" data-zh="四个渐进式实践产品：从电机驱动开发板到桌面机器人，再到机械臂小车，最后到具身智能人形陪伴机器人。"
     data-en="Four progressive practical products: from motor driver development board to desktop robot, to robot arm car, finally to embodied AI humanoid companion.">四个渐进式实践产品：从电机驱动开发板到桌面机器人，再到机械臂小车，最后到具身智能人形陪伴机器人。</p>"""
new3 = """  <p class="desc" data-zh="五个渐进式实践产品：从电机驱动开发板到桌面机器人，再到平衡车，再到机械臂小车，最后到具身智能人形陪伴机器人。"
     data-en="Five progressive practical products: from motor driver development board to desktop robot, to balance car, to robot arm car, finally to embodied AI humanoid companion.">五个渐进式实践产品：从电机驱动开发板到桌面机器人，再到平衡车，再到机械臂小车，最后到具身智能人形陪伴机器人。</p>"""
assert old3 in s, "old3 not found"
s = s.replace(old3, new3)

# 在第二个实验之后插入第三个实验（平衡车）卡片
# 找到第二个实验结束后的分隔符
insert_point = s.find("      <div class=\"foot\"><span data-zh=\"交互层实践\" data-en=\"Interaction layer practice\">交互层实践</span></div>")
# 找到第二个实验结束后的 </article>
end_idx = s.find("</article>", insert_point)
# 在 </article> 之后插入平衡车卡片
balance_car_card = """

    <article class="card reveal">
      <div class="top"><span class="code">LAB-03</span></div>
      <h3 data-zh="3. 平衡车（电机驱动控制实验）" data-en="3. Balance Car (Motor Driver Control Experiment)">3. 平衡车（电机驱动控制实验）</h3>
      <p data-zh="平衡车（确定方案：参考平衡车开源方案）：2个无刷电机/直流电机驱动控制，电机驱动板设计，PID控制算法。上位机ESP32-S3/RK3566的WiFi远程操控、小程序交互、状态显示。"
         data-en="Balance car (confirmed: reference balance car open-source solution): 2 brushless/DC motors driver control, motor driver board design, PID control algorithm. Upper computer ESP32-S3/RK3566 WiFi remote control, mini-program interaction, status display.">平衡车（确定方案：参考平衡车开源方案）：2个无刷电机/直流电机驱动控制，电机驱动板设计，PID控制算法。上位机ESP32-S3/RK3566的WiFi远程操控、小程序交互、状态显示。</p>
      <div class="meta">
        <span class="tag" data-zh="平衡车方案" data-en="Balance Car Solution">平衡车方案</span><span class="tag teal" data-zh="PID控制" data-en="PID Control">PID控制</span><span class="tag amber" data-zh="电机驱动" data-en="Motor Driver">电机驱动</span>
      </div>
      <div class="foot"><span data-zh="电机驱动控制实践" data-en="Motor driver control practice">电机驱动控制实践</span></div>
    </article>

"""
# 插入平衡车卡片
s = s[:end_idx + 9] + balance_car_card + s[end_idx + 9:]

# 改第四个实验编号：从"3. 智能机械臂小车"改成"4. 智能机械臂小车"
old4 = """      <div class="top"><span class="code">LAB-03</span></div>
      <h3 data-zh="3. 智能机械臂小车" data-en="3. Smart Robot Arm Car">3. 智能机械臂小车</h3>"""
new4 = """      <div class="top"><span class="code">LAB-04</span></div>
      <h3 data-zh="4. 智能机械臂小车" data-en="4. Smart Robot Arm Car">4. 智能机械臂小车</h3>"""
assert old4 in s, "old4 not found"
s = s.replace(old4, new4)

# 改第五个实验编号：从"4. 具身智能人形陪伴机器人"改成"5. 具身智能人形陪伴机器人"
old5 = """      <div class="top"><span class="code">LAB-04</span></div>
      <h3 data-zh="4. 具身智能人形陪伴机器人" data-en="4. Embodied AI Humanoid Companion Robot">4. 具身智能人形陪伴机器人</h3>"""
new5 = """      <div class="top"><span class="code">LAB-05</span></div>
      <h3 data-zh="5. 具身智能人形陪伴机器人" data-en="5. Embodied AI Humanoid Companion Robot">5. 具身智能人形陪伴机器人</h3>"""
assert old5 in s, "old5 not found"
s = s.replace(old5, new5)

open(p, "w", encoding="utf-8").write(s)
print("web/index.html third experiment inserted")