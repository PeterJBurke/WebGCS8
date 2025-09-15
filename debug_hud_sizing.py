#!/usr/bin/env python3
"""
Debug HUD sizing to understand why it's not fitting in 25% space
"""

from playwright.sync_api import sync_playwright
import time

def debug_hud_sizing():
    """Debug HUD sizing at Desktop Large viewport"""
    print("🔍 DEBUGGING HUD SIZING")
    print("=" * 50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        try:
            # Set to Desktop Large viewport (the failing case)
            page.set_viewport_size({"width": 1920, "height": 1080})
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)

            # Get detailed canvas and container information
            canvas_info = page.evaluate("""() => {
                const canvas = document.querySelector('#vfr-hud');
                const container = canvas.parentElement;
                const card = container.closest('.card');
                const viewport = {
                    width: window.innerWidth,
                    height: window.innerHeight
                };

                const canvasRect = canvas.getBoundingClientRect();
                const containerRect = container.getBoundingClientRect();
                const cardRect = card.getBoundingClientRect();

                // Calculate 25% boundaries
                const topLeft25Width = viewport.width * 0.5; // 50% of width
                const topLeft25Height = viewport.height * 0.5; // 50% of height

                return {
                    viewport: viewport,
                    topLeft25Boundary: {
                        width: topLeft25Width,
                        height: topLeft25Height
                    },
                    canvas: {
                        width: canvas.width,
                        height: canvas.height,
                        styleWidth: canvas.style.width,
                        styleHeight: canvas.style.height,
                        rect: {
                            x: canvasRect.x,
                            y: canvasRect.y,
                            width: canvasRect.width,
                            height: canvasRect.height,
                            bottom: canvasRect.bottom,
                            right: canvasRect.right
                        }
                    },
                    container: {
                        rect: {
                            x: containerRect.x,
                            y: containerRect.y,
                            width: containerRect.width,
                            height: containerRect.height
                        }
                    },
                    card: {
                        rect: {
                            x: cardRect.x,
                            y: cardRect.y,
                            width: cardRect.width,
                            height: cardRect.height,
                            bottom: cardRect.bottom
                        }
                    }
                };
            }""")

            print(f"Viewport: {canvas_info['viewport']['width']}x{canvas_info['viewport']['height']}")
            print(f"Top-left 25% boundary: {canvas_info['topLeft25Boundary']['width']}x{canvas_info['topLeft25Boundary']['height']}")
            print()
            print("CANVAS:")
            print(f"  Actual size: {canvas_info['canvas']['width']}x{canvas_info['canvas']['height']}")
            print(f"  Style size: {canvas_info['canvas']['styleWidth']}x{canvas_info['canvas']['styleHeight']}")
            print(f"  Position: x={canvas_info['canvas']['rect']['x']}, y={canvas_info['canvas']['rect']['y']}")
            print(f"  Bottom/Right: bottom={canvas_info['canvas']['rect']['bottom']}, right={canvas_info['canvas']['rect']['right']}")
            print()
            print("CONTAINER:")
            print(f"  Size: {canvas_info['container']['rect']['width']}x{canvas_info['container']['rect']['height']}")
            print(f"  Position: x={canvas_info['container']['rect']['x']}, y={canvas_info['container']['rect']['y']}")
            print()
            print("CARD:")
            print(f"  Size: {canvas_info['card']['rect']['width']}x{canvas_info['card']['rect']['height']}")
            print(f"  Position: x={canvas_info['card']['rect']['x']}, y={canvas_info['card']['rect']['y']}")
            print(f"  Bottom: {canvas_info['card']['rect']['bottom']}")
            print()

            # Check if it fits in 25%
            canvas_fits = (
                canvas_info['canvas']['rect']['bottom'] <= canvas_info['topLeft25Boundary']['height'] and
                canvas_info['canvas']['rect']['right'] <= canvas_info['topLeft25Boundary']['width']
            )
            print(f"Canvas fits in top-left 25%: {canvas_fits}")

            if not canvas_fits:
                overflow_bottom = canvas_info['canvas']['rect']['bottom'] - canvas_info['topLeft25Boundary']['height']
                overflow_right = canvas_info['canvas']['rect']['right'] - canvas_info['topLeft25Boundary']['width']
                print(f"Overflow: bottom={overflow_bottom:.1f}px, right={overflow_right:.1f}px")

            # Test the sizing calculation manually
            print("\n🔧 MANUAL CALCULATION TEST:")
            manual_calc = page.evaluate("""() => {
                const viewportWidth = window.innerWidth;
                const viewportHeight = window.innerHeight;
                const maxWidthFor25Percent = viewportWidth * 0.5;
                const maxHeightFor25Percent = viewportHeight * 0.5;

                const container = document.querySelector('#vfr-hud').parentElement;
                const containerRect = container.getBoundingClientRect();

                const maxSize = Math.min(
                    containerRect.width,
                    maxWidthFor25Percent - 100,
                    maxHeightFor25Percent - 100
                );

                return {
                    viewportWidth: viewportWidth,
                    viewportHeight: viewportHeight,
                    maxWidthFor25Percent: maxWidthFor25Percent,
                    maxHeightFor25Percent: maxHeightFor25Percent,
                    containerWidth: containerRect.width,
                    calculatedMaxSize: maxSize
                };
            }""")

            print(f"  Viewport: {manual_calc['viewportWidth']}x{manual_calc['viewportHeight']}")
            print(f"  25% width constraint: {manual_calc['maxWidthFor25Percent']} - 100 = {manual_calc['maxWidthFor25Percent'] - 100}")
            print(f"  25% height constraint: {manual_calc['maxHeightFor25Percent']} - 100 = {manual_calc['maxHeightFor25Percent'] - 100}")
            print(f"  Container width: {manual_calc['containerWidth']}")
            print(f"  Calculated max size: {manual_calc['calculatedMaxSize']}")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            time.sleep(2)
            browser.close()

if __name__ == '__main__':
    debug_hud_sizing()