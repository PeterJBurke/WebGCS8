import socketio
import time

sio = socketio.Client()

@sio.event
def connect():
    print("✅ Connected to WebGCS server")

@sio.event  
def heartbeat(data):
    print(f"❤️  HEARTBEAT: {data}")
    
# Connect to all namespaces
sio.connect("http://localhost:8080", namespaces=["/"])

# Connect to drone
sio.emit("drone_connect", {"ip": "172.233.128.95", "port": 5678})

print("Waiting for heartbeats...")
time.sleep(5)
sio.disconnect()
