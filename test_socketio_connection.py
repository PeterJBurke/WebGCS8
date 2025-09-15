#!/usr/bin/env python3
"""
Test SocketIO connection and event handling
"""

from playwright.sync_api import sync_playwright
import time

def test_socketio_connection():
    """Test if SocketIO events are working at all"""
    print("🔌 TESTING SOCKETIO CONNECTION")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # Track all events
        def handle_console(msg):
            if any(keyword in msg.text for keyword in ["SocketIO", "event", "emit", "received"]):
                print(f"🟦 {msg.text}")

        page.on("console", handle_console)

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)

            print("\n🔗 Testing connect event...")
            page.locator("#connect-btn").click()
            time.sleep(3)

            print("\n📡 Testing disconnect event...")
            page.locator("#disconnect-btn").click()
            time.sleep(2)

            print("\n✅ Test completed - check events above")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_socketio_connection()
