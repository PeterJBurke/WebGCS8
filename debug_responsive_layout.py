#!/usr/bin/env python3
"""
Debug responsive layout issues
"""

from playwright.sync_api import sync_playwright
import time

def debug_responsive_layout():
    """Debug responsive layout at different viewport sizes"""
    print("🔍 DEBUGGING RESPONSIVE LAYOUT")
    print("=" * 50)

    viewport_sizes = [
        {"width": 1366, "height": 768, "name": "Desktop Standard"},
        {"width": 768, "height": 1024, "name": "Tablet Portrait"},
        {"width": 576, "height": 768, "name": "Mobile Large - PROBLEM"},
        {"width": 375, "height": 667, "name": "Mobile Standard"}
    ]

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        try:
            for viewport in viewport_sizes:
                print(f"\n🖥️ Testing: {viewport['name']} ({viewport['width']}x{viewport['height']})")

                # Set viewport size
                page.set_viewport_size({"width": viewport["width"], "height": viewport["height"]})
                page.goto("http://localhost:8080", timeout=15000)
                time.sleep(3)

                # Get detailed layout information
                layout_info = page.evaluate("""() => {
                    return {
                        viewportWidth: window.innerWidth,
                        viewportHeight: window.innerHeight,
                        documentWidth: document.body.scrollWidth,
                        documentHeight: document.body.scrollHeight,
                        hasHorizontalScrollbar: document.body.scrollWidth > window.innerWidth,
                        hasVerticalScrollbar: document.body.scrollHeight > window.innerHeight,
                        hudDimensions: document.querySelector('#vfr-hud') ? {
                            width: document.querySelector('#vfr-hud').getBoundingClientRect().width,
                            height: document.querySelector('#vfr-hud').getBoundingClientRect().height,
                            x: document.querySelector('#vfr-hud').getBoundingClientRect().x
                        } : null,
                        mapDimensions: document.querySelector('#map') ? {
                            width: document.querySelector('#map').getBoundingClientRect().width,
                            height: document.querySelector('#map').getBoundingClientRect().height,
                            x: document.querySelector('#map').getBoundingClientRect().x
                        } : null,
                        containerDimensions: document.querySelector('.container-fluid') ? {
                            width: document.querySelector('.container-fluid').getBoundingClientRect().width,
                            height: document.querySelector('.container-fluid').getBoundingClientRect().height
                        } : null
                    };
                }""")

                print(f"   Viewport: {layout_info['viewportWidth']}x{layout_info['viewportHeight']}")
                print(f"   Document: {layout_info['documentWidth']}x{layout_info['documentHeight']}")
                print(f"   Horizontal overflow: {layout_info['hasHorizontalScrollbar']}")
                print(f"   Vertical overflow: {layout_info['hasVerticalScrollbar']}")

                if layout_info['hudDimensions']:
                    print(f"   HUD: {layout_info['hudDimensions']['width']}px wide at x={layout_info['hudDimensions']['x']}")

                if layout_info['mapDimensions']:
                    print(f"   Map: {layout_info['mapDimensions']['width']}px wide at x={layout_info['mapDimensions']['x']}")

                if layout_info['containerDimensions']:
                    print(f"   Container: {layout_info['containerDimensions']['width']}px wide")

                # Check individual element dimensions
                elements_info = page.evaluate("""() => {
                    const elements = ['#vfr-hud', '#map', '.col-md-6'];
                    const info = {};
                    elements.forEach(selector => {
                        const elem = document.querySelector(selector);
                        if (elem) {
                            const rect = elem.getBoundingClientRect();
                            info[selector] = {
                                width: rect.width,
                                height: rect.height,
                                x: rect.x,
                                right: rect.x + rect.width
                            };
                        }
                    });
                    return info;
                }""")

                print(f"   Element details:")
                for selector, info in elements_info.items():
                    print(f"     {selector}: width={info['width']:.1f}px, x={info['x']:.1f}px, right={info['right']:.1f}px")

                # Identify elements that extend beyond viewport
                if layout_info['hasHorizontalScrollbar']:
                    overflow_elements = page.evaluate(f"""() => {{
                        const viewportWidth = {viewport['width']};
                        const overflowing = [];

                        document.querySelectorAll('*').forEach(elem => {{
                            const rect = elem.getBoundingClientRect();
                            if (rect.right > viewportWidth && rect.width > 10) {{
                                overflowing.push({{
                                    tag: elem.tagName,
                                    id: elem.id,
                                    class: elem.className,
                                    width: rect.width,
                                    right: rect.right,
                                    overflow: rect.right - viewportWidth
                                }});
                            }}
                        }});

                        return overflowing.slice(0, 5); // Top 5 offenders
                    }}""")

                    print(f"   🚨 OVERFLOWING ELEMENTS:")
                    for elem in overflow_elements:
                        print(f"     {elem['tag']}#{elem['id']}.{elem['class'][:20]}... extends {elem['overflow']:.1f}px beyond viewport")

                if viewport['name'].startswith("Mobile Large"):
                    print(f"   ⏸️  Pausing for manual inspection...")
                    time.sleep(5)

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    debug_responsive_layout()