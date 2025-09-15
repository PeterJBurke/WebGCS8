#!/usr/bin/env python3
"""
Debug disconnect events to see what's actually happening
"""

from playwright.sync_api import sync_playwright
import time

def debug_disconnect_events():
    """Debug disconnect event handling"""
    print("🔍 DEBUGGING DISCONNECT EVENTS")
    print("=" * 50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        # Capture console logs
        page.on("console", lambda msg: print(f"🖥️ CONSOLE: {msg.text}"))

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(2)

            print("\n📊 Initial state check...")
            connect_btn = page.locator("#connect-btn")
            disconnect_btn = page.locator("#disconnect-btn")
            status = page.locator("#connection-status")

            initial_status = status.text_content()
            print(f"Initial status: '{initial_status}'")
            print(f"Connect button disabled: {connect_btn.get_attribute('disabled') is not None}")
            print(f"Disconnect button disabled: {disconnect_btn.get_attribute('disabled') is not None}")

            # If not connected, connect first
            if initial_status != "Connected":
                print("\n🔌 Attempting to connect...")
                if connect_btn.get_attribute('disabled') is None:
                    connect_btn.click()
                    time.sleep(5)

                    post_connect_status = status.text_content()
                    print(f"Status after connect: '{post_connect_status}'")

            # Now test disconnect
            print("\n🔌 Testing disconnect...")
            disconnect_disabled = disconnect_btn.get_attribute('disabled') is not None

            if not disconnect_disabled:
                print("Disconnect button enabled - clicking...")

                # Add JavaScript event listener to capture WebSocket events
                page.evaluate("""
                    window.disconnectEvents = [];
                    if (window.socket && window.socket.emit) {
                        window.originalEmit = window.socket.emit;
                        window.socket.emit = function(event, data) {
                            console.log('🚀 EMIT:', event, data);
                            window.disconnectEvents.push({type: 'emit', event: event, data: data});
                            return window.originalEmit.call(this, event, data);
                        };
                    }
                """)

                # Click disconnect
                disconnect_btn.click()
                print("Disconnect button clicked")

                # Wait and check for events multiple times
                for i in range(3):
                    time.sleep(2)
                    current_status = status.text_content()
                    print(f"Status check {i+1}: '{current_status}'")

                    # Get captured events
                    events = page.evaluate("window.disconnectEvents || []")
                    if events:
                        break

                print(f"\n📋 Captured {len(events)} events:")
                for event in events:
                    print(f"  {event['type'].upper()}: {event['event']} - {event.get('data', '')}")

                # Check final status
                final_status = status.text_content()
                print(f"\nFinal status: '{final_status}'")
                print(f"Connect button disabled: {connect_btn.get_attribute('disabled') is not None}")
                print(f"Disconnect button disabled: {disconnect_btn.get_attribute('disabled') is not None}")

                # Force trigger the updateConnectionStatus to see if it works
                print("\n🔧 Testing manual status update...")
                page.evaluate("window.webgcs.updateConnectionStatus('disconnected')")
                time.sleep(1)
                manual_status = status.text_content()
                print(f"Status after manual update: '{manual_status}'")

            else:
                print("Disconnect button is disabled - cannot test disconnect")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            time.sleep(2)
            browser.close()

if __name__ == '__main__':
    debug_disconnect_events()