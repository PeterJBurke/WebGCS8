#!/usr/bin/env python3
"""
Debug timing of canvas resize function
"""

from playwright.sync_api import sync_playwright
import time

def debug_timing():
    """Debug when setupResponsiveCanvas is called and what it does"""
    print("🔍 DEBUGGING CANVAS RESIZE TIMING")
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

            time.sleep(2)

            print("\n🔧 Manually calling setupResponsiveCanvas():")
            # Manually call the function and see what happens
            result = page.evaluate("""() => {
                if (window.vfrDisplay && window.vfrDisplay.setupResponsiveCanvas) {
                    console.log('Calling setupResponsiveCanvas manually...');
                    window.vfrDisplay.setupResponsiveCanvas();

                    const canvas = document.querySelector('#vfr-hud');
                    return {
                        success: true,
                        width: canvas.width,
                        height: canvas.height,
                        styleWidth: canvas.style.width,
                        styleHeight: canvas.style.height
                    };
                } else {
                    console.log('vfrDisplay not available or setupResponsiveCanvas not found');
                    return {success: false, error: 'vfrDisplay not available'};
                }
            }""")

            if result['success']:
                print(f"  After manual call: {result['width']}x{result['height']}")
                print(f"  Style: {result['styleWidth']}x{result['styleHeight']}")
            else:
                print(f"  Error: {result.get('error', 'Unknown error')}")

            time.sleep(1)

            print("\n🔍 Checking if VFRDisplay instance exists:")
            vfr_check = page.evaluate("""() => {
                return {
                    windowVfrDisplay: typeof window.vfrDisplay,
                    hasSetupMethod: window.vfrDisplay ? typeof window.vfrDisplay.setupResponsiveCanvas : 'N/A',
                    canvasExists: !!document.querySelector('#vfr-hud'),
                    isVfrDisplayClass: window.VFRDisplay ? 'exists' : 'missing'
                };
            }""")
            print(f"  window.vfrDisplay: {vfr_check['windowVfrDisplay']}")
            print(f"  setupResponsiveCanvas method: {vfr_check['hasSetupMethod']}")
            print(f"  Canvas element exists: {vfr_check['canvasExists']}")
            print(f"  VFRDisplay class: {vfr_check['isVfrDisplayClass']}")

            # Force a window resize to trigger the resize handler
            print("\n🔄 Triggering window resize event:")
            page.evaluate("window.dispatchEvent(new Event('resize'));")
            time.sleep(1)

            final_state = page.evaluate("""() => {
                const canvas = document.querySelector('#vfr-hud');
                return {
                    width: canvas.width,
                    height: canvas.height,
                    styleWidth: canvas.style.width,
                    styleHeight: canvas.style.height
                };
            }""")
            print(f"  After resize event: {final_state['width']}x{final_state['height']}")
            print(f"  Style: {final_state['styleWidth']}x{final_state['styleHeight']}")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            time.sleep(2)
            browser.close()

if __name__ == '__main__':
    debug_timing()