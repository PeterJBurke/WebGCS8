#!/usr/bin/env python3
"""
Test full connect -> disconnect cycle
"""

from playwright.sync_api import sync_playwright
import time

def test_full_cycle():
    """Test connect then disconnect"""
    print("🔄 TESTING FULL CONNECT -> DISCONNECT CYCLE")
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
            time.sleep(3)

            # Check initial state
            print("\n📊 INITIAL STATE:")
            status = page.locator("#connection-status").text_content()
            print(f"   Status: '{status}'")

            # Test Connect
            print("\n🖱️ Clicking Connect...")
            page.locator("#connect-btn").click()
            time.sleep(5)

            print("\n📊 AFTER CONNECT:")
            status = page.locator("#connection-status").text_content()
            print(f"   Status: '{status}'")

            connect_disabled = page.locator("#connect-btn").get_attribute("disabled")
            disconnect_disabled = page.locator("#disconnect-btn").get_attribute("disabled")
            print(f"   Connect disabled: {connect_disabled is not None}")
            print(f"   Disconnect disabled: {disconnect_disabled is not None}")

            if status.lower() == "connected":
                print("✅ Connect worked!")

                # Now test disconnect
                print("\n🖱️ Clicking Disconnect...")
                page.locator("#disconnect-btn").click()
                time.sleep(3)

                print("\n📊 AFTER DISCONNECT:")
                final_status = page.locator("#connection-status").text_content()
                print(f"   Status: '{final_status}'")

                connect_disabled = page.locator("#connect-btn").get_attribute("disabled")
                disconnect_disabled = page.locator("#disconnect-btn").get_attribute("disabled")
                print(f"   Connect disabled: {connect_disabled is not None}")
                print(f"   Disconnect disabled: {disconnect_disabled is not None}")

                if final_status.lower() == "disconnected":
                    print("\n🎉 SUCCESS: Full cycle works! Connect and Disconnect both work correctly!")
                else:
                    print(f"\n❌ ISSUE: After disconnect, status should be 'Disconnected' but is '{final_status}'")
            else:
                print(f"\n❌ ISSUE: Connect failed, status is '{status}'")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_full_cycle()