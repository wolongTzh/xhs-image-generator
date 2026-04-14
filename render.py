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
        html_file="cards/enterprise-agent-permission.html",
        output_dir="output",
        output_prefix="enterprise-agent-permission",
        viewport_height=2200
    )
