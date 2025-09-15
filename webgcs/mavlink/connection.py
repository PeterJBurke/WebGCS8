"""MAVLink connection management."""

import socket
import threading
import time
from typing import Optional, Callable, Dict, Any
from pymavlink import mavutil
import logging

logger = logging.getLogger(__name__)


class MAVLinkConnection:
    def __init__(self):
        self.connection: Optional[mavutil.mavlink_connection] = None
        self.connected = False
        self.heartbeat_count = 0
        self.last_heartbeat = 0
        self.telemetry_data: Dict[str, Any] = {}
        self.callbacks: Dict[str, list] = {
            'heartbeat': [],
            'telemetry': [],
            'command_ack': [],
            'connection': []
        }
        self.receive_thread: Optional[threading.Thread] = None
        self.running = False

    def add_callback(self, event_type: str, callback: Callable):
        if event_type in self.callbacks:
            self.callbacks[event_type].append(callback)

    def _trigger_callbacks(self, event_type: str, data: Any = None):
        for callback in self.callbacks.get(event_type, []):
            try:
                callback(data)
            except Exception as e:
                logger.error(f"Callback error: {e}")

    def connect(self, ip: str = "172.233.128.95", port: int = 5678) -> bool:
        try:
            connection_string = f"tcp:{ip}:{port}"
            logger.info(f"Connecting to {connection_string}")

            self.connection = mavutil.mavlink_connection(connection_string)
            self.connected = True
            self.running = True

            self.receive_thread = threading.Thread(target=self._receive_messages)
            self.receive_thread.daemon = True
            self.receive_thread.start()

            self._trigger_callbacks('connection', {'status': 'connected'})
            logger.info("Connected to drone")
            return True

        except Exception as e:
            logger.error(f"Connection failed: {e}")
            self.connected = False
            self._trigger_callbacks('connection', {'status': 'failed', 'error': str(e)})
            return False

    def disconnect(self):
        self.running = False
        self.connected = False

        if self.connection:
            self.connection.close()
            self.connection = None

        if self.receive_thread:
            self.receive_thread.join(timeout=2)

        self._trigger_callbacks('connection', {'status': 'disconnected'})
        logger.info("Disconnected from drone")

    def _receive_messages(self):
        logger.info("Starting message receive loop")
        message_count = 0
        while self.running and self.connection:
            try:
                msg = self.connection.recv_match(blocking=False, timeout=0.1)
                if msg:
                    message_count += 1
                    logger.debug(f"Received message #{message_count}: {msg.get_type()}")
                    self._process_message(msg)
                time.sleep(0.01)  # 100Hz processing
            except Exception as e:
                logger.error(f"Message receive error: {e}")
                if self.connected:
                    self.connected = False
                    self._trigger_callbacks('connection', {'status': 'lost'})

    def _process_message(self, msg):
        msg_type = msg.get_type()
        logger.debug(f"Processing message: {msg_type}")

        if msg_type == 'HEARTBEAT':
            self.heartbeat_count += 1
            self.last_heartbeat = time.time()
            logger.info(f"HEARTBEAT #{self.heartbeat_count} received! System status: {msg.system_status}, Base mode: {msg.base_mode}")
            self._trigger_callbacks('heartbeat', {
                'count': self.heartbeat_count,
                'timestamp': self.last_heartbeat,
                'system_status': msg.system_status,
                'base_mode': msg.base_mode,
                'custom_mode': msg.custom_mode
            })

        elif msg_type == 'GLOBAL_POSITION_INT':
            self.telemetry_data.update({
                'lat': msg.lat / 1e7,
                'lon': msg.lon / 1e7,
                'alt': msg.alt / 1000.0,
                'relative_alt': msg.relative_alt / 1000.0,
                'hdg': msg.hdg / 100.0 if msg.hdg != 65535 else 0
            })

        elif msg_type == 'ATTITUDE':
            self.telemetry_data.update({
                'roll': msg.roll,
                'pitch': msg.pitch,
                'yaw': msg.yaw,
                'rollspeed': msg.rollspeed,
                'pitchspeed': msg.pitchspeed,
                'yawspeed': msg.yawspeed
            })

        elif msg_type == 'VFR_HUD':
            self.telemetry_data.update({
                'airspeed': msg.airspeed,
                'groundspeed': msg.groundspeed,
                'heading': msg.heading,
                'throttle': msg.throttle,
                'climb': msg.climb
            })

        elif msg_type == 'BATTERY_STATUS':
            self.telemetry_data.update({
                'battery_voltage': msg.voltages[0] / 1000.0 if msg.voltages else 0,
                'battery_current': msg.current_battery / 100.0 if msg.current_battery != -1 else 0,
                'battery_remaining': msg.battery_remaining
            })

        elif msg_type == 'GPS_RAW_INT':
            self.telemetry_data.update({
                'gps_fix_type': msg.fix_type,
                'gps_satellites': msg.satellites_visible,
                'gps_hdop': msg.eph / 100.0 if msg.eph != 65535 else 0
            })

        elif msg_type == 'SYS_STATUS':
            self.telemetry_data.update({
                'voltage_battery': msg.voltage_battery / 1000.0,
                'current_battery': msg.current_battery / 100.0 if msg.current_battery != -1 else 0,
                'battery_remaining': msg.battery_remaining
            })

        # Trigger telemetry callback with updated data
        if msg_type in ['GLOBAL_POSITION_INT', 'ATTITUDE', 'VFR_HUD', 'BATTERY_STATUS', 'GPS_RAW_INT', 'SYS_STATUS']:
            logger.debug(f"Updating telemetry from {msg_type}")
            self._trigger_callbacks('telemetry', self.telemetry_data.copy())

        # Log any message types we don't handle
        if msg_type not in ['HEARTBEAT', 'GLOBAL_POSITION_INT', 'ATTITUDE', 'VFR_HUD', 'BATTERY_STATUS', 'GPS_RAW_INT', 'SYS_STATUS']:
            logger.debug(f"Received unhandled message type: {msg_type}")

    def send_command(self, command, param1=0, param2=0, param3=0, param4=0, param5=0, param6=0, param7=0):
        if not self.connection or not self.connected:
            return False

        try:
            self.connection.mav.command_long_send(
                self.connection.target_system,
                self.connection.target_component,
                command,
                0,  # confirmation
                param1, param2, param3, param4, param5, param6, param7
            )
            return True
        except Exception as e:
            logger.error(f"Command send failed: {e}")
            return False

    def arm_disarm(self, arm: bool) -> bool:
        return self.send_command(
            mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM,
            1 if arm else 0
        )

    def takeoff(self, altitude: float) -> bool:
        return self.send_command(
            mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
            0, 0, 0, 0, 0, 0, altitude
        )

    def land(self) -> bool:
        return self.send_command(mavutil.mavlink.MAV_CMD_NAV_LAND)

    def return_to_launch(self) -> bool:
        return self.send_command(mavutil.mavlink.MAV_CMD_NAV_RETURN_TO_LAUNCH)

    def goto_waypoint(self, lat: float, lon: float, alt: float) -> bool:
        return self.send_command(
            mavutil.mavlink.MAV_CMD_DO_REPOSITION,
            -1, 0, 0, 0, lat, lon, alt
        )

    def set_mode(self, mode: str) -> bool:
        mode_mapping = {
            'STABILIZE': 0,
            'ACRO': 1,
            'ALT_HOLD': 2,
            'AUTO': 3,
            'GUIDED': 4,
            'LOITER': 5,
            'RTL': 6,
            'CIRCLE': 7,
            'LAND': 9,
            'BRAKE': 17,
            'THROW': 18,
        }

        if mode not in mode_mapping:
            return False

        return self.send_command(
            mavutil.mavlink.MAV_CMD_DO_SET_MODE,
            mavutil.mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED,
            mode_mapping[mode]
        )

    def get_telemetry(self) -> Dict[str, Any]:
        return self.telemetry_data.copy()

    def is_connected(self) -> bool:
        return self.connected

    def get_heartbeat_count(self) -> int:
        return self.heartbeat_count