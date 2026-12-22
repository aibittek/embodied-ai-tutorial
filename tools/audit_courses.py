# -*- coding: utf-8 -*-
"""全量课程自动评审（领域勘误 + 绝对化表述 + 术语首现无解释 + 结构完整性 + 可读性）。

用法：
  python tools/audit_courses.py                 # 全量，写 docs/reviews/auto/
  python tools/audit_courses.py --course c-lang # 单课程
输出：
  docs/reviews/auto/_index.md          总表（课 × 章 × 指标 × 标记数）
  docs/reviews/auto/<course>.md        课程明细（每章问题清单，定位到句）
  docs/reviews/auto/audit.json         原始结果（供后续修复脚本使用）
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "tools" / "content"
WEB = ROOT / "web" / "courses"
OUT = ROOT / "docs" / "reviews" / "auto"

COURSE_ORDER = ["ai-math", "python", "robotics", "electronics", "c-lang", "cpp",
                "embedded", "motor", "ros2", "nav", "robot-control",
                "ml-dl", "cv", "rl", "nlp", "edge-ai"]

# ---------------- 规则库：领域勘误（参考 domain-expert-reviewer/references/errata.md） ----------------
# (id, regex, 严重度, 说明, 建议)
ERRATA = [
    ("E01", r"电压(会)?推动电流|电压推动电流", "major", "把电压与电流写成单向因果（缺电阻/断路条件）",
     "改为：两点间电位差在导体中建立电场驱动电荷定向移动形成电流，电流大小还取决于电阻（欧姆定律）。"),
    ("E02", r"电容(两端)?电压(可以|能)突变|电感(中的)?电流(可以|能)突变", "blocking", "电容电压/电感电流突变关系说反",
     "电容电压不能突变（否则电流无穷大）；电感电流不能突变（否则电压无穷大）。"),
    ("E03", r"导通(之?后|后)?两端(电压)?(恒定|恒为|固定|永远)?\s*0\.7\s*V|永远\s*0\.7\s*V", "minor", "把典型正向压降当恒值",
     "硅管正向导通压降约 0.6–0.7V，随电流与温度略有变化；0.7V 是工程近似。"),
    ("E04", r"去抖.{0,6}(1\s*[uμ]s|微秒)|(1\s*[uμ]s|微秒).{0,6}去抖", "major", "按键去抖时间量级错",
     "机械按键抖动通常 5–20ms，软件去抖一般等 10–20ms 再确认。"),
    ("E05", r"MOS(管|FET)?\s*是\s*电流控制|三极管\s*是\s*电压控制", "blocking", "器件控制类型说反",
     "MOSFET 是电压控制器件（栅极几乎不取稳态电流）；BJT 是电流控制器件。"),
    ("E06", r"开漏.{0,8}(能|可以|会)?输出高电平", "major", "开漏输出不能主动输出高电平",
     "开漏只能主动拉低，高电平靠外部上拉电阻；I2C 必须开漏 + 上拉。"),
    ("E07", r"volatile.{0,10}(保证|确保).{0,6}原子", "blocking", "volatile 不保证原子性",
     "volatile 只保证每次都真实访问内存（防优化），不保证原子性；多字节共享数据需临界区/原子操作。"),
    ("E08", r"有符号(整数)?溢出.{0,8}(就是|等于|按|会)?\s*(回绕|翻转)", "major", "C 中有符号溢出是未定义行为",
     "有符号整数溢出在 C/C++ 中是未定义行为；只有无符号整数按 2^N 回绕。"),
    ("E09", r"越界.{0,6}(一定|必然|肯定).{0,4}(报错|崩溃|崩)|越界.{0,4}(会|就)(报错|崩溃)", "major", "C 不检查越界，行为未定义",
     "C 不检查数组越界，行为未定义：可能悄悄改掉相邻变量，也可能崩溃。"),
    ("E10", r"free.{0,8}(会|将|把).{0,8}内存.{0,4}(清零|清空)", "minor", "free 不清零内存",
     "free 只归还使用权，不清零；悬空指针再用是未定义行为。"),
    ("E11", r"sizeof\s*\(\s*(ptr|p|指针)\s*\)|sizeof.{0,6}得到数组长度", "minor", "sizeof(ptr) 是指针大小",
     "sizeof(数组名) 才得总字节数；数组传参后退化为指针，sizeof(ptr) 是指针大小。"),
    ("E12", r"梯度\s*(就)?是\s*(斜率|切线)", "major", "梯度是向量（最速上升方向），不是斜率",
     "一元导数 = 切线斜率；梯度是向量，指向最速上升方向，长度是最大方向导数。"),
    ("E13", r"互斥.{0,8}(一定|必然)?(相互)?独立", "major", "互斥事件通常不独立",
     "互斥（不能同时发生）通常意味着不独立；独立是 P(A∩B)=P(A)P(B)。"),
    ("E14", r"方差(可以|能)直接?相加|方差可加", "minor", "方差可加需不相关条件",
     "Var(X+Y)=Var(X)+Var(Y)+2Cov(X,Y)；仅当不相关时才等于两者之和。"),
    ("E15", r"逻辑回归\s*是\s*回归|逻辑回归是回归算法", "minor", "名称坑需主动解释",
     "逻辑回归名字叫回归，实际是分类模型：线性打分经 sigmoid 得概率，用交叉熵训练。"),
    ("E16", r"训练集.{0,8}(准确率|精度).{0,6}(100%|很高).{0,8}(说明|就是).{0,6}(好|很棒|学会)", "minor", "训练集表现不代表泛化",
     "训练集好只说明拟合了训练数据，要看验证/测试集与泛化差距。"),
    ("E17", r"softmax.{0,10}(就|直接)?(是|当).{0,4}(真实)?概率.{0,6}(置信|可信)", "minor", "softmax 输出未必校准",
     "softmax 输出是归一化分数，不一定校准；当置信度用需温度缩放/校准。"),
    ("E18", r"卷积(层)?(的)?参数(量)?(会)?(随|跟着).{0,6}(图像|输入).{0,6}(变大|增大|变多)", "major", "卷积权重共享，参数量与图像尺寸无关",
     "卷积核权重共享，参数量只与核大小、输入/输出通道数有关。"),
    ("E19", r"ReLU.{0,6}(不会|绝不会)(有)?梯度消失|ReLU\s*不会梯度消失", "minor", "ReLU 负区梯度为 0",
     "ReLU 正区导数恒 1 缓解梯度消失，但负区导数为 0（可能死神经元）。"),
    ("E20", r"Dropout.{0,8}(推理|测试)(时)?也|Dropout.{0,6}训练(和|与)推理(一样|相同)", "major", "Dropout 只在训练时生效",
     "Dropout 只在训练时随机关闭神经元；推理时不丢（或做缩放）。"),
    ("E21", r"折扣因子.{0,6}(越大|越高).{0,4}(越短视|短视)|γ.{0,4}(越大|越高).{0,4}短视", "major", "折扣因子方向说反",
     "γ 越接近 1 越重视长期回报；γ=0 只看即时奖励。"),
    ("E22", r"PPO.{0,10}(保证|确保).{0,6}单调", "minor", "PPO 不是单调改进保证",
     "PPO 用裁剪目标近似限制每次更新幅度，实践稳定，但不是单调改进保证。"),
    ("E23", r"INT8.{0,8}(几乎)?(不|无|没有)(掉|损失)精度|量化.{0,6}几乎无损", "minor", "量化精度损失有条件的",
     "INT8 在多数视觉/语言模型上精度损失小，但取决于模型、校准数据与算子；敏感层需 FP16/混合精度。"),
    ("E24", r"剪枝.{0,10}(参数|模型).{0,6}(减少|少).{0,6}(速度|快).{0,4}(提升|快)?\s*\d+\s*倍", "minor", "参数减少 ≠ 推理加速",
     "参数减少与加速不是一回事，非结构化稀疏在通用硬件未必加速，需实测延迟。"),
    ("E25", r"旋转矩阵.{0,6}(一定|必然)?(是)?对称", "major", "旋转矩阵正交 det=1，不一定对称",
     "旋转矩阵正交且 det=1，R⁻¹=Rᵀ；只有 0°/180° 等特例才对称。"),
    ("E26", r"万向节锁.{0,10}(矩阵)?(不可逆|奇异矩阵)", "major", "万向节锁是参数化退化，不是矩阵不可逆",
     "万向节锁是欧拉角参数化在某姿态退化（丢一个自由度），旋转本身仍可逆。"),
    ("E27", r"雅可比(矩阵)?(是|为)\s*常(数|量)(矩阵)?", "major", "J(q) 是位形 q 的函数",
     "J(q) 随位形变化；方阵 J 在奇异位形处 det J=0。"),
    ("E28", r"奇异(位形)?.{0,6}(机器人)?(就)?(卡死|动不了|完全不能动)", "major", "奇异≠完全不能动",
     "奇异位形处失去若干可独立控制方向/逆解病态，并非全部不能动。"),
    ("E29", r"逆运动学.{0,8}(只有|仅有)一(个|组)解|逆解.{0,4}唯一", "minor", "逆解可能多解/无解/无穷多解",
     "逆运动学可能多解或无解（不可达）；冗余机械臂有无穷多解。"),
    ("E30", r"PID.{0,10}积分.{0,6}(越大|越大越好).{0,6}(越快|越好)", "minor", "积分增益过大引起超调/饱和",
     "积分增益过大引起超调与积分饱和；需配合限幅/抗积分饱和整定。"),
    ("E31", r"卡尔曼滤波.{0,10}(消除|去掉|滤掉).{0,6}(所有)?噪声", "minor", "KF 不能消除噪声",
     "KF 在模型与噪声统计假设成立时为最小均方误差估计，不消除噪声；模型误差/非线性会致发散。"),
    ("E32", r"ROS\s*2?.{0,6}是.{0,4}实时操作系统|ROS2\s*是\s*(一个)?操作系统", "blocking", "ROS2 是中间件，不是操作系统",
     "ROS2 是中间件/通信框架，运行在 Linux/RTOS 之上，默认回调不是硬实时。"),
    ("E33", r"看门狗.{0,8}(能|可以)(防止|解决|避免)(所有|一切)", "minor", "看门狗能力有限",
     "看门狗在主循环卡死且未按时喂狗时复位；中断喂狗/被关闭则失效。"),
    ("E34", r"减速比.{0,8}只(影响|改变)转速|减速比只影响转速", "minor", "减速比同时影响转矩/惯量折算",
     "输出转速=电机转速/N，输出转矩≈N×电机转矩×效率，负载惯量折算要除以 N²。"),
    ("E35", r"具身智能.{0,6}(就是|等于|即)\s*.{0,8}(大模型|LLM).{0,4}[+＋加].{0,6}机器人", "major", "口号替代机制",
     "具身智能强调有身体（或处于物理/仿真环境）的智能体在感知—动作闭环中学习与决策；大模型只是可能的模块。"),
    ("E36", r"端到端.{0,10}(就)?不需要.{0,4}(运动学|动力学)|端到端.{0,10}后.{0,4}不需要.{0,4}运动学", "major", "底层控制与运动学仍是接口与安全保障",
     "端到端策略常输出末端位姿/关节目标，底层仍需逆运动学/轨迹跟踪与底层控制器。"),
    ("E37", r"仿真(里|中)?(训|训练)(练)?好.{0,8}真机.{0,4}(直接)?(就)?(能)?用", "major", "sim2real 有 gap",
     "sim2real 受物理参数、传感噪声、执行器延迟、接触/柔性影响，需域随机化、系统辨识与真机微调并实机评测。"),
    ("E38", r"世界模型.{0,10}(能|可以)(替代|代替).{0,6}真实", "major", "世界模型 rollout 误差累积",
     "学习到的世界模型误差随步数累积、分布漂移，只能辅助训练/规划，不能替代真实闭环验证。"),
]

# 绝对化 / 反教学模式信号词（只做提示，不自动判错）
ABSOLUTE = ["一定", "永远", "从不", "绝对不会", "绝对", "万能", "所有都", "完全不会", "必然"]
TEACH_ANTI = ["显然", "易知", "不难看出", "众所周知", "大家都知道", "很容易得到", "易得"]

# 术语表（用于检查"首现是否带解释线索"）
TERMS = [
    "电位差", "欧姆定律", "基尔霍夫", "阻抗", "容抗", "感抗", "去耦", "续流", "死区",
    "推挽", "开漏", "上拉", "下拉", "施密特", "PWM", "ADC", "DAC", "UART", "I2C", "SPI",
    "CAN", "RS485", "DMA", "中断", "寄存器", "看门狗", "RTOS", "任务栈", "互斥量", "信号量",
    "优先级反转", "链接脚本", "启动代码", "HAL", "FOC", "Clarke", "Park", "反电动势",
    "编码器", "减速比", "堵转", "闭环", "开环", "PID", "级联", "状态估计", "卡尔曼", "EKF",
    "互补滤波", "IMU", "里程计", "SLAM", "回环", "代价地图", "A*", "Dijkstra", "DWA", "MPC",
    "齐次变换", "旋转矩阵", "欧拉角", "四元数", "万向节锁", "DH", "正运动学", "逆运动学",
    "雅可比", "奇异", "动力学", "惯量", "雅可比矩阵", "轨迹规划", "插值", "样条",
    "伴随矩阵", "内积", "范数", "正交", "特征值", "特征向量", "SVD", "PCA", "梯度",
    "偏导", "链式法则", "凸函数", "泰勒展开", "条件概率", "贝叶斯", "期望", "方差",
    "最大似然", "熵", "交叉熵", "KL 散度", "softmax", "sigmoid", "反向传播", "计算图",
    "过拟合", "欠拟合", "正则化", "Dropout", "BatchNorm", "梯度消失", "学习率", "epoch",
    "卷积", "感受野", "池化", "mAP", "IoU", "NMS", "token", "embedding", "注意力", "Transformer",
    "位置编码", "MDP", "Q-learning", "策略梯度", "PPO", "Actor-Critic", "on-policy", "奖励",
    "quantization", "量化", "剪枝", "蒸馏", "KV cache", "ONNX", "算子融合",
    "VLA", "模仿学习", "行为克隆", "遥操作", "sim2real", "域随机化", "世界模型", "动作分块",
]

CUE = re.compile(r"(就是|叫做|叫作|称为|指的是|意思是|表示|定义为|即|——|：|:|相当于|可以理解)")


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    return re.sub(r"\s+", " ", s)


def json_text(ch, skip_keys=()):
    """章节中文文本（用于规则扫描）。skip_keys 可跳过如 app（延伸应用段允许引用后续课程术语）。"""
    parts = []

    def walk(x, key=None):
        if isinstance(x, dict):
            for k, v in x.items():
                walk(v, k)
        elif isinstance(x, list):
            for v in x:
                walk(v, key)
        elif isinstance(x, str):
            if key not in skip_keys:
                parts.append(x)

    walk(ch)
    return "\n".join(strip_tags(p) for p in parts)


def html_text(path):
    s = path.read_text(encoding="utf-8")
    m = re.search(r"<main[^>]*>(.*?)</main>", s, re.S)
    body = m.group(1) if m else s
    body = re.sub(r"<script\b.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<svg\b.*?</svg>", " ", body, flags=re.S)
    body = re.sub(r"<(style)\b.*?</\1>", " ", body, flags=re.S)
    return strip_tags(body)


def sentence_split(text):
    return [x.strip() for x in re.split(r"[。！？!?\n]", text) if x.strip()]


def audit_text(text, src_label):
    issues = []
    for rid, rx, sev, why, fix in ERRATA:
        for m in re.finditer(rx, text):
            ctx = text[max(0, m.start() - 24): m.end() + 24]
            issues.append({"rule": rid, "sev": sev, "why": why, "fix": fix,
                           "match": m.group(0), "ctx": ctx, "src": src_label})
    for w in TEACH_ANTI:
        for m in re.finditer(w, text):
            ctx = text[max(0, m.start() - 18): m.end() + 18]
            issues.append({"rule": "L-anti", "sev": "minor", "why": "反教学套话（%s）" % w,
                           "fix": "删掉或改成具体解释", "match": w, "ctx": ctx, "src": src_label})
    return issues


def first_use_check(text):
    """术语首次出现是否带解释线索（同章内前后 60 字内有 是/叫/即/：/—— 等）。"""
    out = []
    for t in TERMS:
        i = text.find(t)
        if i < 0:
            continue
        win = text[max(0, i - 14): i + len(t) + 60]
        ctx = text[max(0, i - 24): i + len(t) + 40]
        if CUE.search(win):
            continue
        # 延伸/预告类提及（后续课程、以后会学）不算"本章首现无解释"
        if re.search(r"(第\s*\d+\s*章|后面|后续|以后|将来|延伸|会学|将学|应用|用在哪|支撑)", ctx):
            continue
        out.append({"term": t, "ctx": ctx})
    return out


def metrics(text):
    sents = sentence_split(text)
    paras = [p for p in re.split(r"\n", text) if p.strip()]
    return {
        "chars": len(re.sub(r"\s+", "", text)),
        "sents": len(sents),
        "avg_sent": round(sum(len(x) for x in sents) / max(1, len(sents)), 1),
        "long_sent": sum(1 for x in sents if len(x) > 60),
        "paras": len(paras),
        "maxp": max([len(p) for p in paras] or [0]),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--course", default="")
    a = ap.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    all_issues = []

    for jf in sorted(CONTENT.glob("*.json")):
        d = json.loads(jf.read_text(encoding="utf-8"))
        c = d["course"]
        slug = c["slug"]
        if a.course and slug != a.course:
            continue
        # 手写页（不在 json 的 01–04 等）也进审计
        chapters = []
        json_nos = set()
        for ch in sorted(d["chapters"], key=lambda x: x["no"]):
            json_nos.add(ch["no"])
            chapters.append({"no": ch["no"], "slug": ch["slug"], "t": ch.get("t", ""), "type": "engine",
                             "text": json_text(ch), "body": json_text(ch, skip_keys=("app",)), "ch": ch})
        cdir = WEB / c["dir"] / slug
        if cdir.exists():
            for hp in sorted(cdir.glob("*.html")):
                no = hp.name[:2]
                if no in json_nos:
                    continue
                chapters.append({"no": no, "slug": hp.stem[3:], "t": "", "type": "hand",
                                 "text": html_text(hp), "body": html_text(hp), "ch": None})
        chapters.sort(key=lambda x: x["no"])

        for ch in chapters:
            text = ch["text"]
            issues = audit_text(text, ch["no"])
            fu = first_use_check(ch.get("body", text))
            m = metrics(text)

            # 结构完整性（引擎页按 JSON 字段；手写页只能粗测）
            missing = []
            if ch["type"] == "engine":
                cj = ch["ch"]
                if not cj.get("fig"):
                    missing.append("无图")
                if len(cj.get("quiz") or []) < 2:
                    missing.append("自测<1题")
                if not cj.get("pit"):
                    missing.append("无误区")
                if not cj.get("app"):
                    missing.append("无应用/后续挂钩")
                if not cj.get("why"):
                    missing.append("无先导/why")
                if not cj.get("steps"):
                    missing.append("无步骤")
            else:
                if "<figure" not in (cdir / ("%s-%s.html" % (ch["no"], ch["slug"]))).read_text(encoding="utf-8"):
                    missing.append("无图")
                _h = (cdir / ("%s-%s.html" % (ch["no"], ch["slug"]))).read_text(encoding="utf-8")
                if not any(k in _h for k in ("data-q", 'class="pn"', "<details")):
                    missing.append("无自测")

            abs_hits = sum(text.count(w) for w in ABSOLUTE)
            row = {
                "course": slug, "name": c["name"], "dir": c["dir"], "no": ch["no"], "slug": ch["slug"],
                "type": ch["type"], "title": ch["t"] or ch["slug"], **m,
                "errata": sum(1 for i in issues if i["rule"].startswith("E")),
                "blocking": sum(1 for i in issues if i["sev"] == "blocking"),
                "major": sum(1 for i in issues if i["sev"] == "major"),
                "minor": sum(1 for i in issues if i["sev"] == "minor"),
                "anti": sum(1 for i in issues if i["rule"] == "L-anti"),
                "firstuse": len(fu), "abs": abs_hits, "missing": ",".join(missing) or "-",
            }
            rows.append(row)
            all_issues.append({"course": slug, "no": ch["no"], "slug": ch["slug"], "issues": issues,
                               "firstuse": fu, "missing": missing, "text_len": len(text)})

    # 输出 JSON
    (OUT / "audit.json").write_text(json.dumps({"rows": rows, "issues": all_issues}, ensure_ascii=False, indent=1),
                                    encoding="utf-8")
    # CSV
    with (OUT / "chapters.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    # 按课程写 markdown
    for slug in COURSE_ORDER:
        crs = [r for r in rows if r["course"] == slug]
        if not crs:
            continue
        iss = [x for x in all_issues if x["course"] == slug]
        lines = ["# 自动评审明细：%s（%s）" % (crs[0]["name"], slug), "",
                 "| 章 | 标题 | 类型 | 字数 | 句均长 | 长句>60 | 勘误 | 阻断 | 主要 | 轻微 | 套话 | 术语首现 | 缺失 |",
                 "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in crs:
            lines.append("| %s | %s | %s | %d | %.1f | %d | %d | %d | %d | %d | %d | %d | %s |" % (
                r["no"], r["title"][:26], r["type"], r["chars"], r["avg_sent"], r["long_sent"],
                r["errata"], r["blocking"], r["major"], r["minor"], r["anti"], r["firstuse"], r["missing"]))
        lines.append("")
        lines.append("## 逐章发现")
        for x, r in zip(iss, crs):
            if not (x["issues"] or x["firstuse"] or x["missing"]):
                continue
            lines.append("### CH-%s %s" % (x["no"], r["title"]))
            for i in x["issues"]:
                lines.append("- `[%s/%s]` …%s… → %s。建议：%s" % (i["rule"], i["sev"], i["ctx"], i["why"], i["fix"]))
            for fu in x["firstuse"]:
                lines.append("- `[术语首现]` 「%s」附近无解释线索：…%s…" % (fu["term"], fu["ctx"]))
            if x["missing"]:
                lines.append("- `[结构]` 缺失：%s" % "、".join(x["missing"]))
            lines.append("")
        (OUT / ("%s.md" % slug)).write_text("\n".join(lines), encoding="utf-8")

    # 总表
    lines = ["# 全量自动评审总表（%d 章）" % len(rows), "",
             "| 课程 | 章数 | 平均字数 | 勘误 | 阻断 | 主要 | 轻微 | 套话 | 术语首现 | 缺失项 | 有问题章节 |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for slug in COURSE_ORDER:
        crs = [r for r in rows if r["course"] == slug]
        if not crs:
            continue
        n = len(crs)
        bad = sum(1 for r in crs if (r["errata"] or r["missing"] != "-" or r["anti"] or r["firstuse"]))
        lines.append("| %s | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d |" % (
            slug, n, sum(r["chars"] for r in crs) // n,
            sum(r["errata"] for r in crs), sum(r["blocking"] for r in crs), sum(r["major"] for r in crs),
            sum(r["minor"] for r in crs), sum(r["anti"] for r in crs),
            sum(r["firstuse"] for r in crs), sum(1 for r in crs if r["missing"] != "-"), bad))
    lines.append("")
    lines.append("合计：%d 章；勘误命中 %d；阻断 %d；主要 %d；轻微 %d；套话 %d；术语首现无解释 %d；结构缺失章 %d。" % (
        len(rows), sum(r["errata"] for r in rows), sum(r["blocking"] for r in rows),
        sum(r["major"] for r in rows), sum(r["minor"] for r in rows), sum(r["anti"] for r in rows),
        sum(r["firstuse"] for r in rows), sum(1 for r in rows if r["missing"] != "-")))
    (OUT / "_index.md").write_text("\n".join(lines), encoding="utf-8")

    # 控制台摘要
    print("chapters:", len(rows))
    print("errata:", sum(r["errata"] for r in rows), "blocking:", sum(r["blocking"] for r in rows),
          "major:", sum(r["major"] for r in rows), "minor:", sum(r["minor"] for r in rows))
    print("anti:", sum(r["anti"] for r in rows), "firstuse:", sum(r["firstuse"] for r in rows),
          "missing-chapters:", sum(1 for r in rows if r["missing"] != "-"))
    top = sorted([x for x in all_issues if x["issues"]], key=lambda x: -len(x["issues"]))[:20]
    for x in top:
        print("  %s/%s: %s" % (x["course"], x["no"], "; ".join("%s(%s)" % (i["rule"], i["match"][:14]) for i in x["issues"][:5])))


if __name__ == "__main__":
    main()
