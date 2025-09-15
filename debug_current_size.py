#!/usr/bin/env python3
"""
Debug current canvas size after the fix
"""

from playwright.sync_api import sync_playwright
import time

def debug_current_size():
    """Debug current canvas size"""
    print("🔍 DEBUGGING CURRENT CANVAS SIZE")
    print("=" * 50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context()

        # Clear browser cache
        page = context.new_page()

        try:
            # Set to Desktop Large viewport
            page.set_viewport_size({"width": 1920, "height": 1080})

            # Add cache-busting parameter to force reload
            page.goto("http://localhost:8080?cache=" + str(int(time.time())), timeout=15000)
            time.sleep(3)

            # Force refresh
            page.reload()
            time.sleep(2)

            print("📊 Canvas size check:")
            size_info = page.evaluate("""() => {
                const canvas = document.querySelector('#vfr-hud');
                const rect = canvas.getBoundingClientRect();
                const viewport = {width: window.innerWidth, height: window.innerHeight};
                const topLeft25 = {width: viewport.width * 0.5, height: viewport.height * 0.5};

                // Call setupResponsiveCanvas manually to ensure latest calculation
                if (window.webgcs && window.webgcs.hud && window.webgcs.hud.setupResponsiveCanvas) {
                    window.webgcs.hud.setupResponsiveCanvas();
                }

                const newRect = canvas.getBoundingClientRect();

                return {
                    viewport: viewport,
                    topLeft25Boundary: topLeft25,
                    oldCanvas: {
                        width: canvas.width,
                        height: canvas.height,
                        x: rect.x,
                        y: rect.y,
                        bottom: rect.bottom,
                        right: rect.right
                    },
                    newCanvas: {
                        width: canvas.width,
                        height: canvas.height,
                        x: newRect.x,
                        y: newRect.y,
                        bottom: newRect.bottom,
                        right: newRect.right
                    },
                    calculationData: (() => {
                        const viewportWidth = window.innerWidth;
                        const viewportHeight = window.innerHeight;
                        const maxWidthFor25Percent = viewportWidth * 0.5;
                        const maxHeightFor25Percent = viewportHeight * 0.5;
                        const container = canvas.parentElement;
                        const containerRect = container.getBoundingClientRect();

                        return {
                            maxWidthFor25Percent: maxWidthFor25Percent - 100,
                            maxHeightFor25Percent: maxHeightFor25Percent - 150,
                            containerWidth: containerRect.width,
                            calculatedMaxSize: Math.min(
                                containerRect.width,
                                maxWidthFor25Percent - 100,
                                maxHeightFor25Percent - 150
                            )
                        };
                    })()
                };
            }""")

            print(f"Viewport: {size_info['viewport']['width']}x{size_info['viewport']['height']}")
            print(f"Top-left 25% boundary: {size_info['topLeft25Boundary']['width']}x{size_info['topLeft25Boundary']['height']}")
            print()
            print("CALCULATION DATA:")
            print(f"  Max width for 25%: {size_info['calculationData']['maxWidthFor25Percent']}")
            print(f"  Max height for 25%: {size_info['calculationData']['maxHeightFor25Percent']}")
            print(f"  Container width: {size_info['calculationData']['containerWidth']}")
            print(f"  Calculated max size: {size_info['calculationData']['calculatedMaxSize']}")
            print()
            print("CANVAS AFTER REFRESH:")
            print(f"  Size: {size_info['newCanvas']['width']}x{size_info['newCanvas']['height']}")
            print(f"  Position: x={size_info['newCanvas']['x']}, y={size_info['newCanvas']['y']}")
            print(f"  Bottom/Right: bottom={size_info['newCanvas']['bottom']}, right={size_info['newCanvas']['right']}")
            print()

            # Check if it fits
            fits = (
                size_info['newCanvas']['bottom'] <= size_info['topLeft25Boundary']['height'] and
                size_info['newCanvas']['right'] <= size_info['topLeft25Boundary']['width']
            )
            print(f"Fits in top-left 25%: {fits}")

            if not fits:
                overflow_bottom = size_info['newCanvas']['bottom'] - size_info['topLeft25Boundary']['height']
                overflow_right = size_info['newCanvas']['right'] - size_info['topLeft25Boundary']['width']
                print(f"Overflow: bottom={overflow_bottom:.1f}px, right={overflow_right:.1f}px")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            time.sleep(1)
            browser.close()

if __name__ == '__main__':
    debug_current_size()