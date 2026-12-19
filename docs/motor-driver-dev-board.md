# 电机驱动开发板产品分析（淘宝检索对比）

检索日期：2026-12-19（中文环境）
来源口径：淘宝/天猫聚合页、立创开源硬件平台（OSHWHub）、电子工程世界、GitHub、SimpleFOC 官方文档、淘宝聚合链接。淘宝商品详情页需登录才能直接抓取，故链接多为开源项目所附的淘宝链接或店铺聚合链接；价格为抓取时点数据，下单前以商品页为准。

---

## 一、按关键字检索到的商品与链接

### 1. 关键字"电机控制开发板"
- 野火 STM32F103 电机开发板（步进/有刷/无刷/FOC PID，天猫野火数码旗舰店）
  - 券后约 ¥235（原价 ¥314.8，在售价 ¥268）
  - 链接：tao.hooos.com 商品页
- "匠心科技"无刷电机开发板 STM32 BLDC/PMSM FOC，¥405（淘宝精选）
- 中微半导体 CMS32M5524 无刷电机 FOC 控制开发板（淘宝好物网），¥220.99 起
- APM32F103 直流无刷 BLDC 电机开发板，¥274.40（营销文来源，参数未详）
- STM32F103C8T6 无感 FOC 驱控板，¥549（营销文，仅单一来源）
- 正点原子 ATK-DMG474 电机开发板（STM32G474VET6，资料 2100+ 页）

### 2. 关键字"BLDC 驱动板"
- 4T_BLDC G4Q1 无刷电机控制板（官方淘宝 gxct.taobao.com）
- JYQD_V8.10B / V8.20B 直流无刷驱动板 ¥30 / ¥32.8；JYQD_V7.5E 700W 驱动板 ¥57.5
- 24V 75W 三相无感驱动板 ¥10.5；600W 驱动控制板 ¥24–26；BLDC-24W 5–40V 2A 有感驱动模块 ¥11

### 3. 关键字"STM32 电机控制板"
- 图锐科技 SimpleFOC 驱动板 103/405（淘宝 id=656368067494）
- MC_GD32（GD32F303 FOC 无刷驱动器，开源，含淘宝地址 id=816424031911）
- STM32G431 电机驱动板（开源，立创）
- FOC 无刷电机驱动板 F405RG 双路（开源）

### 4. 关键字"FOC 开发板"
- 灯哥开源 FOC 控制器 DengFOC V3P / V4 / Mini（淘宝在售成品，¥60–65，含 ESP32）
- Makerbase ODrive3.6 FOC BLDC 双电机控制器 ¥187；ODrive3.6 集成编码器主板 ¥220；外星科技 ODrive3.6 ¥168
- MKS Dual FOC V3.1 双路驱动板（套餐一裸板/套餐二+ESP32/套餐三+AS5600 2804 电机）
- YuanHub-Y01 GaN 电机控制开发板（源力Hub企业店，开源，复刻成本 ¥752）
- 野火 BLDC 驱动板（FOC/PID，配套视频+PDF+例程，¥256.2 起）
- STEVAL-SPIN3202 / EVSPIN32G4 等 ST 板（立创商城/淘宝代理有售）

### 5. 关键字"电机驱动板"
- L298N 双 H 桥模块（天猫/淘宝多家，¥7.2–10.65，也可 ¥9.5–25.8）
- TB6612 模块 / DRV8833 模块（立创开发板配套扩展）
- 立创 ASP32/ESP32S3R8N8 开发板 + DRV8833 扩展（立创开发板 ¥35.9）

### 6. 关键字"SimpleFOC"
- SimpleFOC Mini v2（DRV8316，Makerfabs/淘宝），¥20.7 起；SimpleFOCShield v3.2；DriveShield v1.8（Makerfabs）
- "柠檬FOC"开源板/邮票孔板（淘宝店"柠檬FOC"，GD32 主控，全开源）
- SimpleFOC_X ESP32 驱控一体板（开源，无成品购买链接）

### 7. 关键字"ODrive"
- ODrive3.6（Makerbase ¥187 / 外星科技 ¥168 / 集成编码器 ¥220）
- JC4805 ODrive 架构驱动板 ¥139–288（营销文，参数待核实）

### 8. 关键字"立创电机板"
- 立创官方店无专门"电机控制开发板"现货，仅有通用开发板（地阔星 F103 ¥11.46、ESP32S3R8N8 ¥35.9）+ 电机驱动模块
- "立创电机板"实际多指立创开源平台作者开源、并在淘宝售成品的项目（柠檬FOC、STM32G431 板、SimpleFOC_X、F405RG 双路、HYW FOC、YuanHub-Y01、24.47 元 FOC 板等）

---

## 二、硬件参数对比表

### A. 开源 FOC 驱控一体板 / 双路板（淘宝有成品）

| 商品 | 主控芯片 | 驱动芯片 | 电压-电流规格 | 接口/传感器 | 参考价 |
|---|---|---|---|---|---|
| DengFOC V3P/V4（灯哥） | ESP32（WEMOS Lolin32 Lite） | 栅极驱动 IC + MOS；V3 起加 INA240A2 在线电流检测 | 12–24V；峰值 12A；单路 140W、双路 280W；采样 10mΩ（可换 1mΩ，±33A） | IIC/ABI/SPI/HALL/PWM 编码器；串口；双电机 | ¥60–65（含 ESP32） |
| DengFOC Mini | 无主控（外接 ESP32/STM32/Arduino） | DRV8313 | 8–35V；2.5A/相持续；反接保护 | 3×PWM IN、2.54mm 端子 | 未检索到独立标价 |
| STM32G431 电机驱动板（开源） | STM32G431CBU6（内置运放） | 3 路半桥栅极驱动 + MOS（单/三电阻可选） | 默认 24V 输入；10V 栅极驱动 | CAN、串口、PWM、电位器、霍尔/编码器、SWD、反电动势检测 | 开源，有淘宝售（未标价） |
| SimpleFOC_X（ESP32 驱控一体） | ESP32-WROOM-32E（240MHz） | DRV8313（2.5A 峰值@24V） | 12–24V；INA240A2 Inline 采样 ±3.3A | CH340C USB 串口+自动下载、WS2812、AS5600 等 I2C | 开源 |
| F405RG 双路 FOC | STM32F405RGT6（168MHz，1MB Flash） | FD6288T×2 + IRFS3607×12；MCP6024×2 | 未标电压/电流 | HALL×2、ABZ×2、LCD1602/OLED12864、UART×1、USB×1 | 开源，代码 GitHub |
| 柠檬FOC 开源板/邮票孔板 | GD32C103C8T6 | 预驱 FD6288 + LMV358 电流采样 | 未标（适配云台电机） | 串口号（邮票孔版加串口协议） | 淘宝"柠檬FOC"店（未标价） |
| HYW FOC（何易位） | GD32F303CC（M4F 120MHz） | 三相半桥栅极驱动 + MOS | 未标 | 两相低侧采样、AS5600 I2C、USART×2、SWD、RGB、CAN | 开源 |
| YuanHub-Y01（GaN） | STM32H743VGT6（480MHz）+ 8M SPI Flash | 英诺赛科 ISG3204LA GaN 驱动 | 24–72V；额定 10A 有效值，48V 下 400W | 2×RS485、CAN FD（120Ω 拨码）、EtherCAT（LAN9252）、CP2102 USB-C、PT1000 温度接口 | 复刻成本 ¥752 |
| MKS Dual FOC V3.1 | 外接 ESP32（套餐二含 ESP32） | 未明示 | 9–36V（ESP32 版） | 双路电流环、I2C（AS5600 等） | 淘宝套餐一/二/三 |
| 野火 BLDC 驱动板 | 外挂（配合野火主控板） | MOS 搭建，光耦+AMC1200 隔离；0.01Ω 采样，偏置 1.65V；10A 过流保护 | 12–70V；最高 700W；10A 过流保护 | 三相电流+反电动势采样、霍尔/编码器、电源电压检测 | ¥256.2 起 |
| 野火 F103 电机开发板 | STM32F103/F407/H743 主控板 | 由无刷驱动板提供 | — | 2 有刷/无刷、4 步进、2 舵机、编码器、CAN/485/232、以太网、USB、LCD、SWD，IO 全隔离 | 券后约 ¥235 |
| 正点原子 ATK-DMG474 | STM32G474VET6（170MHz） | 光耦隔离接口 | — | 2 步进、2 编码器、2 有刷/无刷共用、2 舵机、USB/串口/I2C/SPI/CAN/RS485/RS232 | 淘宝在售（价格未抓取） |
| STM32-FOC 轮腿板 | STM32F103C6T6/C8T6 | DRV8313 | 12V；电压型扭矩环 | CAN(TJA1050T) 1Mbps，500Hz 反馈，AS5600，按键 | 物料 ≈¥25 |
| SimpleFOC Mini v2.3 | 无主控 | DRV8316（3-PWM） | 5–35V；8A 峰值；三相低侧 150mV/A | SPI 传感器接口 | ¥20.7 起 |
| SimpleFOC QtFOC v1.6 / Nano | QtFOC 配 XIAO/QT Py；Nano 配 Arduino Nano | DRV8316 / DRV8313 | 8–35V，8A 峰值（QtFOC）；8–30V，2.5A/相（Nano） | SPI + STEMMA QT | Makerfabs/Tindie |
| SimpleFOCShield v3.2/4 | 无（Arduino/Nucleo 扩展） | v3.2 DRV8313 + ACS712；v4 DRV8316 | 8–35V；v4 3–5A 持续 8A 峰值；v4 INA240A2 5mΩ | 可堆叠双电机、编码器/Hall/I2C/SPI | 15–30€ |
| SimpleFOC DriveShield v1.8 | 无（Arduino shield） | DRV8320H + 6×BSZ0904NSI | 8–30V；20A 持续、30A 峰值实测；INA240A1 2mΩ | 可堆叠双电机、STEMMA QT、JST SPI | 25–40€ |
| ODrive V3.6 | ODrive 原版 MCU（STM32F4） | 板载栅极驱动 + MOS（双电机） | 12–48V；60A（120A 峰值） | USB/CAN，双编码器 | ¥168–187（淘宝兼容版） |
| ODrive3.6 集成编码器主板（MKS） | 同上 | 集成 AS5047P | 大电流单路 | 集成 AS5047P 编码器 | ¥219.99 |

### B. 通用/教学型电机控制开发板与驱动模块

| 商品 | 主控芯片 | 驱动芯片 | 电压-电流 | 接口 | 参考价 |
|---|---|---|---|---|---|
| 立创 L298N 模块 | 无（需外接 MCU） | L298N 双 H 桥 | 驱动 5–24V；持续 2A、峰值 3A | ENA/ENB(PWM)、IN1–4、+5V 输出 | ¥7.2–10.65 |
| 立创 TB6612 模块 | 无 | TB6612FNG | <12V；1A/通道；VCC 2.7–5.5V | PWM、STBY、AIN1/2、BIN1/2 | 淘宝在售 |
| 立创 DRV8833 模块 | 无 | DRV8833 | <12V；1A/通道 | PWM、AIN/BIN、STBY | 淘宝在售 |
| JYQD_V8.10B / V8.20B | 内置控制器 | 未明示 | 5V/12V/18V/24V | 调速/控制信号 | ¥30 / ¥32.8 |
| 24V 75W 无感无刷驱动板 | 未明示 | 未明示 | 24V / 75W | 电位器 | ¥10.5 |
| 600W 无刷驱动控制板 | 未明示 | 未明示 | 6–24V；600W | 电位器 | ¥24–26 |
| BLDC-24W 有感无刷模块 | 未明示 | 未明示 | 5–40V；2A；霍尔有感 | PWM | ¥11 |
| STEVAL-SPIN3202（立创商城） | STSPIN32F0A（内置 STM32F0） | STD140N6F7 功率级 | 7–45V；15Arms；单分流 | 霍尔/编码器、内置 ST-LINK | 立创商城在售 |
| EVSPIN32G4 / G4NH | STSPIN32G4（内置 STM32G431） | STL110N10F7 MOSFET | 10–75V；20Arms；3/1-shunt 可配 | Arduino 连接器、CAN、编码器/霍尔、NTC、板载 ST-LINK | 立创商城在售 |
| ESP32 电机驱动开发板（小鹏 STEM） | ESP32-WROOM-32（4MB） | 4 路编码/直流电机，3A/路 | 6–16V | 4 编码电机口、4 直流口复用、4 舵机、5×I2C、SPI、13 IO；Mixly/Arduino/Python | 淘宝在售 |
| ESP32 无刷驱动板 20A | ESP32-WROOM-32E | 3×IR2104 + 6×NMOS（30V/30A） | 12–28V；最大 20A；INA240A2 两相 10mΩ | AS5600/AS5047P 磁编码（I2C/SPI） | 电商在售 |
| ESP32 Motor Driver Board Rev2 | ESP32 | 3×TB67H450FNG | 5–20V（典型 12V）；1A（3A） | 电流检测 0.47Ω、ISP 接口、Wi-Fi OTA | Switch Science/Amazon |
| OSYOO ESP32 Motor Driver v1.0 | ESP32-WROOM-32E | L293DD 双 H 桥 | 7–18V；约 600mA/1.2A 峰值每通道 | Type-C、I2C、舵机、MPU6050 | 淘宝有售 |
| 24.47 元 FOC 驱动板（开源） | STM32F103C8T6 | EG2133 栅极驱动 + NCE6050 | ≤30V；建议 ≤20A；INA181A2 + 1mΩ | 1 串口、2 I2C（接 AS5600） | 物料 ¥24.47 |
| CMS32M5524 学习板 | CMS32M5524（专用电机 MCU） | 未明示 | 12–24V；3–5A；70–120W | 无感/有感 | ¥220.99 起 |
| Umotion SERVO C2 | STM32G431 | 未明示 | — | 三相 BLDC/PMSM FOC | ¥408.00（天猫/拼多多/京东/淘宝/苏宁） |
| 欧艾迪 OID-CANOPEN | 内置工业驱动 | 未明示 | 12–80V；20–60A 持续 / 40–120A 峰值；1000–3000W | CANOPEN/ADC/PWM/IO；USB-C 配置 | 淘宝/官网 |

---

## 三、资源对比（SDK / 教程 / 开源地址）

| 商品 | SDK/库 | 教程文档 | 开源地址 | 开源协议 |
|---|---|---|---|---|
| DengFOC | DengFOC 库 + SimpleFOC 库 | 官网硬件文档、GitHub 文档、例程 10→25 个、B 站视频、论坛 | GitHub zhao-lin-github/Deng-s-foc-controller；官网 dengfoc.com | Apache-2.0 / GPL-3.0 |
| SimpleFOC 系列板 | SimpleFOC 库；SimpleFOC Studio 调参 | docs.simplefoc.com 完整文档 | GitHub / EasyEDA | 开源 |
| STM32G431 电机驱动板 | ST X-CUBE-MCSDK、Motor Profiler、MotorControl Workbench | 微信公众号"小张电子笔记" | OSHWHub | CC BY-NC-ND 3.0 |
| SimpleFOC_X | SimpleFOC 库（ESP32 版） | OSHWHub 原理说明 | OSHWHub | CC BY-NC-SA 3.0 |
| F405RG 双路 | 自研/SimpleFOC | OSHWHub 说明 | GitHub Cuixudong/BLDC_DRV | LGPL 3.0 |
| 柠檬FOC | Keil5 固件，FOC 移植自 ODrive | B 站"柠i檬树"视频 | OSHWHub（源码需进群） | GPL 3.0 |
| HYW FOC | 自研 FOC 库 | OSHWHub、B 站 | GitHub | 开源 |
| YuanHub-Y01 | 自研固件 | B 站"源力Hub"视频；手册 | 立创开源 + Gitee + GitHub | MIT |
| STM32-FOC 轮腿板 | Keil + HAL + SimpleFOC C 版 | GitHub README | GitHub | 开源 |
| 24.47 元 FOC 板 | 开源 | OSHWHub | OSHWHub、GitHub | GPL 3.0 |
| 野火电机系列 | 野火 HAL 库例程、FOC/PID 源码 | doc.embedfire.com、视频+PDF+例程 | 教程公开 | — |
| 正点原子 ATK-DMG474 | HAL/FOC/PID 源码 150+ 例程 | 教程 2100+ 页、UCOS/FreeRTOS/LVGL、视频 | 资料免费开源 | — |
| MC_GD32 | Keil MDK5 | GD32 手册 PDF | Gitee NewLeaf/mc_gd32 | Apache-2.0 |
| 4T_BLDC_G4Q1 | MDK 测试程序 | 用户手册、原理图 | Gitee fourT-tech/4T_BLDC_G4Q1 | MIT |
| L298N/TB6612/DRV8833（立创） | 立创 BSP 例程 | 立创 wiki 教程 | 立创 wiki | 官方开源 |
| ODrive3.6 | ODrive 官方固件、Python 工具 | 官方文档 | ODrive 官方 GitHub | 开源 |
| ST 官方板（STEVAL-SPIN3202/EVSPIN32G4/B-G431B-ESC1） | ST MC SDK（X-CUBE-MCSDK-Y） | ST 官网资料 | ST 官方 | — |

---

## 四、横向对比结论

1. 能"开箱跑 FOC"的驱控一体板：DengFOC（ESP32，¥60–65，双路，12A 峰值，SimpleFOC 生态、例程/视频最全）、STM32G431 板（STM32 原生 MCSDK 工具链）、SimpleFOC_X（ESP32+DRV8313，24V/2.5A，成本最低）。资源最丰富的是 DengFOC 和野火系列，其次是正点原子（2100+ 页）。
2. 需外接主控的"纯驱动板"：SimpleFOC Mini v2（¥20.7 起）、SimpleFOCShield v3.2/4、DriveShield v1.8、L6234 双路板。接入 Arduino/ESP32/STM32 即可用 SimpleFOC 库。
3. 大功率：DriveShield v1.8（30V/30A 实测）、ODrive V3.6（48V、120A 峰值）、野火 BLDC 驱动板（12–70V/700W）、YuanHub-Y01（24–72V/400W GaN，含 EtherCAT/CAN FD）。ODrive3.6 淘宝兼容版 ¥168–187，比官方便宜。
4. 教学/低门槛：L298N 模块（¥7–10）、TB6612/DRV8833 模块（<12V，1A）、ESP32 电机驱动开发板（4 路 3A）、M5Stack 4EncoderMotor。
5. 立创官方店无专门"电机控制开发板"现货；"立创电机板"实际多指立创开源平台作者开源并在淘宝售成品的项目。
6. 价格口径提示：同一商品有裸板/带主控/带电机/带编码器等 SKU；营销文里的 JC4805（¥139–288）、APM32F103 板（¥274.4）、STM32F103C8T6 无感板（¥549）等只有单一来源、缺芯片型号与电气参数，下单前向卖家索要原理图/BOM 核实。

## 五、针对"电机驱动开发板"实践课程的选型建议

| 课程定位 | 推荐组合 | 理由 |
|---|---|---|
| 入门教学、低成本 | DengFOC（¥60–65）+ 云台 BLDC | 含 ESP32、双路 FOC、例程/视频最全；注意功率适配云台电机 |
| 教学进阶、STM32G 方向 | 火柴FOC G431 板（¥109）或图锐科技 405 驱动板 | G431 有内置运放、三/单电阻采样、CAN/霍尔/编码器接口；405 双路带霍尔电机教程 |
| 高功率/工业级教学 | YuanHub-Y01（¥752 复刻）或野火 BLDC 驱动板（¥256.2） | YuanHub 含 EtherCAT/CAN FD；野火有配套视频+PDF+例程 |
| 国产低成本教学 | 24.47 元 FOC 板（物料）或柠檬FOC（¥未标） | 需自行焊接调试；柠檬FOC 全国产方案 |
| 机器人关节成品 | ODrive3.6 兼容版（¥168–187）或 ODrive S1（官方 $149） | 力矩/位置双闭环伺服 |

一句话结论：做教学用电机驱动开发板，性价比最好的是"火柴FOC G431 板（¥109）"或"图锐科技 405 驱动板"，跟你课程 STM32G 选型方向一致；更极致低成本可用 DengFOC（¥60–65）；国产替代（立创开源板）便宜但需自行焊接调试。

---

## 六、DengFOC / 火柴FOC / 野火 三方案深度对比（2026-12-19）

### 1. 硬件选型对比

| 维度 | DengFOC（灯哥开源） | 火柴FOC / 硬创社 G431 板 | 野火电机系列 |
|---|---|---|---|
| 主控 | ESP32（WEMOS Lolin32 Lite，背插，控制驱动一体化） | STM32G431CBT6 / G431CBU6（Cortex-M4F 170MHz，内置运放，FPU） | F103 拂晓 / F407 骄阳 / H743 繁星（STM32 主控板系列） |
| 驱动芯片 | 栅极驱动 IC + MOS 搭建（V3P/V4，三相半桥 ×2 路）；V4 加 INA240A2 在线电流检测 | EG2133 三相半桥栅驱（硬创社版，自带闭锁，无需设死区）；另一版 3 路半桥栅驱+MOS（G431 板） | 无刷驱动板（光耦+AMC1200 隔离，10mΩ 采样，偏置 1.65V，10A 过流保护）；L298/有刷/无刷/步进/舵机驱动板组合 |
| 电压/电流 | 12–24V；峰值 12A；双路 280W（单路 140W）；10mΩ 采样可换 1mΩ（±33A，支持部分航模电机） | 硬创社版 12–24V，最大采样 10A（推荐 ≤8A）；另一版默认 24V 输入，10V 栅极驱动，24V→12V→5V→3.3V 多级降压 | 12–70V；最高 700W；10A 过流保护；三相电流+反电动势采样；霍尔/编码器；电源电压检测 |
| 电机数/接口 | 2 电机；编码器 IIC/ABI/SPI/HALL/PWM；串口；双电机在线电流检测 | 1 电机（硬创社版）；0.96 寸 LCD（ST7735S）、IIC、HALL、SPI、UART、SWD、电位器、3 按键 1 LED；另一版 CAN/串口/PWM/电位器/霍尔/编码器/SWD，兼容三电阻和单电阻采样 | 2 有刷/无刷、4 步进、2 舵机接口；6 路模拟输入、3×4 隔离输入、1×4 隔离输出、编码器、CAN、485、MAX232、EEPROM、SPI FLASH、以太网、USB、RTC、SWD、LCD、串口屏；IO 全隔离 |
| 尺寸/封装 | 56.3×39.5mm×1.6mm | 硬创社版 99.5×68.0mm（双层板，0603 封装便于复刻焊接）；另一版 0.96 寸 LCD + 焊接辅助位图 | 底板 + 驱动板组合（牛角排线连接） |
| 特殊功能 | 双路大电流、电机参数自动识别、自平衡倒立摆/莱洛三角形/四足机器人等配套项目 | 板载 LCD 显示工作状态、电位器调速、紧急关断/动态调参、上位机波形显示；无感 FOC 龙伯格/滑模/扩展卡尔曼/高频注入算法学习 | 全功能学习评估板，可作为企业产品批量使用；配套 6 步 PWM、PID 位置/速度/双环控制 |

### 2. 价格对比

| 方案 | 价格口径 | 备注 |
|---|---|---|
| DengFOC | ¥60–65（含 ESP32，成品板） | V3 起 ¥60，V4 ¥65；开源协议 Apache-2.0/GPL-3.0，原理图/PCB/源代码免费，配套项目免费 |
| 火柴FOC G431 | ¥109（淘宝火柴FOC店，优惠 ¥109） | 硬创社版物料成本 ¥30–50（需自行焊接复刻）；另一版开源（淘宝未标价） |
| 野火 | 电机开发板 ¥235 券后（原价 ¥314.8，在售价 ¥268）；BLDC 驱动板 ¥256.2 起 | 主控板+驱动板组合；配套 PDF 教程 700+ 页 + 视频 + 例程免费 |

### 3. 资源丰富度对比

| 维度 | DengFOC | 火柴FOC / 硬创社 G431 | 野火电机系列 |
|---|---|---|---|
| SDK/库 | DengFOC 库 + SimpleFOC 库 2.2.1；Arduino 平台（Lolin32 Lite，No OTA）；打包 Arduino 安装包（含 IDE 1.8.19 + ESP32 Library 2.0.2s + SimpleFOC 2.2.1） | 硬创社版：STM32CubeMX 配置 + FreeRTOS 开发设计，兼容 SimpleFOC，可移植 FreeRTOS；另一版：ST X-CUBE-MCSDK、Motor Profiler、MotorControl Workbench | 野火 HAL 库例程、FOC/PID 源码；配套程序、PDF 文档、视频 |
| 教程文档 | dengfoc.com 官网硬件文档 + Gitee PDF 使用手册（含性能、电机选型、接线、编程环境、例程注释、焊接指南、常见问题） | 硬创社版：使用说明 + 焊接辅助位图 + GPIO 分配图；另一版：微信公众号"小张电子笔记"教程整理 | doc.embedfire.com 全套教程（电机产品资料汇总帖、PID/FOC/位置环/速度环/双环控制章节）、配套视频（B 站电机系列教学） |
| 例程数量 | 25 个例程（双电机开环/闭环速度/位置、IIC/ABI/SPI 双编码器、步进电机开环/闭环、霍尔/双霍尔、旋钮+速度、重力前馈、蓝牙控制等） | 硬创社版：测试程序验证（下载程序需先停电机转动）；另一版：配套例程（6 步换相、PID 位置/速度/双环控制） | 150+ 例程（有刷/无刷/步进/舵机/PID/FOC/PMSM 等），配套视频 + 17 章位置环/16 章速度环/18 章双环控制教程 |
| 开源地址 | GitHub zhao-lin-github/Deng-s-foc-controller；Gitee antoninus；官网 dengfoc.com | 硬创社版：OSHWHub；另一版：GitHub Cuixudong/BLDC_DRV（LGPL 3.0）；Gitee NewLeaf/mc_gd32（Apache-2.0） | 教程公开（doc.embedfire.com、firebbs.cn 论坛帖）；购买地址：步进/有刷/无刷驱动板、F103/F407/H743 电机板 |
| 配套项目/视频 | 灯哥开源四足机器人、平衡车、倒立摆、莱洛三角形、智能旋钮、1.2NM 大力矩电机套装；B 站视频 | 硬创社版：无刷电机 FOC 控制算法学习（龙伯格/滑模/扩展卡尔曼/高频注入）；另一版：B 站"柠i檬树"视频（柠檬FOC） | 配套视频（B 站电机系列教学：步进/有刷/无刷/舵机/PMSM，PID/加减速/插补）；配套教程 PDF 700+ 页 |

### 4. 横向对比结论（三方案）

1. **DengFOC**：最低成本（¥60–65 含 ESP32）、双路大电流（280W/12A 峰值）、例程最全（25 个）、配套项目最多（四足机器人/平衡车/倒立摆）。短板是 ESP32 主控中断抖动 5–20 µs（不如 STM32 硬实时），且功率适配 R>10Ω 云台电机（航模电机需换 1mΩ 采样电阻）。资源最丰富的是官网文档 + Gitee PDF + 25 例程 + 配套项目。
2. **火柴FOC / 硬创社 G431**：最 STM32G 原生（内置运放省去外部运放、三/单电阻采样可切换、CAN/霍尔/编码器接口齐全）、教学进阶（无感 FOC 龙伯格/滑模/扩展卡尔曼/高频注入算法学习）。价格 ¥109（淘宝成品）或物料 ¥30–50（自行复刻）。资源是 STM32CubeMX + FreeRTOS + 配套测试程序 + 硬创社版使用说明；另一版配 ST MC SDK/Motor Profiler/MotorControl Workbench。
3. **野火电机系列**：最教学友好（配套 PDF 教程 700+ 页、配套视频、150+ 例程、6 步/PID/位置环/速度环/双环控制全套教程）、全功能学习评估板（IO 全隔离，可作企业产品批量使用）。价格 ¥235 券后（主控板+驱动板组合）或 ¥256.2 起（BLDC 驱动板）。资源最丰富的是 doc.embedfire.com 全套教程 + B 站配套视频 + 论坛帖资料汇总。

### 5. 针对你课程选型建议（三方案）

| 课程定位 | 推荐组合 | 理由 |
|---|---|---|
| 入门教学、低成本 | DengFOC（¥60–65）+ 云台 BLDC | 含 ESP32、双路 FOC、25 例程、配套项目最全；注意功率适配云台电机（R>10Ω） |
| 教学进阶、STM32G 方向 | 火柴FOC G431 板（¥109）或硬创社 G431 板 | G431 内置运放、三/单电阻采样可切换、CAN/霍尔/编码器接口；无感 FOC 算法学习（龙伯格/滑模/卡尔曼/高频注入） |
| 全功能教学、工业级 | 野火电机系列（¥235 券后）+ 配套视频/PDF | 150+ 例程、6 步/PID/位置环/速度环/双环控制全套教程、IO 全隔离可作企业产品批量使用 |

一句话结论：做教学用电机驱动开发板，DengFOC（¥60–65）最低成本且例程/配套项目最全；火柴FOC G431（¥109）最 STM32G 原生且教学进阶算法学习；野火电机系列（¥235）最教学友好且全功能学习评估板。按你课程 STM32G 选型方向，推荐火柴FOC G431 板或硬创社 G431 板；极致低成本用 DengFOC；全功能教学用野火电机系列。