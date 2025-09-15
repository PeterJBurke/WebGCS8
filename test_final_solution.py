#!/usr/bin/env python3
"""
Test the final heartbeat-based disconnect detection solution
"""

from playwright.sync_api import sync_playwright
import time

def test_final_solution():
    """Test the complete connect -> disconnect cycle with heartbeat monitoring"""
    print("🎯 TESTING FINAL HEARTBEAT-BASED DISCONNECT SOLUTION")
    print("="*60)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # Capture ALL console messages
        def handle_console(msg):
            print(f"🟦 [{msg.type}] {msg.text}")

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
            print("\n🖱️ Step 1: Testing Connect...")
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

                # Test Disconnect
                print("\n🖱️ Step 2: Testing Disconnect...")
                page.locator("#disconnect-btn").click()

                # Wait for heartbeat timeout detection (should detect within 8 seconds)
                print("⏱️ Waiting for heartbeat timeout detection (up to 10 seconds)...")
                for i in range(10):
                    time.sleep(1)
                    current_status = page.locator("#connection-status").text_content()
                    print(f"   After {i+1}s: Status = '{current_status}'")

                    if current_status.lower() == "disconnected":
                        print(f"\n🎉 SUCCESS! Disconnect detected after {i+1} seconds!")
                        break
                else:
                    print(f"\n❌ TIMEOUT: Status still '{current_status}' after 10 seconds")

                # Final verification
                print("\n📊 FINAL STATE:")
                final_status = page.locator("#connection-status").text_content()
                connect_disabled = page.locator("#connect-btn").get_attribute("disabled")
                disconnect_disabled = page.locator("#disconnect-btn").get_attribute("disabled")

                print(f"   Status: '{final_status}'")
                print(f"   Connect disabled: {connect_disabled is not None}")
                print(f"   Disconnect disabled: {disconnect_disabled is not None}")

                if (final_status.lower() == "disconnected" and
                    connect_disabled is None and
                    disconnect_disabled is not None):
                    print("\n🏆 COMPLETE SUCCESS! The disconnect functionality is now working perfectly!")
                    print("✅ Status updates correctly")
                    print("✅ Button states update correctly")
                    print("✅ Heartbeat-based detection works")
                else:
                    print("\n❌ Some issues remain:")
                    if final_status.lower() != "disconnected":
                        print(f"   - Status should be 'Disconnected' but is '{final_status}'")
                    if connect_disabled is not None:
                        print("   - Connect button should be enabled")
                    if disconnect_disabled is None:
                        print("   - Disconnect button should be disabled")
            else:
                print(f"\n❌ ISSUE: Connect failed, status is '{status}'")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_final_solution()