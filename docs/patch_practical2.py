import io

p = "docs/practical-labs.md"
s = open(p, encoding="utf-8").read()

# 中文版本第二个实验的硬件清单改成确定方案（参考小智AI开源方案）
old1 = """#### 硬件清单
- ESP32开发板（ESP32 DevKit）
- Python服务端（PyTorch/TensorFlow）
- 小程序界面端（微信小程序）
- AI服务器（OpenAI API或其他AI服务）
- STM32开发板（用于桌面硬件关节的电机控制）
- 舵机（SG90、MG996R）或伺服电机（Dynamixel AX-18、AX-12）"""
new1 = """#### 硬件清单（确定方案：参考小智AI开源方案）
- 主控：ESP32-S3 N16R8（16MB Flash + 8MB PSRAM，AI语音标准配置）
- 麦克风：INMP441 / ICS-43434（I2S数字麦克风，避免舵机串扰）
- 功放：MAX98357A（I2S功放，3.3V供电）
- 喇叭：8Ω 2-3W 或 4Ω 2-3W 腔体喇叭
- OLED屏：128×64 I2C SSD1306（表情显示）
- 舵机：2×MG90S（金属齿，180°定位型，云台水平+俯仰）或 4×SG92R（四足机器人）
- 开发板：ESP32-S3-DevKitC-1（WROOM N16R8模组，USB烧录）
- 服务端：小智AI官方服务器（xiaozhi.me，Qwen实时模型免费）或自建Python服务端"""
assert old1 in s, "old1 not found"
s = s.replace(old1, new1)

# 中文版本第二个实验的实践内容也同步更新
old2 = """#### 实践内容
- **桌面机器人实验**：ESP32的WiFi能力适合连接AI服务器（如OpenAI API）
- **Python服务端**：Python服务端适合AI算法实现（如语音识别、对话生成）
- **小程序界面端**：小程序界面端适合用户交互
- **电机放在桌面硬件的关节上**：STM32 + 舵机/伺服电机，运动控制、轨迹规划"""
new2 = """#### 实践内容
- **桌面机器人实验**：参考小智AI开源方案（xiaozhi-esp32），ESP32-S3的WiFi/BLE能力适合连接AI服务器
- **语音交互架构**：端侧做唤醒词检测（ESP-SR）、麦克风采集、Opus编码、播放、屏幕显示；服务端做ASR、LLM、TTS
- **MCP协议控制**：设备端MCP把舵机/GPIO/灯光注册成工具，云端大模型下发结构化指令
- **小程序交互**：微信小程序通过BLE直连配网、舵机校准、动作下发、电量上报"""
assert old2 in s, "old2 not found"
s = s.replace(old2, new2)

# English version第二个实验的硬件清单改成确定方案
old3 = """#### Hardware List
- ESP32 development board (ESP32 DevKit)
- Python server (PyTorch/TensorFlow)
- Mini-program interface (WeChat mini program)
- AI server (OpenAI API or other AI services)
- STM32 development board (for desktop hardware joint motor control)
- Servo motors (SG90, MG996R) or servo actuators (Dynamixel AX-18, AX-12)"""
new3 = """#### Hardware List (Confirmed: Reference XiaoZhi AI Open-Source Solution)
- MCU: ESP32-S3 N16R8 (16MB Flash + 8MB PSRAM, standard AI voice config)
- Microphone: INMP441 / ICS-43434 (I2S digital mic, avoids servo crosstalk)
- Amplifier: MAX98357A (I2S amp, 3.3V supply)
- Speaker: 8 ohm 2-3W or 4 ohm 2-3W cavity speaker
- OLED: 128x64 I2C SSD1306 (expression display)
- Servos: 2x MG90S (metal gears, 180 deg positioning, pan+tilt gimbal) or 4x SG92R (quadruped robot)
- Dev board: ESP32-S3-DevKitC-1 (WROOM N16R8 module, USB flashing)
- Server: XiaoZhi AI official server (xiaozhi.me, Qwen real-time model free) or custom Python server"""
assert old3 in s, "old3 not found"
s = s.replace(old3, new3)

# English version第二个实验的实践内容也同步更新
old4 = """#### Practical Content
- **Desktop Robot Lab**: ESP32's WiFi capability suitable for connecting to AI servers (e.g., OpenAI API)
- **Python Server**: Python server suitable for AI algorithm implementation (e.g., speech recognition, dialogue generation)
- **Mini-Program Interface**: Mini-program interface suitable for user interaction
- **Motor on desktop hardware joint**: STM32 + servo motors/servo actuators, motion control, trajectory planning"""
new4 = """#### Practical Content
- **Desktop Robot Lab**: Reference XiaoZhi AI open-source solution (xiaozhi-esp32), ESP32-S3 WiFi/BLE suitable for connecting to AI servers
- **Voice Interaction Architecture**: Device-side wake-up detection (ESP-SR), mic capture, Opus encoding, playback, screen display; server-side ASR, LLM, TTS
- **MCP Protocol Control**: Device-side MCP registers servos/GPIO/LEDs as tools, cloud LLM dispatches structured commands
- **Mini-Program Interaction**: WeChat mini-program connects via BLE for provisioning, servo calibration, action dispatch, battery reporting"""
assert old4 in s, "old4 not found"
s = s.replace(old4, new4)

open(p, "w", encoding="utf-8").write(s)
print("docs/practical-labs.md second experiment replaced")