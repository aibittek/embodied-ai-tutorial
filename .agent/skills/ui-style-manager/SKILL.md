---
name: "ui-style-manager"
version: 1.0.0
display_name: "界面风格管理器"
display_name_en: UI Style Manager
description: 界面风格管理技能——管理界面风格约束（主题配色、下拉样式、字体规范、动画规范、中英文切换约束）。后续生成任何界面内容时，跟随这个约束，确保所有界面都跟随当前风格。当用户要求生成界面、网页、UI组件、可视化内容时使用。关键词：界面风格、主题配色、UI约束、风格管理器、界面模板、CSS变量、中英文切换。
description_zh: 管理界面风格约束：主题配色、下拉样式、字体规范、动画规范、中英文切换。后续生成界面内容时跟随这个约束，确保所有界面都跟随当前风格。
description_en: "Manage UI style constraints: theme colors, dropdown styling, font specs, animation specs, zh/en switching. All generated UI content follows this constraint."
agent_created: true
---

# 界面风格管理器（UI Style Manager）

管理界面风格约束，确保后续生成的任何界面内容都跟随当前界面风格。

## 何时使用

- 用户要求生成界面、网页、UI组件、可视化内容
- 需要统一界面风格（主题配色、下拉样式、字体、动画）
- 需要中英文切换约束
- 后续界面生成需要跟随当前风格约束

## 第一步：确认当前界面风格约束

先确认三个要素：**当前主题（默认风格）→ 语言默认（中文/英文）→ 风格切换约束**。

| 约束要素 | 当前默认值 | 切换选项 |
|---|---|---|
| 主题配色 | slate（浅色科技风） | midnight / cyberpunk / aurora / terminal |
| 语言默认 | zh（中文） | en（English） |
| 风格切换器 | 右上角下拉 `<select>` | 5种主题可选 |
| 语言切换器 | 右上角下拉 `<select>` | zh/en 可选 |

## 第二步：CSS 变量约束（跟随主题）

所有界面内容必须用 CSS 变量跟随当前主题配色，不要硬编码固定颜色：

- `--bg-base` / `--bg-card` / `--bg-soft` / `--bg-tint`（背景配色）
- `--border` / `--border-hover`（边框配色）
- `--accent-blue` / `--accent-cyan` / `--accent-teal` / `--accent-indigo` / `--accent-amber` / `--accent-rose` / `--accent-violet`（强调色）
- `--text-primary` / `--text-body` / `--text-secondary` / `--text-muted`（文字配色）
- `--shadow-glow`（阴影效果）

所有界面元素（卡片、下拉、按钮、标签、pill）都用 `var()` 引用这些变量，跟随当前主题自动切换配色。

## 第三步：下拉样式约束（跟随主题）

下拉切换器必须跟随当前主题配色：

```css
.select{background:var(--bg-card);border:1px solid var(--border);color:var(--text-primary)}
.select:hover{border-color:var(--accent-blue)}
.select:focus{border-color:var(--accent-blue)}
/* 下拉箭头跟随主题 */
.select::after{content:"▾";font-size:10px;color:var(--text-secondary);margin-left:4px}
/* 弹出的下拉选项跟随主题配色 */
select option{background:var(--bg-card);color:var(--text-primary);border:1px solid var(--border)}
select option:checked{background:var(--bg-tint);color:var(--accent-blue)}
```

下拉箭头用 `▾` 字符，颜色用 `var(--text-secondary`，跟随主题文字颜色。

## 第四步：中英文切换约束（跟随系统）

所有文本节点必须带 `data-zh` / `data-en` 属性，用 JS 替换：

```javascript
var nodes=document.querySelectorAll('[data-zh],[data-en]');
nodes.forEach(function(node){
  var key=lang==='zh'?'zh':'en';
  var attr=node.getAttribute('data-'+key);
  if(attr){node.textContent=attr;}
});
```

根据系统语言自动判断：`navigator.language` 如果是英文系统则自动切到英文，中文系统则保持默认中文。

## 第五步：动画约束（跟随主题）

动画效果必须跟随主题配色：

- `.reveal` 滚动显现动画（opacity/transform）
- `.card::before` 渐变条动画（transform scaleX）
- `.logo .dot` 脉冲动画（opacity）
- `.pill:hover` 上浮动画（translateY）

所有动画颜色用 `var()` 引用，跟随当前主题自动切换。

## 输出模板

```markdown
## 界面风格约束
当前主题 [slate/midnight/cyberpunk/aurora/terminal] · 语言默认 [zh/en] · 风格切换器 [下拉]

## CSS 变量约束
[列出当前主题的 CSS 变量配色]

## 下拉样式约束
[列出下拉样式跟随主题的 CSS]

## 中英文切换约束
[列出 data-zh / data-en 约束]

## 动画约束
[列出动画跟随主题的 CSS]
```

## 约束

- 所有界面内容必须用 CSS 变量跟随当前主题，不要硬编码固定颜色。
- 下拉样式必须跟随主题配色（背景/文字/边框/强调色全部换）。
- 文本节点必须带 `data-zh` / `data-en`，用 JS 替换。
- 根据系统语言自动判断中文/英文（`navigator.language`）。
- 动画效果必须跟随主题配色，用 `var()` 引用。
- 后续生成界面时，先确认当前风格约束，再跟随约束生成界面内容。