#!/usr/bin/env python3
"""
Test specifically for disconnect event handling
"""

from playwright.sync_api import sync_playwright
import time

def test_disconnect_events():
    """Test disconnect event handling specifically"""
    print("📡 TESTING DISCONNECT EVENT HANDLING")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # Track all SocketIO events
        events_received = []

        def handle_console(msg):
            if "Received" in msg.text and "event" in msg.text:
                events_received.append(msg.text)
                print(f"🟦 EVENT: {msg.text}")
            elif "drone_connect_response" in msg.text:
                events_received.append(msg.text)
                print(f"🟦 RESPONSE: {msg.text}")
            elif any(keyword in msg.text for keyword in ["clicked", "emitted", "updating"]):
                print(f"🟦 ACTION: {msg.text}")

        page.on("console", handle_console)

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)

            print("\n🔌 Connecting...")
            page.locator("#connect-btn").click()
            time.sleep(3)

            status = page.locator("#connection-status").text_content()
            print(f"Status after connect: '{status}'")

            if status.lower() == "connected":
                print("\n📡 Clearing event log and testing disconnect...")
                events_received.clear()

                print("Clicking disconnect...")
                page.locator("#disconnect-btn").click()
                
                print("Waiting 5 seconds for events...")
                time.sleep(5)

                print(f"\n📋 Events received during disconnect:")
                for i, event in enumerate(events_received):
                    print(f"  {i+1}. {event}")

                if not events_received:
                    print("  ❌ NO EVENTS RECEIVED!")

                # Check final status
                final_status = page.locator("#connection-status").text_content()
                print(f"\nFinal status: '{final_status}'")

                # Check if we received the specific events we expect
                drone_response_received = any("drone_connect_response" in event for event in events_received)
                connection_status_received = any("connection_status" in event for event in events_received)

                print(f"\nEvent Analysis:")
                print(f"  drone_connect_response received: {drone_response_received}")
                print(f"  connection_status received: {connection_status_received}")

                if drone_response_received and final_status.lower() == "disconnected":
                    print("  ✅ All events working correctly")
                elif drone_response_received and final_status.lower() != "disconnected":
                    print("  ⚠️ Events received but UI not updated")
                else:
                    print("  ❌ Events not received - server issue")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_disconnect_events()
