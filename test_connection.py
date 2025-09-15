import socketio
import time
sio = socketio.Client()

@sio.event
def connect():
    print("Connected to WebGCS server")
    sio.emit("drone_connect", {"ip": "172.233.128.95", "port": 5678})

@sio.event
def drone_connect_response(data):
    print(f"Drone connection response: {data}")

@sio.event
def heartbeat(data):
    print(f"HEARTBEAT: {data}")

sio.connect("http://localhost:8080")
time.sleep(10)
sio.disconnect()
