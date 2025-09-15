#!/usr/bin/env python3
"""
Test to see what console output we get when clicking disconnect
"""

from playwright.sync_api import sync_playwright
import time

def test_console_output():
    """Test with detailed console monitoring"""
    print("🎧 MONITORING CONSOLE OUTPUT")
    print("="*50)

    console_messages = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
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
            time.sleep(2)

            print("\n🖱️ Clicking Connect...")
            page.locator("#connect-btn").click()
            time.sleep(3)

            status = page.locator("#connection-status").text_content()
            print(f"\nStatus after connect: '{status}'")

            print("\n📋 Console messages so far:")
            for i, msg in enumerate(console_messages):
                print(f"  {i+1}. {msg}")

            # Clear console messages to focus on disconnect
            console_messages.clear()

            print("\n🖱️ Now clicking Disconnect...")
            page.locator("#disconnect-btn").click()
            time.sleep(3)

            final_status = page.locator("#connection-status").text_content()
            print(f"\nStatus after disconnect: '{final_status}'")

            print("\n📋 Console messages during disconnect:")
            if console_messages:
                for i, msg in enumerate(console_messages):
                    print(f"  {i+1}. {msg}")
            else:
                print("  ⚠️ NO CONSOLE MESSAGES during disconnect!")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_console_output()