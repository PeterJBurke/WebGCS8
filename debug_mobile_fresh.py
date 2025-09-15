#!/usr/bin/env python3
"""
Debug mobile layout with fresh browser session
"""

from playwright.sync_api import sync_playwright
import time

def debug_mobile_fresh():
    """Debug mobile layout with fresh session"""
    print("🔍 DEBUGGING MOBILE LAYOUT (FRESH)")
    print("=" * 50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Set to Mobile Large viewport
            page.set_viewport_size({"width": 576, "height": 768})

            # Force fresh load with cache-busting
            cache_buster = str(int(time.time()))
            page.goto(f"http://localhost:8080?v={cache_buster}", timeout=15000)
            time.sleep(4)

            # Get detailed layout information
            layout_info = page.evaluate("""() => {
                const leftCol = document.querySelector('.row > div:first-child');
                const rightCol = document.querySelector('.row > div:last-child');
                const canvas = document.querySelector('#vfr-hud');

                const leftColRect = leftCol.getBoundingClientRect();
                const rightColRect = rightCol.getBoundingClientRect();
                const canvasRect = canvas.getBoundingClientRect();

                const viewport = {width: window.innerWidth, height: window.innerHeight};
                const topLeft25 = {width: viewport.width * 0.5, height: viewport.height * 0.5};

                return {
                    viewport: viewport,
                    topLeft25: topLeft25,
                    leftCol: {
                        className: leftCol.className,
                        width: leftColRect.width,
                        x: leftColRect.x,
                        right: leftColRect.right
                    },
                    rightCol: {
                        className: rightCol.className,
                        width: rightColRect.width,
                        x: rightColRect.x,
                        right: rightColRect.right
                    },
                    canvas: {
                        width: canvas.width,
                        height: canvas.height,
                        x: canvasRect.x,
                        y: canvasRect.y,
                        right: canvasRect.right,
                        bottom: canvasRect.bottom
                    }
                };
            }""")

            print(f"Viewport: {layout_info['viewport']['width']}x{layout_info['viewport']['height']}")
            print(f"Top-left 25% boundary: {layout_info['topLeft25']['width']}x{layout_info['topLeft25']['height']}")
            print()

            print("COLUMN LAYOUT:")
            print(f"  Left column: {layout_info['leftCol']['className']}")
            print(f"    Width: {layout_info['leftCol']['width']}px")
            print(f"    Position: x={layout_info['leftCol']['x']} to {layout_info['leftCol']['right']}")
            print(f"  Right column: {layout_info['rightCol']['className']}")
            print(f"    Width: {layout_info['rightCol']['width']}px")
            print(f"    Position: x={layout_info['rightCol']['x']} to {layout_info['rightCol']['right']}")
            print()

            print("CANVAS:")
            print(f"  Size: {layout_info['canvas']['width']}x{layout_info['canvas']['height']}")
            print(f"  Position: x={layout_info['canvas']['x']} to {layout_info['canvas']['right']}")
            print(f"  Bottom: {layout_info['canvas']['bottom']}")
            print()

            # Check if it fits in top-left 25%
            canvas_fits = (
                layout_info['canvas']['right'] <= layout_info['topLeft25']['width'] and
                layout_info['canvas']['bottom'] <= layout_info['topLeft25']['height']
            )

            print(f"COMPLIANCE CHECK:")
            print(f"  Canvas right ({layout_info['canvas']['right']}) <= 25% width ({layout_info['topLeft25']['width']}): {layout_info['canvas']['right'] <= layout_info['topLeft25']['width']}")
            print(f"  Canvas bottom ({layout_info['canvas']['bottom']}) <= 25% height ({layout_info['topLeft25']['height']}): {layout_info['canvas']['bottom'] <= layout_info['topLeft25']['height']}")
            print(f"  Fits in top-left 25%: {canvas_fits}")

            if not canvas_fits:
                width_overflow = max(0, layout_info['canvas']['right'] - layout_info['topLeft25']['width'])
                height_overflow = max(0, layout_info['canvas']['bottom'] - layout_info['topLeft25']['height'])
                print(f"  Width overflow: {width_overflow:.1f}px")
                print(f"  Height overflow: {height_overflow:.1f}px")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            time.sleep(2)
            browser.close()

if __name__ == '__main__':
    debug_mobile_fresh()