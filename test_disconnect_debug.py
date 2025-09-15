#!/usr/bin/env python3
"""
Debug disconnect functionality - monitor server logs during disconnect
"""

from playwright.sync_api import sync_playwright
import time

def test_disconnect_debug():
    """Test disconnect with detailed debugging"""
    print("🔍 DEBUGGING DISCONNECT FUNCTIONALITY")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # Capture ALL console messages
        def handle_console(msg):
            print(f"🟦 CLIENT: [{msg.type}] {msg.text}")

        page.on("console", handle_console)

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)

            print("\n🔌 Step 1: Connect to drone...")
            page.locator("#connect-btn").click()
            time.sleep(5)

            status = page.locator("#connection-status").text_content()
            print(f"Status after connect: '{status}'")

            if status.lower() == "connected":
                print("✅ Connected successfully")

                print("\n🔌 Step 2: Click disconnect and monitor...")

                # Monitor for any network requests during disconnect
                def handle_request(request):
                    print(f"🌐 CLIENT REQUEST: {request.method} {request.url}")

                def handle_response(response):
                    print(f"🌐 SERVER RESPONSE: {response.status} {response.url}")

                page.on("request", handle_request)
                page.on("response", handle_response)

                print("Clicking disconnect button...")
                page.locator("#disconnect-btn").click()

                print("Waiting 3 seconds to observe events...")
                time.sleep(3)

                # Check if disconnect actually happened on server side
                status_after_disconnect = page.locator("#connection-status").text_content()
                print(f"Status after disconnect: '{status_after_disconnect}'")

                # Check server-side logs by looking at heartbeat activity
                print("\n📡 Monitoring heartbeat activity...")

                # Refresh the page to see if we're still connected
                print("Refreshing page to test actual connection state...")
                page.reload()
                time.sleep(3)

                status_after_reload = page.locator("#connection-status").text_content()
                print(f"Status after page reload: '{status_after_reload}'")

                if status_after_reload.lower() == "connected":
                    print("❌ Still connected - disconnect didn't work")
                else:
                    print("✅ Actually disconnected - UI update issue")

            else:
                print("❌ Connection failed, can't test disconnect")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_disconnect_debug()
