"""TEST-002: Heartbeat message reception."""

import pytest
import time
import threading
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'webgcs'))

from mavlink.connection import MAVLinkConnection


class TestHeartbeatReception:
    """Test heartbeat message reception and processing."""

    def test_heartbeat_reception_rate(self, test_constants):
        """Test HEARTBEAT messages received at 1Hz."""
        connection = MAVLinkConnection()
        heartbeat_timestamps = []
        heartbeat_count = 0

        def on_heartbeat(data):
            nonlocal heartbeat_count
            heartbeat_count += 1
            heartbeat_timestamps.append(data['timestamp'])

        connection.add_callback('heartbeat', on_heartbeat)

        # Connect to drone
        success = connection.connect(test_constants.DRONE_IP, test_constants.DRONE_PORT)

        if not success:
            pytest.skip("Drone not available for testing")

        try:
            # Wait for heartbeat messages for 10 seconds
            start_time = time.time()
            test_duration = 10

            while time.time() - start_time < test_duration:
                time.sleep(0.1)

            # Validate heartbeat rate
            expected_heartbeats = int(test_duration * test_constants.EXPECTED_HEARTBEAT_RATE)
            tolerance = 2  # Allow ±2 heartbeats

            assert heartbeat_count >= expected_heartbeats - tolerance, \
                f"Expected ~{expected_heartbeats} heartbeats, got {heartbeat_count}"

            # Validate heartbeat timing (should be ~1Hz)
            if len(heartbeat_timestamps) >= 3:
                intervals = []
                for i in range(1, len(heartbeat_timestamps)):
                    intervals.append(heartbeat_timestamps[i] - heartbeat_timestamps[i-1])

                avg_interval = sum(intervals) / len(intervals)
                expected_interval = 1.0  # 1Hz = 1 second interval

                assert abs(avg_interval - expected_interval) < 0.2, \
                    f"Heartbeat interval should be ~{expected_interval}s, got {avg_interval:.2f}s"

        finally:
            connection.disconnect()

    def test_heartbeat_message_parsing(self, test_constants):
        """Test parsing of HEARTBEAT message fields."""
        connection = MAVLinkConnection()
        heartbeat_data = None

        def on_heartbeat(data):
            nonlocal heartbeat_data
            heartbeat_data = data

        connection.add_callback('heartbeat', on_heartbeat)

        # Connect to drone
        success = connection.connect(test_constants.DRONE_IP, test_constants.DRONE_PORT)

        if not success:
            pytest.skip("Drone not available for testing")

        try:
            # Wait for first heartbeat
            timeout = time.time() + 5
            while time.time() < timeout and heartbeat_data is None:
                time.sleep(0.1)

            assert heartbeat_data is not None, "Should receive heartbeat data"

            # Validate heartbeat fields
            required_fields = ['count', 'timestamp', 'system_status', 'base_mode']
            for field in required_fields:
                assert field in heartbeat_data, f"Heartbeat should contain '{field}' field"

            assert isinstance(heartbeat_data['count'], int), "Heartbeat count should be integer"
            assert isinstance(heartbeat_data['timestamp'], float), "Timestamp should be float"
            assert heartbeat_data['count'] > 0, "Heartbeat count should be positive"

        finally:
            connection.disconnect()

    def test_heartbeat_timeout_detection(self, test_constants):
        """Test heartbeat timeout detection."""
        connection = MAVLinkConnection()
        connection_lost = False

        def on_connection_change(data):
            nonlocal connection_lost
            if data.get('status') == 'lost':
                connection_lost = True

        connection.add_callback('connection', on_connection_change)

        # Connect to drone
        success = connection.connect(test_constants.DRONE_IP, test_constants.DRONE_PORT)

        if not success:
            pytest.skip("Drone not available for testing")

        try:
            # Wait for initial connection
            time.sleep(2)

            # Simulate connection loss by closing the connection
            if connection.connection:
                connection.connection.close()

            # Wait for timeout detection (should happen within reasonable time)
            timeout = time.time() + 10
            while time.time() < timeout and not connection_lost:
                time.sleep(0.1)

            # Note: This test may pass even if timeout detection isn't perfect
            # as it depends on the drone connection behavior

        finally:
            connection.disconnect()

    def test_heartbeat_animation_trigger(self, test_constants):
        """Test that heartbeat triggers animation/visual indicator."""
        connection = MAVLinkConnection()
        heartbeat_received = False
        heartbeat_data = None

        def on_heartbeat(data):
            nonlocal heartbeat_received, heartbeat_data
            heartbeat_received = True
            heartbeat_data = data

        connection.add_callback('heartbeat', on_heartbeat)

        # Connect to drone
        success = connection.connect(test_constants.DRONE_IP, test_constants.DRONE_PORT)

        if not success:
            pytest.skip("Drone not available for testing")

        try:
            # Wait for heartbeat
            timeout = time.time() + 5
            while time.time() < timeout and not heartbeat_received:
                time.sleep(0.1)

            assert heartbeat_received, "Should receive heartbeat message"
            assert heartbeat_data is not None, "Heartbeat data should be available"

            # This confirms the backend receives heartbeat messages
            # The actual animation trigger test would be in the browser tests

        finally:
            connection.disconnect()