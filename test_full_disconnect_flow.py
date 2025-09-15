#!/usr/bin/env python3
"""
Test the full disconnect functionality when already connected
"""

from playwright.sync_api import sync_playwright
import time

def test_full_disconnect_flow():
    """Test disconnect from already connected state"""
    print("🔄 TESTING FULL DISCONNECT FLOW")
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

            initial_status = page.locator("#connection-status").text_content()
            print(f"Initial status: '{initial_status}'")

            if initial_status.lower() == "connected":
                print("\n📡 STEP 1: Disconnecting from current connection...")
                events_received.clear()

                # Wait for disconnect button to be enabled and click it
                page.wait_for_selector("#disconnect-btn:not([disabled])", timeout=5000)
                page.locator("#disconnect-btn").click()
                time.sleep(3)

                status_after_disconnect = page.locator("#connection-status").text_content()
                print(f"Status after disconnect: '{status_after_disconnect}'")

                disconnect_events = len(events_received)
                print(f"Events received during disconnect: {disconnect_events}")

                print("Disconnect events received:")
                for i, event in enumerate(events_received):
                    print(f"  {i+1}. {event}")

                if status_after_disconnect.lower() == "disconnected":
                    print("✅ Disconnect successful!")

                    # Step 2: Reconnect
                    print("\n🔌 STEP 2: Reconnecting...")
                    events_received.clear()

                    # Wait for connect button to be enabled and click it
                    page.wait_for_selector("#connect-btn:not([disabled])", timeout=5000)
                    page.locator("#connect-btn").click()
                    time.sleep(5)

                    status_after_reconnect = page.locator("#connection-status").text_content()
                    print(f"Status after reconnect: '{status_after_reconnect}'")

                    if status_after_reconnect.lower() == "connected":
                        print("✅ Reconnect successful!")

                        # Step 3: Disconnect again
                        print("\n📡 STEP 3: Disconnecting again to verify...")
                        events_received.clear()

                        page.wait_for_selector("#disconnect-btn:not([disabled])", timeout=5000)
                        page.locator("#disconnect-btn").click()
                        time.sleep(3)

                        final_status = page.locator("#connection-status").text_content()
                        print(f"Final status: '{final_status}'")

                        final_disconnect_events = len(events_received)
                        print(f"Events received during final disconnect: {final_disconnect_events}")

                        if final_status.lower() == "disconnected":
                            print("✅ FULL DISCONNECT FLOW WORKING PERFECTLY!")
                        else:
                            print(f"❌ Final disconnect failed - status is '{final_status}'")
                    else:
                        print(f"❌ Reconnect failed - status is '{status_after_reconnect}'")
                else:
                    print(f"❌ Initial disconnect failed - status is '{status_after_disconnect}'")
            else:
                print(f"⚠️ Starting from disconnected state: '{initial_status}'")
                print("This is fine - just testing connect then disconnect...")

                # Connect first
                print("\n🔌 STEP 1: Connecting...")
                events_received.clear()

                page.wait_for_selector("#connect-btn:not([disabled])", timeout=5000)
                page.locator("#connect-btn").click()
                time.sleep(5)

                status_after_connect = page.locator("#connection-status").text_content()
                print(f"Status after connect: '{status_after_connect}'")

                if status_after_connect.lower() == "connected":
                    print("✅ Connect successful!")

                    # Now disconnect
                    print("\n📡 STEP 2: Disconnecting...")
                    events_received.clear()

                    page.wait_for_selector("#disconnect-btn:not([disabled])", timeout=5000)
                    page.locator("#disconnect-btn").click()
                    time.sleep(3)

                    final_status = page.locator("#connection-status").text_content()
                    print(f"Final status: '{final_status}'")

                    disconnect_events = len(events_received)
                    print(f"Events received during disconnect: {disconnect_events}")

                    print("Disconnect events received:")
                    for i, event in enumerate(events_received):
                        print(f"  {i+1}. {event}")

                    if final_status.lower() == "disconnected":
                        print("✅ CONNECT → DISCONNECT FLOW WORKING PERFECTLY!")
                    else:
                        print(f"❌ Disconnect failed - status is '{final_status}'")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_full_disconnect_flow()