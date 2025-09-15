#!/usr/bin/env python3
"""
Test Connect button functionality using Playwright MCP
"""

from playwright.sync_api import sync_playwright
import time

def test_connect_button():
    """Use Playwright MCP to click Connect button and observe results"""
    print("🎭 PLAYWRIGHT MCP: Testing Connect Button")
    print("="*60)

    with sync_playwright() as p:
        print("🚀 Launching browser...")
        browser = p.chromium.launch(headless=False, slow_mo=1000)

        try:
            page = browser.new_page()
            page.set_viewport_size({"width": 1920, "height": 1080})

            print("🌐 Navigating to http://localhost:8080...")
            page.goto("http://localhost:8080", timeout=30000)

            print("✅ Page loaded successfully")

            # Check current connection status
            print("\n🔍 Checking initial state...")

            # Look for connection status indicator
            status_elements = page.locator(".connection-status, #connection-status, .status")
            if status_elements.count() > 0:
                initial_status = status_elements.first.text_content()
                print(f"📊 Initial connection status: '{initial_status}'")
            else:
                print("📊 No specific connection status element found")

            # Check IP and Port values
            ip_input = page.locator("#drone-ip")
            port_input = page.locator("#drone-port")

            if ip_input.count() > 0:
                ip_value = ip_input.input_value()
                print(f"📡 IP field value: {ip_value}")

            if port_input.count() > 0:
                port_value = port_input.input_value()
                print(f"🔌 Port field value: {port_value}")

            # Find and click Connect button
            print("\n🖱️  Looking for Connect button...")
            connect_btn = page.locator("#connect-btn, button:has-text('Connect')")

            if connect_btn.count() > 0:
                print("✅ Connect button found")

                # Take screenshot before clicking
                page.screenshot(path="before_connect.png")
                print("📸 Screenshot taken before clicking Connect")

                print("🖱️  Clicking Connect button...")
                connect_btn.click()

                # Wait and observe changes
                print("⏱️  Waiting 5 seconds to observe changes...")
                time.sleep(5)

                # Check for status changes
                print("\n🔍 Checking for changes after Connect click...")

                # Look for connection status again
                if status_elements.count() > 0:
                    new_status = status_elements.first.text_content()
                    print(f"📊 New connection status: '{new_status}'")

                # Look for any error messages or alerts
                alerts = page.locator(".alert, .error, .warning")
                if alerts.count() > 0:
                    for i in range(alerts.count()):
                        alert_text = alerts.nth(i).text_content()
                        print(f"⚠️  Alert/Error message: '{alert_text}'")

                # Look for heartbeat indicators
                heartbeat_elements = page.locator(".heartbeat, #heartbeat-counter, .pulse")
                if heartbeat_elements.count() > 0:
                    for i in range(heartbeat_elements.count()):
                        heartbeat_text = heartbeat_elements.nth(i).text_content()
                        print(f"❤️  Heartbeat indicator: '{heartbeat_text}'")

                # Check if any modals appeared
                modals = page.locator(".modal, [role='dialog']")
                if modals.count() > 0:
                    print(f"🔔 {modals.count()} modal(s) appeared")
                    for i in range(modals.count()):
                        modal_text = modals.nth(i).text_content()
                        print(f"📋 Modal content: '{modal_text[:100]}...'")

                # Take screenshot after clicking
                page.screenshot(path="after_connect.png")
                print("📸 Screenshot taken after clicking Connect")

                # Wait a bit more to see if heartbeats start
                print("⏱️  Waiting 10 more seconds for potential heartbeats...")
                time.sleep(10)

                # Final status check
                if status_elements.count() > 0:
                    final_status = status_elements.first.text_content()
                    print(f"📊 Final connection status: '{final_status}'")

                print("✅ Connect button test completed")

            else:
                print("❌ Connect button not found")

        except Exception as e:
            print(f"❌ Test failed: {e}")
            page.screenshot(path="error_screenshot.png")

        finally:
            print("🔚 Closing browser...")
            browser.close()

if __name__ == '__main__':
    test_connect_button()