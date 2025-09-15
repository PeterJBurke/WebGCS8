"""Flask-SocketIO web application."""

import logging
import time
from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit
from threading import Timer
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mavlink.connection import MAVLinkConnection

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class WebGCSApp:
    def __init__(self):
        self.app = Flask(__name__,
                        template_folder='../templates',
                        static_folder='../static')
        self.app.config['SECRET_KEY'] = 'webgcs-secret-key'

        self.socketio = SocketIO(self.app, cors_allowed_origins="*")
        self.mavlink = MAVLinkConnection()
        self.telemetry_timer = None

        self._setup_mavlink_callbacks()
        self._setup_routes()
        self._setup_socket_events()

    def _setup_mavlink_callbacks(self):
        self.mavlink.add_callback('heartbeat', self._on_heartbeat)
        self.mavlink.add_callback('telemetry', self._on_telemetry)
        self.mavlink.add_callback('connection', self._on_connection_change)

    def _on_heartbeat(self, data):
        heartbeat_data = {
            'count': data['count'],
            'timestamp': data['timestamp'],
            'system_status': data['system_status'],
            'base_mode': data['base_mode'],
            'armed': bool(data['base_mode'] & 128)
        }
        logger.info(f"Emitting heartbeat to SocketIO clients: {heartbeat_data}")
        self.socketio.emit('heartbeat', heartbeat_data)

    def _on_telemetry(self, data):
        self.socketio.emit('telemetry', data)

    def _on_connection_change(self, data):
        self.socketio.emit('connection_status', data)

    def _setup_routes(self):
        @self.app.route('/')
        def index():
            return render_template('index.html')

    def _setup_socket_events(self):
        @self.socketio.on('connect')
        def handle_connect():
            logger.info(f"Client connected: {request.sid}")
            self.socketio.emit('connection_status', {
                'status': 'connected' if self.mavlink.is_connected() else 'disconnected'
            })

        @self.socketio.on('disconnect')
        def handle_disconnect():
            logger.info(f"Client disconnected: {request.sid}")

        @self.socketio.on('drone_connect')
        def handle_drone_connect(data):
            ip = data.get('ip', '172.233.128.95')
            port = data.get('port', 5678)
            success = self.mavlink.connect(ip, port)

            emit('drone_connect_response', {
                'success': success,
                'message': 'Connected' if success else 'Connection failed'
            })

            if success:
                self._start_telemetry_stream()

        @self.socketio.on('drone_disconnect')
        def handle_drone_disconnect():
            logger.info("Disconnect request received")
            self.mavlink.disconnect()
            self._stop_telemetry_stream()
            logger.info("Emitting disconnection status")

            # Test if ANY event can reach the client
            emit('debug_test', {'message': 'disconnect handler called'})

            # Send both events to the requesting client
            emit('connection_status', {
                'status': 'disconnected'
            })
            emit('drone_connect_response', {
                'success': True,
                'message': 'Disconnected'
            })

            # Also broadcast to all clients for debugging
            self.socketio.emit('connection_status', {
                'status': 'disconnected'
            })
            logger.info("Disconnect events emitted")

        @self.socketio.on('arm_disarm')
        def handle_arm_disarm(data):
            arm = data.get('arm', False)
            success = self.mavlink.arm_disarm(arm)
            emit('command_response', {
                'command': 'arm' if arm else 'disarm',
                'success': success
            })

        @self.socketio.on('takeoff')
        def handle_takeoff(data):
            altitude = data.get('altitude', 10.0)
            success = self.mavlink.takeoff(altitude)
            emit('command_response', {
                'command': 'takeoff',
                'success': success,
                'altitude': altitude
            })

        @self.socketio.on('land')
        def handle_land():
            success = self.mavlink.land()
            emit('command_response', {
                'command': 'land',
                'success': success
            })

        @self.socketio.on('rtl')
        def handle_rtl():
            success = self.mavlink.return_to_launch()
            emit('command_response', {
                'command': 'rtl',
                'success': success
            })

        @self.socketio.on('set_mode')
        def handle_set_mode(data):
            mode = data.get('mode', 'STABILIZE')
            success = self.mavlink.set_mode(mode)
            emit('command_response', {
                'command': 'set_mode',
                'success': success,
                'mode': mode
            })

        @self.socketio.on('goto_waypoint')
        def handle_goto_waypoint(data):
            lat = float(data.get('lat', 0))
            lon = float(data.get('lon', 0))
            alt = float(data.get('alt', 10))
            success = self.mavlink.goto_waypoint(lat, lon, alt)
            emit('command_response', {
                'command': 'goto_waypoint',
                'success': success,
                'coordinates': [lat, lon, alt]
            })

        @self.socketio.on('request_telemetry')
        def handle_request_telemetry():
            telemetry = self.mavlink.get_telemetry()
            emit('telemetry', telemetry)

    def _start_telemetry_stream(self):
        if self.telemetry_timer:
            self.telemetry_timer.cancel()

        def emit_telemetry():
            if self.mavlink.is_connected():
                telemetry = self.mavlink.get_telemetry()
                self.socketio.emit('telemetry', telemetry)
                self.telemetry_timer = Timer(0.1, emit_telemetry)  # 10Hz
                self.telemetry_timer.start()

        emit_telemetry()

    def _stop_telemetry_stream(self):
        if self.telemetry_timer:
            self.telemetry_timer.cancel()
            self.telemetry_timer = None

    def run(self, host='0.0.0.0', port=5000, debug=False):
        self.socketio.run(self.app, host=host, port=port, debug=debug)


def create_app():
    return WebGCSApp()


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)