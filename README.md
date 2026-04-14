# xhs-image-generator

[English](./README.en.md)

使用 **HTML + Playwright** 生成小红书图文卡片图片。

这个 skill 适合把一组 HTML/CSS 卡片稳定渲染成 **1080×1440（3:4）** 的 PNG 图片，适合做：
- 小红书封面图
- 多图轮播卡片
- 干货知识卡
- 步骤教程图
- 对比分析卡片
- 可批量生成的统一风格内容图

如果你想用“写 HTML”的方式，而不是在设计软件里手工拖拽排版，这个项目会很顺手。

---

## 功能特点

- 使用 HTML + CSS 编写卡片内容
- 使用 Playwright 批量渲染 PNG 图片
- 默认画布尺寸：**1080 × 1440**
- 一份 HTML 可包含多张 `.card` 卡片
- 可复用模板，便于批量出图
- 排版可控，适合内容型小红书图片

---

## 适用场景

你可以用它生成：
- 小红书封面图
- 教程拆解图
- 经验分享图
- 价格对比图
- AI 工具介绍卡片
- 个人 IP 风格内容卡
- 多页知识图文

---

## 推荐目录结构

```text
xhs-image-generator/
├── SKILL.md
├── README.md
├── README.en.md
├── render.py
├── cards/
│   ├── my-cards.html
│   └── another-cards.html
└── output/
    ├── my-cards_1.png
    └── my-cards_2.png
```

推荐约定：
- HTML 卡片文件放在 `cards/`
- 渲染输出的图片放在 `output/`
- `render.py` 放在根目录，方便统一调用

---

## 环境要求

- Python 3.9+
- [Playwright](https://playwright.dev/python/)
- 通过 Playwright 安装 Chromium

安装依赖：

```bash
pip install playwright
playwright install chromium
```

---

## 快速开始

### 1）准备 HTML 卡片文件

把你的卡片内容写到 `cards/my-cards.html`。

示例：

```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      min-height: 100vh;
      padding: 20px;
      display: flex;
      flex-direction: column;
      gap: 20px;
      align-items: center;
    }
    .card {
      width: 1080px;
      min-height: 1440px;
      background: white;
      border-radius: 24px;
      box-shadow: 0 15px 50px rgba(0,0,0,0.25);
      padding: 60px 55px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }
    .top {
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: flex-start;
    }
    .bottom {
      flex-shrink: 0;
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .emoji { font-size: 150px; margin-bottom: 14px; }
    .title { font-size: 90px; font-weight: 900; color: #1a1a1a; line-height: 1.1; margin-bottom: 12px; }
    .subtitle { font-size: 38px; color: #666; margin-bottom: 28px; }
    .bottom span { font-size: 24px; color: #aaa; }
  </style>
</head>
<body>

<div class="card">
  <div class="top">
    <div class="emoji">🤖</div>
    <div class="title">主标题</div>
    <div class="subtitle">副标题内容</div>
  </div>
  <div class="bottom"><span>#小红书 #图文卡片</span></div>
</div>

<div class="card">
  <div class="top">
    <div class="emoji">📌</div>
    <div class="title">第二张卡片</div>
    <div class="subtitle">这里继续放内容</div>
  </div>
  <div class="bottom"><span>#教程</span></div>
</div>

</body>
</html>
```

---

### 2）准备渲染脚本 `render.py`

```python
from pathlib import Path
from playwright.sync_api import sync_playwright


def render_all_cards(html_file, output_dir, output_prefix=None, viewport_height=1440):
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

---

### 3）运行渲染

```bash
python render.py
```

---

### 4）查看输出结果

生成后的图片会保存在：

```text
output/
```

例如：

```text
output/
├── my-cards_1.png
├── my-cards_2.png
└── my-cards_3.png
```

---

## 默认设计规范

### 画布比例
- **3:4**
- 默认尺寸：**1080 × 1440 px**

### 字体
默认字体栈：

```css
font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
```

### 布局建议
推荐结构：
- `.card`：整张卡片容器
- `.top`：主要内容区
- `.bottom`：底部标签 / 元信息区

### 关键 CSS 原则

推荐这样写：

```css
.card {
  min-height: 1440px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.top {
  flex: 1;
}
```

原因：
- `min-height` 比固定 `height` 更适合内容型卡片
- `justify-content: space-between` 可以让底部信息稳定贴底
- `.top { flex: 1 }` 可以让正文区域自然撑开

---

## 推荐字号

```css
.emoji          { font-size: 150px; margin-bottom: 14px; }
.title          { font-size: 90px; font-weight: 900; line-height: 1.1; margin-bottom: 12px; }
.subtitle       { font-size: 38px; margin-bottom: 28px; }
h1              { font-size: 52px; margin: 18px 0 14px; padding-left: 20px; }
p               { font-size: 36px; line-height: 1.6; margin-bottom: 12px; }
.price-row      { font-size: 34px; }
.price-num      { font-size: 42px; font-weight: 800; }
.drawback-title { font-size: 38px; font-weight: 800; }
.drawback-text  { font-size: 32px; }
.benefit-text   { font-size: 34px; }
.step-title     { font-size: 34px; }
.step-text      { font-size: 32px; }
code            { font-size: 28px; }
.bottom span    { font-size: 24px; }
```

---

## 内容很多时怎么处理

如果某张卡片内容较多，可以把 `viewport_height` 调大：

```python
render_all_cards(
    html_file="cards/my-cards.html",
    output_dir="output",
    output_prefix="my-cards",
    viewport_height=2600
)
```

这样可以减少截图被截断的风险。

---

## 最佳实践

- 尽量使用**相对路径**，不要写死本机绝对路径
- HTML、脚本、输出目录尽量放在同一个项目结构里
- 所有 HTML 文件统一使用 UTF-8
- 一张图片对应一个 `.card`
- 先用 2～3 张卡片做小规模测试，再批量出图
- 如果准备开源，尽量避免引用你本机私有资源路径

---

## 常见问题

### 1）留白太多
优先用 `min-height`，不要直接写死固定高度。

### 2）路径报错
优先用相对路径，例如：

```text
cards/my-cards.html
```

不要一上来就写：

```text
C:/Users/YourName/Desktop/...
```

### 3）HTML 分割方式不稳
不要靠这种方式拆卡片：

```python
html.split('</div>')
```

因为遇到嵌套 `div` 很容易截坏。

正确方式是直接通过 DOM 选择：

```python
cards = page.query_selector_all('.card')
```

### 4）在自己机器能跑，别人机器跑不起来
通常是因为：
- 写死了绝对路径
- 没装 Playwright
- 没装 Chromium
- 依赖了本机字体或本机资源

---

## 推荐工作流

1. 先整理小红书图文内容
2. 按卡片结构写成 HTML
3. 用统一 CSS 控制样式
4. 用 Playwright 批量渲染图片
5. 检查输出 PNG
6. 发布到小红书

---

## 适合谁

这个项目特别适合：
- 小红书内容创作者
- 想批量出图的人
- 做 AI + 内容工作流的人
- 喜欢用代码控制设计的人
- 想把图文卡片模板化、可复用化的人

---

## 仓库说明

这个仓库最初是按 OpenClaw skill 结构组织的，但其中的 **HTML + Playwright 出图流程** 本身是通用的，也可以单独拿出来作为图片生成工具使用。

如果你不在 OpenClaw 里用它，核心只需要：
- HTML 模板
- 渲染脚本
- 本地安装的 Playwright

---

## License

你可以按自己的需要补充开源协议，例如：
- MIT
- Apache-2.0
- GPL-3.0

---

## 致谢

这个项目服务于真实的小红书内容生产场景，强调：
- 可控排版
- 可重复渲染
- 批量出图
- 适合内容型卡片的工程化生产方式
