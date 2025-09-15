#!/usr/bin/env python3
"""
Simple Playwright test to click Connect button
"""

from playwright.sync_api import sync_playwright
import time

def test_connect_click():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        try:
            print("🌐 Loading website...")
            page.goto("http://localhost:8080", wait_until="domcontentloaded", timeout=15000)

            print("✅ Website loaded!")

            # Take initial screenshot
            page.screenshot(path="initial_state.png")
            print("📸 Initial screenshot saved")

            # Find IP and port values
            ip_value = page.locator("#drone-ip").input_value()
            port_value = page.locator("#drone-port").input_value()
            print(f"📡 Connection details: {ip_value}:{port_value}")

            # Click Connect button
            print("🖱️ Clicking Connect button...")
            page.locator("#connect-btn").click()

            # Wait a moment
            time.sleep(3)

            # Take screenshot after click
            page.screenshot(path="after_connect_click.png")
            print("📸 After-click screenshot saved")

            # Check for any status changes
            try:
                status_text = page.locator(".connection-status, .status").first.text_content()
                print(f"📊 Status: {status_text}")
            except:
                print("📊 No status element found")

            # Look for heartbeat counter
            try:
                heartbeat = page.locator("#heartbeat-counter, .heartbeat").first.text_content()
                print(f"❤️ Heartbeat: {heartbeat}")
            except:
                print("❤️ No heartbeat counter found")

            print("✅ Test completed - check screenshots for results")

        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            browser.close()

if __name__ == '__main__':
    test_connect_click()