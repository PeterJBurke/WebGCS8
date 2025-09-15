#!/usr/bin/env python3
"""
Test when drone is already connected (which seems to be the case)
"""

from playwright.sync_api import sync_playwright
import time

def test_already_connected():
    """Test disconnect when drone is already connected"""
    print("🔗 TESTING ALREADY CONNECTED SCENARIO")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # Listen for console messages
        def handle_console(msg):
            print(f"🟦 CONSOLE: {msg.text}")

        page.on("console", handle_console)

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)  # Wait for SocketIO and status updates

            # Check initial state
            print("\n📊 INITIAL STATE:")
            status = page.locator("#connection-status").text_content()
            print(f"   Status: '{status}'")

            connect_disabled = page.locator("#connect-btn").get_attribute("disabled")
            disconnect_disabled = page.locator("#disconnect-btn").get_attribute("disabled")
            print(f"   Connect disabled: {connect_disabled is not None}")
            print(f"   Disconnect disabled: {disconnect_disabled is not None}")

            # If already connected, test disconnect
            if connect_disabled is not None and disconnect_disabled is None:
                print("\n✅ Drone appears to be already connected - testing disconnect...")
                print("🖱️ Clicking Disconnect...")
                page.locator("#disconnect-btn").click()
                time.sleep(3)

                # Check after disconnect
                print("\n📊 AFTER DISCONNECT:")
                final_status = page.locator("#connection-status").text_content()
                print(f"   Status: '{final_status}'")

                connect_disabled = page.locator("#connect-btn").get_attribute("disabled")
                disconnect_disabled = page.locator("#disconnect-btn").get_attribute("disabled")
                print(f"   Connect disabled: {connect_disabled is not None}")
                print(f"   Disconnect disabled: {disconnect_disabled is not None}")

                if final_status.lower() == "disconnected":
                    print("\n🎉 SUCCESS: Disconnect worked!")
                else:
                    print(f"\n❌ ISSUE: Status should be 'Disconnected' but is '{final_status}'")

            else:
                print("\n🔍 Not in expected connected state, checking what's happening...")
                print(f"   Connect disabled: {connect_disabled is not None}")
                print(f"   Disconnect disabled: {disconnect_disabled is not None}")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_already_connected()