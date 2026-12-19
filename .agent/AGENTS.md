# AGENTS.md - 项目说明文件

## 项目名称
**Embodied AI Tutorial**（具身智能教程仓库）

## 项目定位
面向全球用户的开源具身智能课程体系，覆盖三大方向：
- **电子信息工程**：硬件与电机控制
- **机器人工程**：运动控制与 ROS
- **人工智能**：AI 算法

## 课程体系结构

### 基础课程（15门）
通用基础课程，包括数学、编程等跨方向共性知识。

### 核心课程（14门）
按三大方向分设：
- 电子信息工程 5 门：C语言 → 嵌入式系统（含中断/RTOS）→ 传感器技术 → FOC → 原理图与PCB设计
- 机器人工程 4 门：机器人学/运动学与动力学 → ROS → SLAM导航 → 机械臂控制
- 人工智能 5 门：数据分析 → 机器学习（含强化学习）→ 深度学习（含Transformer）→ 计算机视觉 → NLP

### 实践课程（4个产品）
1. FOC电机（STM32 + BLDC）
2. 桌面机器人（ESP32 + Python服务端 + 小程序）
3. 智能机械臂小车（下位机STM32 + 上位机RK3566/RK3576，ROS2，4麦克纳姆轮 + 6DOF机械臂 + 激光雷达 + 深度相机）
4. 人形陪伴机器人（1米本体 + 灵巧手，WBC/MPC + VLA）

## 硬件选型
- **核心课程**：STM32（主推）
- **实践课程**：ESP32（阶段2）、RK3566/RK3576（上位机）

## 软件栈
- FreeRTOS、ROS2、PyTorch/TensorFlow、KiCad/Altium Designer、OpenAI API、微信小程序

## 中英文双语
仓库提供中文和英文两套文档，面向全球用户。

## Agent Skills 目录结构
统一安装到 `.agent/` 目录下，便于模型启动时识别项目上下文。

当前已安装技能：
- `architecture-diagram-v2`（系统架构图助手）
- `ui-style-manager`（界面风格管理器 · 管理界面风格约束，后续生成界面时跟随约束）

## 界面风格约束（UI Style Manager）
后续生成任何界面内容时，跟随 `.agent/skills/ui-style-manager/SKILL.md` 约束：
- 主题配色约束（5种主题：slate/midnight/cyberpunk/aurora/terminal，用CSS变量引用）
- 下拉样式约束（跟随主题配色，用CSS变量引用）
- 字体规范约束（Noto Sans CJK SC / Segoe UI / monospace）
- 动画规范约束（reveal/card/pulse/pill动画，跟随主题配色）
- 中英文切换约束（data-zh/data-en + navigator.language系统判断）

默认配置：默认主题 slate（浅色科技风）、默认语言 zh（中文）、风格切换器右上角下拉 `<select>`、语言切换器右上角下拉 `<select>`、系统语言判断 navigator.language 自动判断中文/英文。

## Git 配置
- `.gitignore` 忽略 `.agent/` 和 `.claude/` 目录
- MIT License
- Public visibility