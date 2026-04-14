---
name: xhs-image-generator
description: 使用 HTML + Playwright 生成小红书卡片图片（3:4比例 1080x1440px）。包含完整 HTML 模板、CSS 字号规范、渲染脚本和工作流。
---

# 小红书图片生成 Skill

使用 HTML + Playwright 生成小红书卡片图片的完整工作流。

## 这个 Skill 适合谁

适合想批量生成小红书图文卡片的人，尤其是：
- 想用 HTML 精准控制排版的人
- 想稳定输出 1080×1440 小红书卡片的人
- 想把多张卡片统一风格渲染成 PNG 图片的人

---

## 目录约定（建议）

建议把你的卡片 HTML、渲染脚本、输出目录都放在 **当前 skill 目录** 或其子目录下统一管理。

例如：

```text
xhs-image-generator/
├── SKILL.md
├── cards/
│   ├── my-cards.html
│   └── another-cards.html
├── output/
│   ├── my-cards_1.png
│   └── my-cards_2.png
└── render.py
```

### 推荐规则
- 你的 **HTML 文件**：放到 `cards/` 目录
- 渲染输出的 **PNG 图片**：输出到 `output/` 目录
- `render.py`：放在 skill 根目录，方便统一调用

这样别人拿到 skill 后，不需要照抄你的个人 workspace 绝对路径，也更容易直接运行。

---

## 设计规范

- **画布比例**: 3:4（1080×1440px）
- **字体**: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif
- **卡片样式**: 白色圆角卡片（border-radius: 24px），padding 60px 55px
- **顶部布局**: flex: 1，justify-content: flex-start，内容从顶部往下排
- **底部标签**: 固定在底部，font-size 24px
- **渐变背景**: 可选粉色（#f093fb → #f5576c）或紫色（#667eea → #764ba2）

## CSS 字号规范（2026-03-19 确认版）

```css
.emoji         { font-size: 150px; margin-bottom: 14px; }
.title         { font-size: 90px; font-weight: 900; color: #1a1a1a; line-height: 1.1; margin-bottom: 12px; }
.subtitle      { font-size: 38px; color: #666; margin-bottom: 28px; }
h1             { font-size: 52px; color: #333; margin: 18px 0 14px; border-left: 9px solid #667eea; padding-left: 20px; }
p              { font-size: 36px; line-height: 1.6; color: #555; margin-bottom: 12px; }
.price-table   { background: #f8f9fa; border-radius: 20px; padding: 26px; margin: 14px 0; }
.price-row     { font-size: 34px; }
.price-tag     { padding: 7px 16px; border-radius: 10px; }
.price-num     { font-size: 42px; font-weight: 800; color: #667eea; }
.drawback      { padding: 20px; border-radius: 18px; margin: 14px 0; border-left: 8px solid #ff4757; }
.drawback-title { font-size: 38px; color: #ff4757; font-weight: 800; }
.drawback-text { font-size: 32px; }
.benefit       { padding: 18px; border-radius: 18px; margin: 12px 0; border-left: 8px solid #22c55e; }
.benefit-text  { font-size: 34px; }
.benefit-check { font-size: 36px; }
.step-block    { padding: 24px; border-radius: 18px; margin: 14px 0; }
.step-title    { font-size: 34px; }
.step-text     { font-size: 32px; }
code           { font-size: 28px; padding: 14px 18px; border-radius: 12px; }
.config-block  { padding: 24px; border-radius: 18px; margin: 14px 0; }
.config-title  { font-size: 32px; }
.config-text   { font-size: 30px; }
.warn          { padding: 16px; border-radius: 14px; margin: 14px 0; }
.warn-text     { font-size: 32px; }
.bottom span   { font-size: 24px; color: #aaa; }
```

## 关键 CSS 原则

- `.card` 用 `min-height: 1440px`（不是固定 height），内容撑多高卡片就多高
- `.card` 用 `justify-content: space-between`，内容自动贴顶、标签自动贴底
- `.top` 用 `flex: 1` 让内容区占满剩余空间

---

## 完整 HTML 模板

> 建议把下面模板保存到 `cards/my-cards.html`

```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; padding: 20px; display: flex; flex-direction: column; gap: 20px; align-items: center; }
    .card { width: 1080px; min-height: 1440px; background: white; border-radius: 24px; box-shadow: 0 15px 50px rgba(0,0,0,0.25); padding: 60px 55px; display: flex; flex-direction: column; justify-content: space-between; }
    .top { flex: 1; display: flex; flex-direction: column; justify-content: flex-start; }
    .bottom { flex-shrink: 0; }
    .emoji { font-size: 150px; margin-bottom: 14px; }
    .title { font-size: 90px; font-weight: 900; color: #1a1a1a; line-height: 1.1; margin-bottom: 12px; }
    .subtitle { font-size: 38px; color: #666; margin-bottom: 28px; }
    h1 { font-size: 52px; color: #333; margin: 18px 0 14px; border-left: 9px solid #667eea; padding-left: 20px; }
    p { font-size: 36px; line-height: 1.6; color: #555; margin-bottom: 12px; }
    .price-table { background: #f8f9fa; border-radius: 20px; padding: 26px; margin: 14px 0; }
    .price-row { display: flex; align-items: center; padding: 16px 0; border-bottom: 1px solid #eee; font-size: 34px; color: #555; }
    .price-row:last-child { border-bottom: none; }
    .price-tag { background: linear-gradient(135deg, #667eea, #764ba2); color: white; padding: 7px 16px; border-radius: 10px; font-weight: 700; margin-right: 14px; }
    .price-num { font-weight: 800; color: #667eea; font-size: 42px; margin-right: 10px; }
    .drawback { background: #fff5f5; padding: 20px; border-radius: 18px; margin: 14px 0; border-left: 8px solid #ff4757; }
    .drawback-title { color: #ff4757; font-weight: 800; font-size: 38px; margin-bottom: 8px; }
    .drawback-text { font-size: 32px; color: #555; margin: 0; }
    .benefit { background: #f0fdf4; padding: 18px; border-radius: 18px; margin: 12px 0; border-left: 8px solid #22c55e; }
    .benefit-text { font-size: 34px; color: #555; margin: 0; }
    .benefit-check { color: #22c55e; font-weight: 700; font-size: 36px; margin-right: 12px; }
    .step-block { background: #f8f9fa; padding: 24px; border-radius: 18px; margin: 14px 0; }
    .step-title { font-size: 34px; font-weight: 700; color: #333; margin-bottom: 12px; }
    .step-text { font-size: 32px; color: #555; margin: 8px 0; }
    code { background: #2d2d2d; color: #a8e6cf; padding: 14px 18px; border-radius: 12px; font-size: 28px; font-family: 'Consolas', monospace; display: block; margin: 10px 0; word-break: break-all; }
    .config-block { background: #1a1a2e; padding: 24px; border-radius: 18px; margin: 14px 0; }
    .config-title { color: #667eea; font-weight: 700; font-size: 32px; margin-bottom: 12px; }
    .config-text { color: #a8e6cf; font-size: 30px; margin: 5px 0; font-family: 'Consolas', monospace; }
    .config-key { color: #f5576c; }
    .config-val { color: #a8e6cf; }
    .warn { background: #fffbeb; border: 2px solid #f59e0b; border-radius: 14px; padding: 16px; margin: 14px 0; }
    .warn-text { color: #92400e; font-size: 32px; margin: 0; }
    .bottom { display: flex; align-items: center; gap: 10px; }
    .bottom span { font-size: 24px; color: #aaa; }
  </style>
</head>
<body>

<!-- 第1张：封面 -->
<div class="card">
  <div class="top">
    <div class="emoji">🤖</div>
    <div class="title">标题内容</div>
    <div class="subtitle">副标题内容</div>
    <h1>章节标题</h1>
    <p>正文内容...</p>
  </div>
  <div class="bottom"><span>#标签1 #标签2</span></div>
</div>

<!-- 第2张：第二张卡片 -->
<div class="card">
  <div class="top">
    <div class="emoji">💰</div>
    <div class="title">第二张标题</div>
    <p>第二张正文...</p>
  </div>
  <div class="bottom"><span>#标签</span></div>
</div>

<!-- 继续添加更多卡片 -->

</body>
</html>
```

---

## Playwright 渲染脚本模板

> 建议保存为 skill 根目录下的 `render.py`

```python
from pathlib import Path
from playwright.sync_api import sync_playwright


def render_all_cards(html_file, output_dir, output_prefix=None, viewport_height=1440):
    """渲染 HTML 中的所有卡片为图片

    Args:
        html_file: HTML 文件路径，例如 cards/my-cards.html
        output_dir: 输出目录，例如 output/
        output_prefix: 输出文件前缀，不填则默认取 HTML 文件名
        viewport_height: 默认 1440，内容很多时可改为 2600
    """
    html_path = Path(html_file).resolve()
    out_dir = Path(output_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    if output_prefix is None:
        output_prefix = html_path.stem

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": viewport_height})

        html_content = html_path.read_text(encoding="utf-8")
        page.set_content(html_content, wait_until="networkidle")

        cards = page.query_selector_all('.card')
        print(f"Found {len(cards)} cards")

        for i, card in enumerate(cards, start=1):
            card.scroll_into_view_if_needed()
            output = out_dir / f"{output_prefix}_{i}.png"
            card.screenshot(path=str(output))
            print(f"Saved {output}")

        browser.close()


if __name__ == "__main__":
    render_all_cards(
        html_file="cards/my-cards.html",
        output_dir="output",
        output_prefix="my-cards"
    )
```

### 高度自适应（内容过多时）

如果某张卡片内容过多，可以把 `viewport_height` 调大：

```python
render_all_cards(
    html_file="cards/my-cards.html",
    output_dir="output",
    output_prefix="my-cards",
    viewport_height=2600
)
```

---

## 工作流步骤

### 1. 写 HTML 文件
把你的卡片 HTML 放到 `cards/` 目录，比如：

```text
cards/my-cards.html
```

### 2. 写渲染脚本
在 skill 根目录创建或更新 `render.py`，指定输入输出路径：

```python
render_all_cards(
    html_file="cards/my-cards.html",
    output_dir="output",
    output_prefix="my-cards"
)
```

### 3. 运行渲染
在当前 skill 目录运行：

```bash
python render.py
```

### 4. 查看输出
渲染后的图片会输出到：

```text
output/
```

### 5. 如需发送到聊天工具
如果你要发送到飞书、Telegram、Signal 等，请把最终图片复制到你自己 OpenClaw 配置允许发送的白名单目录中，再发送。

---

## 如果你要复用自己的 HTML

如果你已经有一套现成 HTML，比如你自己写好的卡片文件，建议这样迁移：

1. 把原来的 HTML 复制到当前 skill 目录下的 `cards/`
2. 检查 HTML 内部是否引用了你本机专属绝对路径
3. 如果有图片、字体、JSON 等外部资源，也尽量改成相对路径
4. 再用 `render.py` 统一渲染

### 推荐做法
- **能用相对路径就不要用绝对路径**
- HTML、脚本、输出图放在同一个 skill 目录体系里
- 这样别人拿到 skill 后，复制过去就能跑

---

## 常见错误

1. **留白太多**：用 `min-height` 而不是固定 `height`
2. **路径报错**：优先使用相对路径；如必须写 Windows 路径，建议用正斜杠 `C:/...`
3. **HTML 分割 bug**：不要用 `split('</div>')[0]` 解析多卡片 HTML，遇到嵌套 div 会截断失败。正确做法是用 `<!-- 第X张 -->` 注释标记每张卡片起止
4. **别人机器运行失败**：通常是因为写死了你自己的绝对路径

---

## 依赖安装

```bash
pip install playwright
playwright install chromium
```

---

