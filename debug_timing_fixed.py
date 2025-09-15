#!/usr/bin/env python3
"""
Debug timing of canvas resize function (fixed)
"""

from playwright.sync_api import sync_playwright
import time

def debug_timing_fixed():
    """Debug when setupResponsiveCanvas is called correctly"""
    print("🔍 DEBUGGING CANVAS RESIZE TIMING (FIXED)")
    print("=" * 50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        # Listen for console logs
        page.on("console", lambda msg: print(f"🖥️ CONSOLE: {msg.text}"))

        try:
            # Set to Desktop Large viewport
            page.set_viewport_size({"width": 1920, "height": 1080})
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)  # Wait longer for everything to load

            print("📊 Initial canvas state after page load:")
            initial_state = page.evaluate("""() => {
                const canvas = document.querySelector('#vfr-hud');
                return {
                    width: canvas.width,
                    height: canvas.height,
                    styleWidth: canvas.style.width,
                    styleHeight: canvas.style.height
                };
            }""")
            print(f"  Canvas: {initial_state['width']}x{initial_state['height']}")
            print(f"  Style: {initial_state['styleWidth']}x{initial_state['styleHeight']}")

            print("\n🔍 Checking WebGCS and HUD availability:")
            webgcs_check = page.evaluate("""() => {
                return {
                    webgcsExists: !!window.webgcs,
                    hudExists: !!(window.webgcs && window.webgcs.hud),
                    hasSetupMethod: !!(window.webgcs && window.webgcs.hud && window.webgcs.hud.setupResponsiveCanvas)
                };
            }""")
            print(f"  window.webgcs exists: {webgcs_check['webgcsExists']}")
            print(f"  window.webgcs.hud exists: {webgcs_check['hudExists']}")
            print(f"  setupResponsiveCanvas method: {webgcs_check['hasSetupMethod']}")

            if webgcs_check['hasSetupMethod']:
                print("\n🔧 Manually calling setupResponsiveCanvas():")
                result = page.evaluate("""() => {
                    console.log('Calling setupResponsiveCanvas manually...');

                    // Show calculation details
                    const viewportWidth = window.innerWidth;
                    const viewportHeight = window.innerHeight;
                    const maxWidthFor25Percent = viewportWidth * 0.5;
                    const maxHeightFor25Percent = viewportHeight * 0.5;

                    const canvas = document.querySelector('#vfr-hud');
                    const container = canvas.parentElement;
                    const containerRect = container.getBoundingClientRect();

                    const maxSize = Math.min(
                        containerRect.width,
                        maxWidthFor25Percent - 100,
                        maxHeightFor25Percent - 100
                    );

                    console.log(`Viewport: ${viewportWidth}x${viewportHeight}`);
                    console.log(`25% constraints: ${maxWidthFor25Percent - 100}w x ${maxHeightFor25Percent - 100}h`);
                    console.log(`Container width: ${containerRect.width}`);
                    console.log(`Calculated max size: ${maxSize}`);

                    // Call the function
                    window.webgcs.hud.setupResponsiveCanvas();

                    return {
                        success: true,
                        width: canvas.width,
                        height: canvas.height,
                        styleWidth: canvas.style.width,
                        styleHeight: canvas.style.height,
                        calculatedMaxSize: maxSize
                    };
                }""")

                print(f"  After manual call: {result['width']}x{result['height']}")
                print(f"  Style: {result['styleWidth']}x{result['styleHeight']}")
                print(f"  Expected size: {result['calculatedMaxSize']}")

                # Check final position
                print("\n📍 Final canvas position:")
                final_position = page.evaluate("""() => {
                    const canvas = document.querySelector('#vfr-hud');
                    const rect = canvas.getBoundingClientRect();
                    const viewport = {width: window.innerWidth, height: window.innerHeight};
                    const topLeft25 = {width: viewport.width * 0.5, height: viewport.height * 0.5};

                    return {
                        canvas: {
                            x: rect.x,
                            y: rect.y,
                            bottom: rect.bottom,
                            right: rect.right
                        },
                        topLeft25Boundary: topLeft25,
                        fitsInTopLeft25: rect.bottom <= topLeft25.height && rect.right <= topLeft25.width
                    };
                }""")

                print(f"  Canvas bottom: {final_position['canvas']['bottom']}")
                print(f"  25% height limit: {final_position['topLeft25Boundary']['height']}")
                print(f"  Fits in top-left 25%: {final_position['fitsInTopLeft25']}")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            time.sleep(2)
            browser.close()

if __name__ == '__main__':
    debug_timing_fixed()