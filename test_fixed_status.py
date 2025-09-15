#!/usr/bin/env python3
"""
Test the fixed status functionality using just navbar status
"""

from playwright.sync_api import sync_playwright
import time

def test_fixed_status():
    """Test with the existing navbar status"""
    print("🎭 TESTING FIXED STATUS (Navbar Only)")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        try:
            page.goto("http://localhost:8080", timeout=15000)
            print("✅ Page loaded")

            # Check initial state
            print("\n📊 INITIAL STATE:")
            navbar_status = page.locator("#connection-status").text_content()
            print(f"   Navbar Status: '{navbar_status}'")

            connect_disabled = page.locator("#connect-btn").get_attribute("disabled")
            disconnect_disabled = page.locator("#disconnect-btn").get_attribute("disabled")
            print(f"   Connect disabled: {connect_disabled is not None}")
            print(f"   Disconnect disabled: {disconnect_disabled is not None}")

            page.screenshot(path="fixed_initial.png")

            # Test Connect
            print("\n🖱️ CLICKING CONNECT...")
            page.locator("#connect-btn").click()
            time.sleep(5)

            print("📊 AFTER CONNECT:")
            navbar_status = page.locator("#connection-status").text_content()
            print(f"   Navbar Status: '{navbar_status}'")

            connect_disabled = page.locator("#connect-btn").get_attribute("disabled")
            disconnect_disabled = page.locator("#disconnect-btn").get_attribute("disabled")
            print(f"   Connect disabled: {connect_disabled is not None}")
            print(f"   Disconnect disabled: {disconnect_disabled is not None}")

            page.screenshot(path="fixed_connected.png")

            # Test Disconnect
            print("\n🖱️ CLICKING DISCONNECT...")
            page.locator("#disconnect-btn").click()
            time.sleep(3)

            print("📊 AFTER DISCONNECT:")
            navbar_status = page.locator("#connection-status").text_content()
            print(f"   Navbar Status: '{navbar_status}'")

            connect_disabled = page.locator("#connect-btn").get_attribute("disabled")
            disconnect_disabled = page.locator("#disconnect-btn").get_attribute("disabled")
            print(f"   Connect disabled: {connect_disabled is not None}")
            print(f"   Disconnect disabled: {disconnect_disabled is not None}")

            page.screenshot(path="fixed_disconnected.png")

            # Check if disconnect worked
            if navbar_status.lower() == "disconnected":
                print("\n✅ SUCCESS: Disconnect functionality is now working!")
            else:
                print(f"\n❌ ISSUE: Status is still '{navbar_status}' after disconnect")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_fixed_status()