#!/usr/bin/env python3
"""
Debug timing and values in setupResponsiveCanvas
"""

from playwright.sync_api import sync_playwright
import time

def debug_timing_detailed():
    """Debug detailed timing of setupResponsiveCanvas"""
    print("🔍 DEBUGGING DETAILED TIMING")
    print("=" * 50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        # Capture all console messages
        console_messages = []
        page.on("console", lambda msg: console_messages.append(f"{msg.type}: {msg.text}"))

        try:
            # Inject debugging code before page loads
            page.add_init_script("""
                // Override setupResponsiveCanvas to add logging
                let originalSetupResponsiveCanvas = null;
                let setupCallCount = 0;

                // Wait for VFRDisplay to be defined
                const waitForVFRDisplay = () => {
                    if (typeof VFRDisplay !== 'undefined') {
                        originalSetupResponsiveCanvas = VFRDisplay.prototype.setupResponsiveCanvas;
                        VFRDisplay.prototype.setupResponsiveCanvas = function() {
                            setupCallCount++;
                            console.log(`🔧 setupResponsiveCanvas call #${setupCallCount}`);

                            const container = this.canvas.parentElement;
                            const containerRect = container.getBoundingClientRect();
                            const viewportWidth = window.innerWidth;
                            const viewportHeight = window.innerHeight;

                            console.log(`Viewport: ${viewportWidth}x${viewportHeight}`);
                            console.log(`Container rect: ${containerRect.width}x${containerRect.height} at ${containerRect.x},${containerRect.y}`);

                            const maxWidthFor25Percent = viewportWidth * 0.5;
                            const maxHeightFor25Percent = viewportHeight * 0.5;
                            const maxSize = Math.min(
                                containerRect.width,
                                maxWidthFor25Percent - 100,
                                maxHeightFor25Percent - 150
                            );

                            console.log(`Max size calculation: min(${containerRect.width}, ${maxWidthFor25Percent - 100}, ${maxHeightFor25Percent - 150}) = ${maxSize}`);
                            console.log(`Canvas before: ${this.canvas.width}x${this.canvas.height}`);

                            // Call original function
                            originalSetupResponsiveCanvas.call(this);

                            console.log(`Canvas after: ${this.canvas.width}x${this.canvas.height}`);
                        };
                        console.log('✅ setupResponsiveCanvas override installed');
                    } else {
                        setTimeout(waitForVFRDisplay, 10);
                    }
                };
                waitForVFRDisplay();
            """)

            # Set viewport and load page
            page.set_viewport_size({"width": 1920, "height": 1080})
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(5)  # Wait longer for all timeouts and setup

            print("📋 Console messages:")
            for msg in console_messages:
                print(f"  {msg}")

            # Check final state
            final_state = page.evaluate("""() => {
                const canvas = document.querySelector('#vfr-hud');
                const rect = canvas.getBoundingClientRect();
                return {
                    width: canvas.width,
                    height: canvas.height,
                    x: rect.x,
                    y: rect.y,
                    bottom: rect.bottom,
                    right: rect.right
                };
            }""")

            print(f"\n📊 Final canvas state:")
            print(f"  Size: {final_state['width']}x{final_state['height']}")
            print(f"  Position: x={final_state['x']}, y={final_state['y']}")
            print(f"  Bottom: {final_state['bottom']} (limit: 540)")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            time.sleep(2)
            browser.close()

if __name__ == '__main__':
    debug_timing_detailed()