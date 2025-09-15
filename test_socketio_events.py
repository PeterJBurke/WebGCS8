#!/usr/bin/env python3
"""
Test SocketIO event registration and verify if disconnect event is properly registered
"""

from playwright.sync_api import sync_playwright
import time

def test_socketio_events():
    """Test if SocketIO events are properly registered"""
    print("🔍 TESTING SOCKETIO EVENT REGISTRATION")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # Capture ALL console messages
        events_received = []

        def handle_console(msg):
            print(f"🟦 CONSOLE: [{msg.type}] {msg.text}")
            if "Received" in msg.text and "event" in msg.text:
                events_received.append(msg.text)

        page.on("console", handle_console)

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)

            print("\n🔌 Step 1: Testing basic SocketIO connection...")

            # Check if SocketIO object is available
            socketio_available = page.evaluate("() => typeof io !== 'undefined'")
            print(f"SocketIO library available: {socketio_available}")

            # Check if our socket connection exists
            socket_exists = page.evaluate("() => window.webgcs && window.webgcs.socket !== undefined")
            print(f"WebGCS socket object exists: {socket_exists}")

            if socket_exists:
                # Check socket connection state
                connected = page.evaluate("() => window.webgcs.socket.connected")
                print(f"Socket connected: {connected}")

                print("\n🔧 Step 2: Testing event emission...")

                # Test a simple event first - emit a test event to see if ANY custom events work
                print("Testing custom test event...")
                page.evaluate("""
                    console.log('About to emit test_event');
                    window.webgcs.socket.emit('test_event', {message: 'test'});
                    console.log('test_event emitted');
                """)
                time.sleep(2)

                print("\n📡 Step 3: Testing drone_disconnect event...")

                # Clear events and test disconnect
                events_received.clear()

                print("Emitting drone_disconnect event directly...")
                page.evaluate("""
                    console.log('About to emit drone_disconnect event');
                    window.webgcs.socket.emit('drone_disconnect');
                    console.log('drone_disconnect event emitted');
                """)

                print("Waiting 3 seconds for server response...")
                time.sleep(3)

                print(f"\nEvents received: {len(events_received)}")
                for event in events_received:
                    print(f"  - {event}")

                # Check if server even has registered event handlers
                print("\n🔧 Step 4: Checking if event reached server...")

                # Test with a connect event to see if other events work
                print("Testing drone_connect event for comparison...")
                page.evaluate("""
                    console.log('Testing drone_connect event');
                    window.webgcs.socket.emit('drone_connect', {ip: '172.233.128.95', port: 5678});
                    console.log('drone_connect event emitted');
                """)
                time.sleep(3)

            else:
                print("❌ Socket object not found!")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_socketio_events()