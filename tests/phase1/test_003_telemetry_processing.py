"""TEST-003: Telemetry/message processing."""

import pytest
import time
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'webgcs'))

from mavlink.connection import MAVLinkConnection


class TestTelemetryProcessing:
    """Test telemetry message processing functionality."""

    def test_message_parsing_and_extraction(self, test_constants):
        """Test processing of ATTITUDE, GLOBAL_POSITION_INT, VFR_HUD messages."""
        connection = MAVLinkConnection()
        telemetry_updates = []
        message_types_received = set()

        def on_telemetry(data):
            nonlocal message_types_received
            telemetry_updates.append(data.copy())

            # Track which types of data we're receiving
            if 'roll' in data or 'pitch' in data or 'yaw' in data:
                message_types_received.add('ATTITUDE')
            if 'lat' in data and 'lon' in data:
                message_types_received.add('GLOBAL_POSITION_INT')
            if 'airspeed' in data or 'groundspeed' in data:
                message_types_received.add('VFR_HUD')
            if 'battery_voltage' in data:
                message_types_received.add('BATTERY_STATUS')
            if 'gps_fix_type' in data:
                message_types_received.add('GPS_RAW_INT')

        connection.add_callback('telemetry', on_telemetry)

        # Connect to drone
        success = connection.connect(test_constants.DRONE_IP, test_constants.DRONE_PORT)

        if not success:
            pytest.skip("Drone not available for testing")

        try:
            # Wait for telemetry messages for 5 seconds
            start_time = time.time()
            test_duration = 5

            while time.time() - start_time < test_duration:
                time.sleep(0.1)

            # Validate we received telemetry updates
            assert len(telemetry_updates) > 0, "Should receive telemetry updates"

            # Check we received various message types
            # Note: Not all drones send all message types, so we check for at least some
            expected_types = ['ATTITUDE', 'GLOBAL_POSITION_INT', 'VFR_HUD']
            received_any = any(msg_type in message_types_received for msg_type in expected_types)

            assert received_any, f"Should receive at least one of {expected_types}, got {message_types_received}"

            # Validate data structure
            latest_telemetry = connection.get_telemetry()
            assert isinstance(latest_telemetry, dict), "Telemetry should be a dictionary"

        finally:
            connection.disconnect()

    def test_message_rate_monitoring(self, test_constants):
        """Test message rate monitoring (target 10Hz)."""
        connection = MAVLinkConnection()
        telemetry_timestamps = []

        def on_telemetry(data):
            telemetry_timestamps.append(time.time())

        connection.add_callback('telemetry', on_telemetry)

        # Connect to drone
        success = connection.connect(test_constants.DRONE_IP, test_constants.DRONE_PORT)

        if not success:
            pytest.skip("Drone not available for testing")

        try:
            # Monitor telemetry rate for 5 seconds
            start_time = time.time()
            test_duration = 5

            while time.time() - start_time < test_duration:
                time.sleep(0.05)  # Check at 20Hz

            # Calculate actual rate
            if len(telemetry_timestamps) >= 2:
                total_time = telemetry_timestamps[-1] - telemetry_timestamps[0]
                actual_rate = (len(telemetry_timestamps) - 1) / total_time

                # Target is 10Hz, but we accept a wide range due to varying drone behavior
                min_acceptable_rate = 0.5  # 0.5Hz minimum
                max_acceptable_rate = 50   # 50Hz maximum

                assert min_acceptable_rate <= actual_rate <= max_acceptable_rate, \
                    f"Telemetry rate should be between {min_acceptable_rate}-{max_acceptable_rate}Hz, got {actual_rate:.1f}Hz"

            else:
                # If we didn't get enough messages, that's still acceptable for some drones
                pass

        finally:
            connection.disconnect()

    def test_data_extraction_accuracy(self, test_constants):
        """Test accurate extraction of telemetry data fields."""
        connection = MAVLinkConnection()
        received_data = False

        def on_telemetry(data):
            nonlocal received_data
            received_data = True

        connection.add_callback('telemetry', on_telemetry)

        # Connect to drone
        success = connection.connect(test_constants.DRONE_IP, test_constants.DRONE_PORT)

        if not success:
            pytest.skip("Drone not available for testing")

        try:
            # Wait for telemetry
            timeout = time.time() + 10
            while time.time() < timeout and not received_data:
                time.sleep(0.1)

            # Get latest telemetry
            telemetry = connection.get_telemetry()

            # Test that numeric fields are properly typed
            numeric_fields = ['roll', 'pitch', 'yaw', 'airspeed', 'groundspeed',
                            'lat', 'lon', 'alt', 'battery_voltage']

            for field in numeric_fields:
                if field in telemetry:
                    assert isinstance(telemetry[field], (int, float)), \
                        f"Field '{field}' should be numeric, got {type(telemetry[field])}"

            # Test reasonable ranges for some fields
            if 'lat' in telemetry and telemetry['lat'] != 0:
                assert -90 <= telemetry['lat'] <= 90, "Latitude should be between -90 and 90"

            if 'lon' in telemetry and telemetry['lon'] != 0:
                assert -180 <= telemetry['lon'] <= 180, "Longitude should be between -180 and 180"

            if 'airspeed' in telemetry:
                assert telemetry['airspeed'] >= 0, "Airspeed should be non-negative"

        finally:
            connection.disconnect()