#!/usr/bin/env python3
"""
Test fresh connect to see if heartbeats are received
"""

from playwright.sync_api import sync_playwright
import time

def test_fresh_connect():
    """Test fresh connect from disconnected state"""
    print("🔌 TESTING FRESH CONNECT")
    print("="*40)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        console_messages = []

        def handle_console(msg):
            message = f"[{msg.type}] {msg.text}"
            console_messages.append(message)
            print(f"🟦 {message}")

        page.on("console", handle_console)

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(2)

            status = page.locator("#connection-status").text_content()
            print(f"Initial status: '{status}'")

            # If already connected from previous session, disconnect first
            if status.lower() == "connected":
                print("Already connected, disconnecting first...")
                page.locator("#disconnect-btn").click()
                time.sleep(3)

            # Clear console log
            console_messages.clear()

            print("\n🖱️ Clicking Connect from clean state...")
            page.locator("#connect-btn").click()

            print("⏱️ Waiting 10 seconds for heartbeats...")
            time.sleep(10)

            print("\n📋 Console messages during connect:")
            if console_messages:
                for i, msg in enumerate(console_messages):
                    print(f"  {i+1}. {msg}")
            else:
                print("  ⚠️ NO console messages!")

            final_status = page.locator("#connection-status").text_content()
            print(f"\nFinal status: '{final_status}'")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_fresh_connect()