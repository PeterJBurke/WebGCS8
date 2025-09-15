#!/usr/bin/env python3
"""
Test the proper connect->disconnect flow
"""

from playwright.sync_api import sync_playwright
import time

def test_connect_then_disconnect():
    """Test connecting first, then disconnecting"""
    print("🔄 TESTING CONNECT → DISCONNECT FLOW")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # Capture events
        events_received = []

        def handle_console(msg):
            if "Received" in msg.text and ("connection_status" in msg.text or "drone_connect_response" in msg.text):
                events_received.append(msg.text)
                print(f"🟦 EVENT: {msg.text}")
            elif any(keyword in msg.text for keyword in ["clicked", "emitted", "Updating connection status"]):
                print(f"🟦 ACTION: {msg.text}")

        page.on("console", handle_console)

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)

            # Step 1: Connect to drone
            print("\n🔌 STEP 1: Connecting to drone...")
            events_received.clear()

            page.locator("#connect-btn").click()
            time.sleep(5)  # Wait for connection to establish

            status_after_connect = page.locator("#connection-status").text_content()
            print(f"Status after connect: '{status_after_connect}'")

            connect_events = len(events_received)
            print(f"Events received during connect: {connect_events}")

            if status_after_connect.lower() == "connected":
                print("✅ Connection successful!")

                # Step 2: Disconnect from drone
                print("\n📡 STEP 2: Disconnecting from drone...")
                events_received.clear()

                page.locator("#disconnect-btn").click()
                time.sleep(3)  # Wait for disconnect to process

                status_after_disconnect = page.locator("#connection-status").text_content()
                print(f"Status after disconnect: '{status_after_disconnect}'")

                disconnect_events = len(events_received)
                print(f"Events received during disconnect: {disconnect_events}")

                print("\nDisconnect events received:")
                for i, event in enumerate(events_received):
                    print(f"  {i+1}. {event}")

                if status_after_disconnect.lower() == "disconnected":
                    print("✅ Disconnect successful!")
                    print("✅ CONNECT → DISCONNECT FLOW WORKING CORRECTLY")
                else:
                    print(f"❌ Disconnect failed - status is '{status_after_disconnect}'")

            else:
                print(f"❌ Connection failed - status is '{status_after_connect}'")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_connect_then_disconnect()