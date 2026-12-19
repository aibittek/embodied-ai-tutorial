import io

p = "web/index.html"
s = open(p, encoding="utf-8").read()

# 改第二个实验的标签：ESP32 -> ESP32-S3 N16R8（小智AI方案主控）
old1 = """      <div class="meta">
        <span class="tag" data-zh="ESP32" data-en="ESP32">ESP32</span><span class="tag teal" data-zh="Python服务端" data-en="Python Server">Python服务端</span><span class="tag amber" data-zh="微信小程序" data-en="WeChat Mini-Program">微信小程序</span>
      </div>"""
new1 = """      <div class="meta">
        <span class="tag" data-zh="小智AI方案" data-en="XiaoZhi AI Solution">小智AI方案</span><span class="tag teal" data-zh="ESP32-S3" data-en="ESP32-S3">ESP32-S3</span><span class="tag amber" data-zh="语音交互" data-en="Voice Interaction">语音交互</span>
      </div>"""

assert old1 in s, "old1 not found"
s = s.replace(old1, new1)

# 改第二个实验的描述内容
old2 = """      <p data-zh="ESP32的WiFi能力适合连接AI服务器（如OpenAI API）。Python服务端适合AI算法实现。小程序界面端适合用户交互。"
         data-en="ESP32 WiFi suitable for connecting AI servers (e.g. OpenAI API). Python server suitable for AI algorithm implementation. Mini-program interface for user interaction.">ESP32的WiFi能力适合连接AI服务器（如OpenAI API）。Python服务端适合AI算法实现。小程序界面端适合用户交互。</p>"""
new2 = """      <p data-zh="桌面机器人（确定方案：参考小智AI开源方案）：ESP32-S3的WiFi/BLE能力适合连接AI服务器。端侧做唤醒词检测、麦克风采集、Opus编码、播放、屏幕显示；服务端做ASR、LLM、TTS。MCP协议控制舵机/GPIO/灯光。"
         data-en="Desktop robot (confirmed: reference XiaoZhi AI open-source solution): ESP32-S3 WiFi/BLE suitable for connecting to AI servers. Device-side wake-up detection, mic capture, Opus encoding, playback, screen display; server-side ASR, LLM, TTS. MCP protocol controls servos/GPIO/LEDs.">桌面机器人（确定方案：参考小智AI开源方案）：ESP32-S3的WiFi/BLE能力适合连接AI服务器。端侧做唤醒词检测、麦克风采集、Opus编码、播放、屏幕显示；服务端做ASR、LLM、TTS。MCP协议控制舵机/GPIO/灯光。</p>"""

assert old2 in s, "old2 not found"
s = s.replace(old2, new2)

open(p, "w", encoding="utf-8").write(s)
print("web/index.html second experiment replaced")