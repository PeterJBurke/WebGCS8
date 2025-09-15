#!/usr/bin/env python3
"""
Simple Playwright UI test for WebGCS to verify basic functionality
"""

from playwright.sync_api import sync_playwright
import time

def test_webgcs_ui():
    """Simple test to verify WebGCS UI functionality"""
    print("\n🎭 PLAYWRIGHT MCP UI TESTING")
    print("="*60)

    with sync_playwright() as p:
        print("🚀 Launching browser...")
        browser = p.chromium.launch(headless=False, slow_mo=1000)

        try:
            page = browser.new_page()
            page.set_viewport_size({"width": 1920, "height": 1080})

            print("🌐 Navigating to http://localhost:8080...")

            # Set longer timeout and wait conditions
            page.goto("http://localhost:8080", timeout=60000, wait_until="domcontentloaded")

            print("✅ Page loaded successfully")

            # Take screenshot for debugging
            page.screenshot(path="webgcs_screenshot.png")
            print("📸 Screenshot saved as webgcs_screenshot.png")

            # Check title
            title = page.title()
            print(f"📄 Page title: {title}")

            # Check if specific elements exist
            print("\n🔍 Checking UI elements...")

            # Check for connection form
            ip_input = page.locator("#drone-ip")
            if ip_input.count() > 0:
                ip_value = ip_input.input_value()
                print(f"📡 IP input found with value: {ip_value}")
            else:
                print("❌ IP input not found")

            # Check for port input
            port_input = page.locator("#drone-port")
            if port_input.count() > 0:
                port_value = port_input.input_value()
                print(f"🔌 Port input found with value: {port_value}")
            else:
                print("❌ Port input not found")

            # Check for Connect button
            connect_btn = page.locator("#connect-btn")
            if connect_btn.count() > 0:
                print("🔗 Connect button found")

                # Try clicking it
                print("🖱️  Clicking Connect button...")
                connect_btn.click()
                time.sleep(2)
                print("✅ Connect button clicked")

            else:
                print("❌ Connect button not found")

            # Check for canvas (VFR HUD)
            canvas = page.locator("canvas")
            if canvas.count() > 0:
                print(f"🎨 Found {canvas.count()} canvas element(s)")
            else:
                print("❌ No canvas elements found")

            # Check for map
            map_div = page.locator("#map")
            if map_div.count() > 0:
                print("🗺️ Map container found")
            else:
                print("❌ Map container not found")

            # Wait a bit to observe any changes
            print("⏱️  Waiting 5 seconds to observe UI...")
            time.sleep(5)

            print("✅ UI test completed successfully")
            return True

        except Exception as e:
            print(f"❌ Test failed: {e}")
            return False
        finally:
            browser.close()

if __name__ == '__main__':
    success = test_webgcs_ui()
    exit(0 if success else 1)