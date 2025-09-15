#!/usr/bin/env python3
"""
Debug console messages to see connection_status events
"""

from playwright.sync_api import sync_playwright
import time

def test_console_debug():
    """Monitor all console messages"""
    print("🎧 MONITORING ALL CONSOLE MESSAGES")
    print("="*50)

    console_messages = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        # Capture ALL console messages
        def handle_console(msg):
            message = f"[{msg.type}] {msg.text}"
            console_messages.append(message)
            print(f"🟦 {message}")

        page.on("console", handle_console)

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)

            print("\n📋 Console messages during page load:")
            for i, msg in enumerate(console_messages):
                print(f"  {i+1}. {msg}")

            status = page.locator("#connection-status").text_content()
            print(f"\nCurrent status: '{status}'")

            # If disconnected, connect first to test disconnect
            if status.lower() == "disconnected":
                console_messages.clear()
                print("\n🖱️ Connecting first...")
                page.locator("#connect-btn").click()
                time.sleep(5)

                print("\n📋 Console messages during connect:")
                for i, msg in enumerate(console_messages):
                    print(f"  {i+1}. {msg}")

            # Now test disconnect
            console_messages.clear()
            print("\n🖱️ Testing disconnect...")
            page.locator("#disconnect-btn").click()
            time.sleep(5)

            print("\n📋 Console messages during disconnect:")
            if console_messages:
                for i, msg in enumerate(console_messages):
                    print(f"  {i+1}. {msg}")
            else:
                print("  ⚠️ NO console messages during disconnect!")

            final_status = page.locator("#connection-status").text_content()
            print(f"\nFinal status: '{final_status}'")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_console_debug()