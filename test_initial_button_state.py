#!/usr/bin/env python3
"""
Test the initial button states on a fresh page load
"""

from playwright.sync_api import sync_playwright
import time

def test_initial_button_state():
    """Test initial button states on fresh page load"""
    print("🔍 TESTING INITIAL BUTTON STATES")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(2)  # Short wait for page to load

            # Check initial button states immediately after page load
            print("\n🔧 Checking initial button states...")

            # ARM button
            arm_disabled = page.locator("#arm-btn").get_attribute("disabled")
            print(f"ARM button disabled: {arm_disabled is not None}")

            # GO TO button
            goto_disabled = page.locator("#goto-btn").get_attribute("disabled")
            print(f"GO TO button disabled: {goto_disabled is not None}")

            # Flight mode selector
            flight_mode_disabled = page.locator("#flight-mode").get_attribute("disabled")
            print(f"Flight mode disabled: {flight_mode_disabled is not None}")

            # Connection status
            status = page.locator("#connection-status").text_content()
            print(f"Connection status: '{status}'")

            # Wait a bit longer and check again to see if JavaScript changes anything
            print("\n⏳ Waiting 5 seconds and checking again...")
            time.sleep(5)

            arm_disabled2 = page.locator("#arm-btn").get_attribute("disabled")
            goto_disabled2 = page.locator("#goto-btn").get_attribute("disabled")
            flight_mode_disabled2 = page.locator("#flight-mode").get_attribute("disabled")
            status2 = page.locator("#connection-status").text_content()

            print(f"ARM button disabled (after 5s): {arm_disabled2 is not None}")
            print(f"GO TO button disabled (after 5s): {goto_disabled2 is not None}")
            print(f"Flight mode disabled (after 5s): {flight_mode_disabled2 is not None}")
            print(f"Connection status (after 5s): '{status2}'")

            # Check if states changed
            if arm_disabled != arm_disabled2:
                print("⚠️ ARM button state CHANGED!")
            if goto_disabled != goto_disabled2:
                print("⚠️ GO TO button state CHANGED!")
            if flight_mode_disabled != flight_mode_disabled2:
                print("⚠️ Flight mode state CHANGED!")
            if status != status2:
                print(f"⚠️ Connection status CHANGED from '{status}' to '{status2}'!")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_initial_button_state()