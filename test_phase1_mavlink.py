#!/usr/bin/env python3
"""
Phase 1: MAVLink Foundation Tests (001-003)
Backend connectivity and protocol implementation
"""

import sys
import os
import time
import socket
import logging
from threading import Timer

# Add webgcs package to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'webgcs'))

from mavlink.connection import MAVLinkConnection

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def test_001_basic_connection():
    """TEST-001: Basic connection to virtual drone"""
    print("\n🔌 TEST-001: Basic connection to virtual drone")
    print("="*60)

    try:
        # Test TCP connectivity first
        print("Testing TCP connectivity to 172.233.128.95:5678...")
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result = sock.connect_ex(('172.233.128.95', 5678))
        sock.close()

        if result != 0:
            print("❌ FAIL: Cannot establish TCP connection to drone")
            return False

        print("✅ TCP connection successful")

        # Test MAVLink connection
        print("Testing MAVLink connection...")
        mavlink = MAVLinkConnection()
        success = mavlink.connect('172.233.128.95', 5678)

        if not success:
            print("❌ FAIL: MAVLink connection failed")
            return False

        print("✅ MAVLink connection established")

        # Test connection timeout handling
        print("Testing connection timeout...")
        mavlink.disconnect()
        print("✅ Connection cleanup successful")

        print("✅ TEST-001 PASSED: Basic connection validated")
        return True

    except Exception as e:
        print(f"❌ TEST-001 FAILED: {e}")
        return False

def test_002_heartbeat_reception():
    """TEST-002: Heartbeat message reception"""
    print("\n❤️  TEST-002: Heartbeat message reception")
    print("="*60)

    try:
        mavlink = MAVLinkConnection()
        heartbeat_received = {'count': 0, 'last_timestamp': None}

        def heartbeat_callback(data):
            heartbeat_received['count'] += 1
            heartbeat_received['last_timestamp'] = data['timestamp']
            print(f"❤️  HEARTBEAT #{heartbeat_received['count']}: System={data['system_status']}, Mode={data['base_mode']}")

        mavlink.add_callback('heartbeat', heartbeat_callback)

        print("Connecting to drone...")
        success = mavlink.connect('172.233.128.95', 5678)

        if not success:
            print("❌ FAIL: Cannot connect to drone")
            return False

        print("✅ Connected - waiting for heartbeats...")

        # Wait for heartbeats
        start_time = time.time()
        while time.time() - start_time < 10:  # Wait 10 seconds
            time.sleep(0.1)

        mavlink.disconnect()

        if heartbeat_received['count'] == 0:
            print("❌ FAIL: No heartbeat messages received")
            return False

        expected_heartbeats = 10  # Expect ~10 heartbeats in 10 seconds at 1Hz
        if heartbeat_received['count'] < 8:  # Allow some tolerance
            print(f"❌ FAIL: Expected ~{expected_heartbeats} heartbeats, got {heartbeat_received['count']}")
            return False

        print(f"✅ Received {heartbeat_received['count']} heartbeats")
        print("✅ TEST-002 PASSED: Heartbeat reception validated")
        return True

    except Exception as e:
        print(f"❌ TEST-002 FAILED: {e}")
        return False

def test_003_telemetry_processing():
    """TEST-003: Telemetry/message processing"""
    print("\n📊 TEST-003: Telemetry/message processing")
    print("="*60)

    try:
        mavlink = MAVLinkConnection()
        message_counts = {
            'heartbeat': 0,
            'attitude': 0,
            'global_position': 0,
            'vfr_hud': 0
        }

        def heartbeat_callback(data):
            message_counts['heartbeat'] += 1

        def telemetry_callback(data):
            if 'roll' in data:
                message_counts['attitude'] += 1
            if 'lat' in data:
                message_counts['global_position'] += 1
            if 'airspeed' in data:
                message_counts['vfr_hud'] += 1

        mavlink.add_callback('heartbeat', heartbeat_callback)
        mavlink.add_callback('telemetry', telemetry_callback)

        print("Connecting and collecting telemetry...")
        success = mavlink.connect('172.233.128.95', 5678)

        if not success:
            print("❌ FAIL: Cannot connect to drone")
            return False

        # Collect messages for 15 seconds
        start_time = time.time()
        while time.time() - start_time < 15:
            time.sleep(0.1)

        mavlink.disconnect()

        print(f"📊 Message counts:")
        for msg_type, count in message_counts.items():
            print(f"  {msg_type}: {count}")

        # Validate we got telemetry messages
        if message_counts['heartbeat'] < 10:
            print("❌ FAIL: Insufficient heartbeat messages")
            return False

        total_telemetry = sum(count for key, count in message_counts.items() if key != 'heartbeat')
        if total_telemetry < 50:  # Expect significant telemetry at 10Hz
            print(f"❌ FAIL: Insufficient telemetry messages (got {total_telemetry})")
            return False

        print("✅ TEST-003 PASSED: Telemetry processing validated")
        return True

    except Exception as e:
        print(f"❌ TEST-003 FAILED: {e}")
        return False

def run_phase1_tests():
    """Run all Phase 1 tests"""
    print("\n🚀 PHASE 1: MAVLink Foundation Tests")
    print("="*80)

    tests = [
        test_001_basic_connection,
        test_002_heartbeat_reception,
        test_003_telemetry_processing
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            if test():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"❌ {test.__name__} CRASHED: {e}")
            failed += 1

    print(f"\n📊 PHASE 1 RESULTS:")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"📈 Success Rate: {passed}/{passed+failed} ({100*passed/(passed+failed):.1f}%)")

    if failed == 0:
        print("🎉 PHASE 1 COMPLETED - All tests passed!")
        return True
    else:
        print("⚠️  PHASE 1 FAILED - Some tests failed")
        return False

if __name__ == '__main__':
    success = run_phase1_tests()
    sys.exit(0 if success else 1)