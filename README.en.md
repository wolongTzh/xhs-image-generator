# xhs-image-generator

[中文](./README.md)

Generate Xiaohongshu (RED / 小红书) card images with **HTML + Playwright**.

This project helps you render a set of HTML/CSS cards into **1080×1440 (3:4)** PNG images, which works well for:
- Xiaohongshu cover images
- carousel cards
- educational content cards
- tutorial slides
- comparison cards
- reusable visual post templates

If you prefer writing layouts in HTML instead of manually dragging elements in design tools, this project is a great fit.

---

## Features

- Build content cards with HTML + CSS
- Export PNG images with Playwright
- Default canvas size: **1080 × 1440**
- One HTML file can contain multiple `.card` blocks
- Reusable layout and typography patterns
- Good fit for batch image generation workflows

---

## Use Cases

You can use it to create:
- Xiaohongshu covers
- tutorial breakdown cards
- experience-sharing posts
- pricing comparison cards
- AI tool intro cards
- personal brand visual posts
- multi-page knowledge cards

---

## Recommended Project Structure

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

Recommended conventions:
- Put HTML files in `cards/`
- Put rendered images in `output/`
- Keep `render.py` in the project root

---

## Requirements

- Python 3.9+
- [Playwright](https://playwright.dev/python/)
- Chromium installed via Playwright

Install dependencies:

```bash
pip install playwright
playwright install chromium
```

---

## Quick Start

### 1. Create an HTML file

Save your card content to `cards/my-cards.html`.

Example:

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
    <div class="title">Your Title</div>
    <div class="subtitle">Your subtitle</div>
  </div>
  <div class="bottom"><span>#xhs #card</span></div>
</div>

<div class="card">
  <div class="top">
    <div class="emoji">📌</div>
    <div class="title">Second Card</div>
    <div class="subtitle">More content here</div>
  </div>
  <div class="bottom"><span>#tutorial</span></div>
</div>

</body>
</html>
```

---

### 2. Create `render.py`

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

### 3. Run the renderer

```bash
python render.py
```

---

### 4. Check the output

Images will be saved to:

```text
output/
```

Example:

```text
output/
├── my-cards_1.png
├── my-cards_2.png
└── my-cards_3.png
```

---

## Design Defaults

### Canvas
- **3:4** aspect ratio
- Default size: **1080 × 1440 px**

### Fonts
Default font stack:

```css
font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
```

### Layout
Recommended structure:
- `.card`: main card container
- `.top`: main content area
- `.bottom`: footer / hashtags / metadata

### Important CSS Principles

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

Why this matters:
- `min-height` works better than fixed `height` for content-heavy cards
- `justify-content: space-between` keeps the footer at the bottom
- `.top { flex: 1 }` lets the content area expand naturally

---

## Recommended Font Sizes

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

## Handling Long Content

If a card is much taller than usual, increase `viewport_height`:

```python
render_all_cards(
    html_file="cards/my-cards.html",
    output_dir="output",
    output_prefix="my-cards",
    viewport_height=2600
)
```

This helps avoid clipped screenshots.

---

## Best Practices

- Prefer **relative paths** over absolute local paths
- Keep HTML, renderer, and output in the same project structure
- Save all HTML files as UTF-8
- Use one `.card` per output image
- Test with 2–3 cards before generating a large batch
- Avoid machine-specific resources if you plan to share the project

---

## Common Pitfalls

### 1. Too much blank space
Use `min-height` instead of fixed `height`.

### 2. Path errors
Prefer relative paths like:

```text
cards/my-cards.html
```

instead of:

```text
C:/Users/YourName/Desktop/...
```

### 3. Unstable HTML splitting
Do not split HTML like this:

```python
html.split('</div>')
```

Nested `div`s will break it.

Use DOM selection instead:

```python
cards = page.query_selector_all('.card')
```

### 4. Works locally but fails on another machine
Usually caused by:
- hard-coded absolute paths
- missing Playwright installation
- Chromium not installed
- local-only fonts or resources

---

## Suggested Workflow

1. Draft your Xiaohongshu content
2. Convert it into structured HTML cards
3. Style the layout with reusable CSS
4. Render PNG images with Playwright
5. Review outputs
6. Publish to Xiaohongshu

---

## Who This Is For

This project is especially useful for:
- Xiaohongshu creators
- people who want batch image generation
- AI + content workflow builders
- designers who prefer code-based layouts
- anyone who wants reusable post card templates

---

## Repository Notes

This repository is structured as an OpenClaw skill, but the **HTML + Playwright rendering workflow** is generic and can also be used as a standalone image-generation utility.

If you use it outside OpenClaw, the essentials are:
- HTML templates
- the render script
- a local Playwright installation

---

## License

Add your preferred open-source license, such as:
- MIT
- Apache-2.0
- GPL-3.0

---

## Acknowledgements

Built for real Xiaohongshu content production workflows, with a focus on:
- controllable layout
- repeatable rendering
- batch generation
- practical engineering for content cards
