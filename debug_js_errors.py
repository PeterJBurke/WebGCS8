#!/usr/bin/env python3
"""
Debug JavaScript errors and method availability
"""

from playwright.sync_api import sync_playwright
import time

def debug_js_errors():
    """Debug JavaScript errors and method availability"""
    print("🔍 DEBUGGING JAVASCRIPT ERRORS")
    print("=" * 50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        # Capture all console messages including errors
        console_messages = []
        def handle_console(msg):
            console_messages.append(f"{msg.type.upper()}: {msg.text}")
            print(f"🖥️ {msg.type.upper()}: {msg.text}")

        page.on("console", handle_console)

        # Capture JavaScript errors
        page.on("pageerror", lambda error: print(f"❌ JS ERROR: {error}"))

        try:
            # Set to Desktop Large viewport
            page.set_viewport_size({"width": 1920, "height": 1080})
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)

            print("\n📊 Method availability check:")
            method_check = page.evaluate("""() => {
                const hud = window.webgcs && window.webgcs.hud;
                if (!hud) return {error: 'No HUD instance'};

                return {
                    hudType: typeof hud,
                    hudConstructor: hud.constructor.name,
                    methods: Object.getOwnPropertyNames(Object.getPrototypeOf(hud)),
                    hasSetupMethod: 'setupResponsiveCanvas' in hud,
                    setupMethodType: typeof hud.setupResponsiveCanvas,
                    canCallSetup: typeof hud.setupResponsiveCanvas === 'function'
                };
            }""")

            print(f"  HUD type: {method_check.get('hudType', 'N/A')}")
            print(f"  HUD constructor: {method_check.get('hudConstructor', 'N/A')}")
            print(f"  Available methods: {method_check.get('methods', [])}")
            print(f"  Has setupResponsiveCanvas: {method_check.get('hasSetupMethod', False)}")
            print(f"  Setup method type: {method_check.get('setupMethodType', 'N/A')}")
            print(f"  Can call setup: {method_check.get('canCallSetup', False)}")

            if method_check.get('canCallSetup'):
                print("\n🔧 Testing method call with logging:")
                result = page.evaluate("""() => {
                    const hud = window.webgcs.hud;
                    console.log('About to call setupResponsiveCanvas...');

                    try {
                        // Get values before call
                        const canvas = document.querySelector('#vfr-hud');
                        const beforeSize = {width: canvas.width, height: canvas.height};

                        console.log('Canvas before:', beforeSize);

                        // Call the method
                        hud.setupResponsiveCanvas();

                        // Get values after call
                        const afterSize = {width: canvas.width, height: canvas.height};
                        console.log('Canvas after:', afterSize);

                        return {
                            success: true,
                            before: beforeSize,
                            after: afterSize,
                            changed: beforeSize.width !== afterSize.width || beforeSize.height !== afterSize.height
                        };
                    } catch (error) {
                        console.error('Error calling setupResponsiveCanvas:', error);
                        return {success: false, error: error.message};
                    }
                }""")

                if result['success']:
                    print(f"  Before: {result['before']['width']}x{result['before']['height']}")
                    print(f"  After: {result['after']['width']}x{result['after']['height']}")
                    print(f"  Size changed: {result['changed']}")
                else:
                    print(f"  Error: {result['error']}")

            print(f"\n📋 Console messages captured: {len(console_messages)}")
            for msg in console_messages[-10:]:  # Show last 10 messages
                print(f"  {msg}")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            time.sleep(2)
            browser.close()

if __name__ == '__main__':
    debug_js_errors()