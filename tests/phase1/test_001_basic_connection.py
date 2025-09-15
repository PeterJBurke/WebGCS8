"""TEST-001: Basic connection to virtual drone."""

import pytest
import asyncio
import time
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'webgcs'))

from mavlink.connection import MAVLinkConnection


class TestBasicConnection:
    """Test basic MAVLink connection functionality."""

    def test_connection_establishment(self, test_constants):
        """Test TCP connection to virtual drone."""
        connection = MAVLinkConnection()

        # Test connection
        success = connection.connect(test_constants.DRONE_IP, test_constants.DRONE_PORT)

        assert success, f"Failed to connect to drone at {test_constants.DRONE_IP}:{test_constants.DRONE_PORT}"
        assert connection.is_connected(), "Connection should be established"

        # Cleanup
        connection.disconnect()
        assert not connection.is_connected(), "Connection should be closed"

    def test_connection_timeout_handling(self, test_constants):
        """Test connection timeout with invalid IP."""
        connection = MAVLinkConnection()

        # Test connection to non-existent host
        start_time = time.time()
        success = connection.connect("192.168.99.99", 9999)
        elapsed_time = time.time() - start_time

        assert not success, "Connection to invalid host should fail"
        assert not connection.is_connected(), "Connection status should be False"
        assert elapsed_time < 10, "Connection attempt should timeout quickly"

        # Cleanup
        connection.disconnect()

    def test_mavlink_protocol_detection(self, test_constants):
        """Test MAVLink handshake and protocol detection."""
        connection = MAVLinkConnection()
        protocol_detected = False

        def on_connection(data):
            nonlocal protocol_detected
            if data.get('status') == 'connected':
                protocol_detected = True

        connection.add_callback('connection', on_connection)

        # Connect and wait for protocol detection
        success = connection.connect(test_constants.DRONE_IP, test_constants.DRONE_PORT)

        if success:
            # Wait up to 5 seconds for protocol detection
            timeout = time.time() + 5
            while time.time() < timeout and not protocol_detected:
                time.sleep(0.1)

            assert protocol_detected, "MAVLink protocol should be detected"

        # Cleanup
        connection.disconnect()

        # Skip assertion if connection failed (drone not available)
        if not success:
            pytest.skip("Drone not available for testing")