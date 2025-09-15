#!/usr/bin/env python3
"""
Test basic SocketIO connectivity
"""

from playwright.sync_api import sync_playwright
import time

def test_socketio_basic():
    """Test basic SocketIO functionality"""
    print("🔌 TESTING BASIC SOCKETIO CONNECTIVITY")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        # Capture ALL console messages
        def handle_console(msg):
            print(f"🟦 [{msg.type}] {msg.text}")

        page.on("console", handle_console)

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(2)

            # Test if SocketIO is available
            socketio_available = page.evaluate("() => typeof io !== 'undefined'")
            print(f"SocketIO available: {socketio_available}")

            # Test if WebGCS class exists
            webgcs_available = page.evaluate("() => typeof window.webgcs !== 'undefined'")
            print(f"WebGCS instance available: {webgcs_available}")

            if webgcs_available:
                # Test if socket exists
                socket_exists = page.evaluate("() => window.webgcs && window.webgcs.socket ? true : false")
                print(f"Socket exists: {socket_exists}")

                if socket_exists:
                    # Test if socket is connected
                    socket_connected = page.evaluate("() => window.webgcs.socket.connected")
                    print(f"Socket connected: {socket_connected}")

                    # Test manual emission
                    print("\n🧪 Testing manual event emission...")
                    page.evaluate("() => { console.log('About to emit test event'); window.webgcs.socket.emit('test_event', {message: 'hello'}); }")

            time.sleep(2)

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_socketio_basic()