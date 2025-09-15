#!/usr/bin/env python3
"""
Debug disconnect functionality with console logging
"""

from playwright.sync_api import sync_playwright
import time

def debug_disconnect():
    """Debug disconnect with console monitoring"""
    print("🔧 DEBUGGING DISCONNECT FUNCTIONALITY")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # Listen for console messages
        def handle_console(msg):
            print(f"🟦 CONSOLE: {msg.text}")

        page.on("console", handle_console)

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            print("✅ Page loaded")

            # Wait a moment for page to fully initialize
            time.sleep(2)

            # Check if SocketIO is connected
            print("\n🔍 Checking SocketIO connection...")
            socket_connected = page.evaluate("""
                () => {
                    if (window.webgcs && window.webgcs.socket) {
                        return window.webgcs.socket.connected;
                    }
                    return false;
                }
            """)
            print(f"SocketIO connected: {socket_connected}")

            # Check initial status
            status = page.locator("#connection-status").text_content()
            print(f"Initial status: {status}")

            # Click connect and wait
            print("\n🖱️ Clicking Connect...")
            page.locator("#connect-btn").click()
            time.sleep(5)

            # Check after connect
            status = page.locator("#connection-status").text_content()
            print(f"Status after connect: {status}")

            # Now test disconnect with detailed monitoring
            print("\n🖱️ Clicking Disconnect (with monitoring)...")

            # Add a manual event listener to debug
            page.evaluate("""
                () => {
                    const btn = document.getElementById('disconnect-btn');
                    console.log('Disconnect button element:', btn);
                    console.log('Disconnect button disabled:', btn.disabled);
                    console.log('Disconnect button onclick:', btn.onclick);
                }
            """)

            # Click disconnect
            page.locator("#disconnect-btn").click()

            # Wait and check
            time.sleep(3)

            status = page.locator("#connection-status").text_content()
            print(f"Status after disconnect: {status}")

            # Check if disconnect event was sent
            print("\n🔍 Checking if disconnect was sent...")
            disconnect_sent = page.evaluate("""
                () => {
                    // Try to manually emit disconnect to test
                    if (window.webgcs && window.webgcs.socket) {
                        console.log('Manually emitting disconnect...');
                        window.webgcs.socket.emit('drone_disconnect');
                        return true;
                    }
                    return false;
                }
            """)
            print(f"Manual disconnect sent: {disconnect_sent}")

            # Wait to see if manual disconnect works
            time.sleep(3)

            final_status = page.locator("#connection-status").text_content()
            print(f"Final status: {final_status}")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    debug_disconnect()