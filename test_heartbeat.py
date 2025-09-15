import socketio
import time

sio = socketio.Client()

@sio.event
def connect():
    print("✅ Connected to WebGCS server")
    sio.emit("drone_connect", {"ip": "172.233.128.95", "port": 5678})

@sio.event
def drone_connect_response(data):
    print(f"📡 Drone connection response: {data}")

@sio.event
def heartbeat(data):
    count = data.get("count", 0)
    armed = data.get("armed", False)
    print(f"❤️  HEARTBEAT #{count}: Armed={armed}")

@sio.event
def connection_status(data):
    print(f"🔗 Connection status: {data}")

print("Connecting to WebGCS and waiting for heartbeats...")
sio.connect("http://localhost:8080")
time.sleep(15)  # Wait 15 seconds to receive multiple heartbeats
print("Disconnecting...")
sio.disconnect()
