#!/usr/bin/env python3
"""
Detailed test of connection status changes
"""

from playwright.sync_api import sync_playwright
import time

def test_detailed_status():
    """Test with detailed logging"""
    print("🎭 DETAILED CONNECTION STATUS TEST")
    print("="*60)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()
        page.goto("http://localhost:8080", timeout=15000)

        try:
            print("📊 INITIAL STATE:")

            # Check all status elements
            main_status = page.locator("#main-connection-status").text_content()
            navbar_status = page.locator("#connection-status").text_content()
            print(f"   Main Panel: {main_status}")
            print(f"   Navbar: {navbar_status}")

            # Check button states
            connect_disabled = page.locator("#connect-btn").get_attribute("disabled")
            disconnect_disabled = page.locator("#disconnect-btn").get_attribute("disabled")
            print(f"   Connect disabled: {connect_disabled is not None}")
            print(f"   Disconnect disabled: {disconnect_disabled is not None}")

            page.screenshot(path="detailed_before.png")

            print("\n🖱️ CLICKING CONNECT...")
            page.locator("#connect-btn").click()
            time.sleep(5)

            print("📊 AFTER CONNECT:")
            main_status = page.locator("#main-connection-status").text_content()
            navbar_status = page.locator("#connection-status").text_content()
            print(f"   Main Panel: {main_status}")
            print(f"   Navbar: {navbar_status}")

            connect_disabled = page.locator("#connect-btn").get_attribute("disabled")
            disconnect_disabled = page.locator("#disconnect-btn").get_attribute("disabled")
            print(f"   Connect disabled: {connect_disabled is not None}")
            print(f"   Disconnect disabled: {disconnect_disabled is not None}")

            page.screenshot(path="detailed_connected.png")

            print("\n🖱️ CLICKING DISCONNECT...")
            page.locator("#disconnect-btn").click()
            time.sleep(3)

            print("📊 AFTER DISCONNECT:")
            main_status = page.locator("#main-connection-status").text_content()
            navbar_status = page.locator("#connection-status").text_content()
            print(f"   Main Panel: {main_status}")
            print(f"   Navbar: {navbar_status}")

            connect_disabled = page.locator("#connect-btn").get_attribute("disabled")
            disconnect_disabled = page.locator("#disconnect-btn").get_attribute("disabled")
            print(f"   Connect disabled: {connect_disabled is not None}")
            print(f"   Disconnect disabled: {disconnect_disabled is not None}")

            page.screenshot(path="detailed_disconnected.png")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_detailed_status()