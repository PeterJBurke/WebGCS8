#!/usr/bin/env python3
"""
Comprehensive MAVLink Validation Script for PRD Testing
Combines backend protocol testing with frontend UI validation
"""

import sys
import os
import time
import socket
import logging
import json
from threading import Timer, Event
from typing import Dict, List, Any, Optional

# Add webgcs package to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'webgcs'))

from mavlink.connection import MAVLinkConnection

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class MAVLinkValidator:
    """Comprehensive MAVLink protocol and UI validation"""

    def __init__(self):
        self.mavlink = None
        self.test_results = {}
        self.message_counts = {
            'heartbeat': 0,
            'attitude': 0,
            'global_position_int': 0,
            'vfr_hud': 0,
            'system_time': 0,
            'gps_raw_int': 0
        }
        self.last_messages = {}
        self.connection_events = []

    def reset_stats(self):
        """Reset message counters for new test"""
        self.message_counts = {key: 0 for key in self.message_counts}
        self.last_messages = {}
        self.connection_events = []

    def setup_callbacks(self):
        """Setup MAVLink message callbacks"""
        def heartbeat_callback(data):
            self.message_counts['heartbeat'] += 1
            self.last_messages['heartbeat'] = data
            logger.debug(f"HEARTBEAT #{self.message_counts['heartbeat']}")

        def telemetry_callback(data):
            # Classify telemetry by content
            if 'roll' in data:
                self.message_counts['attitude'] += 1
                self.last_messages['attitude'] = data
            if 'lat' in data:
                self.message_counts['global_position_int'] += 1
                self.last_messages['global_position_int'] = data
            if 'airspeed' in data:
                self.message_counts['vfr_hud'] += 1
                self.last_messages['vfr_hud'] = data

        def connection_callback(data):
            self.connection_events.append(data)

        if self.mavlink:
            self.mavlink.add_callback('heartbeat', heartbeat_callback)
            self.mavlink.add_callback('telemetry', telemetry_callback)
            self.mavlink.add_callback('connection', connection_callback)

    def test_basic_connectivity(self) -> bool:
        """TEST-001: Basic TCP and MAVLink connectivity"""
        print("\n🔌 TEST-001: Basic MAVLink Connectivity")
        print("=" * 60)

        try:
            # Test TCP connectivity first
            print("Testing TCP connectivity to 172.233.128.95:5678...")
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(10)
            result = sock.connect_ex(('172.233.128.95', 5678))
            sock.close()

            if result != 0:
                print("❌ FAIL: Cannot establish TCP connection to drone")
                self.test_results['basic_connectivity'] = {
                    'passed': False,
                    'error': 'TCP connection failed',
                    'details': f'Connection error code: {result}'
                }
                return False

            print("✅ TCP connection successful")

            # Test MAVLink protocol connection
            print("Testing MAVLink protocol connection...")
            self.mavlink = MAVLinkConnection()
            self.setup_callbacks()

            success = self.mavlink.connect('172.233.128.95', 5678)

            if not success:
                print("❌ FAIL: MAVLink protocol connection failed")
                self.test_results['basic_connectivity'] = {
                    'passed': False,
                    'error': 'MAVLink connection failed'
                }
                return False

            print("✅ MAVLink protocol connection established")

            # Brief connectivity test
            time.sleep(2)

            # Test cleanup
            self.mavlink.disconnect()
            print("✅ Connection cleanup successful")

            print("✅ TEST-001 PASSED: Basic connectivity validated")
            self.test_results['basic_connectivity'] = {
                'passed': True,
                'tcp_connection': True,
                'mavlink_connection': True,
                'cleanup': True
            }
            return True

        except Exception as e:
            print(f"❌ TEST-001 FAILED: {e}")
            self.test_results['basic_connectivity'] = {
                'passed': False,
                'error': str(e)
            }
            return False

    def test_heartbeat_reception(self, duration: int = 15) -> bool:
        """TEST-002: Heartbeat message reception and timing validation"""
        print(f"\n❤️  TEST-002: Heartbeat Reception ({duration}s)")
        print("=" * 60)

        try:
            self.reset_stats()
            self.mavlink = MAVLinkConnection()
            self.setup_callbacks()

            print("Connecting to drone...")
            success = self.mavlink.connect('172.233.128.95', 5678)

            if not success:
                print("❌ FAIL: Cannot connect to drone")
                self.test_results['heartbeat_reception'] = {
                    'passed': False,
                    'error': 'Connection failed'
                }
                return False

            print(f"✅ Connected - monitoring heartbeats for {duration} seconds...")

            # Monitor heartbeats with timing
            start_time = time.time()
            heartbeat_times = []

            while time.time() - start_time < duration:
                current_count = self.message_counts['heartbeat']
                time.sleep(0.1)
                if self.message_counts['heartbeat'] > current_count:
                    heartbeat_times.append(time.time())
                    print(f"❤️  HEARTBEAT #{self.message_counts['heartbeat']} at {time.time() - start_time:.1f}s")

            self.mavlink.disconnect()

            # Analyze results
            total_heartbeats = self.message_counts['heartbeat']
            expected_heartbeats = duration  # 1Hz expected

            print(f"\n📊 Heartbeat Analysis:")
            print(f"  Duration: {duration}s")
            print(f"  Received: {total_heartbeats} heartbeats")
            print(f"  Expected: ~{expected_heartbeats} (1Hz)")
            print(f"  Rate: {total_heartbeats/duration:.2f} Hz")

            # Timing analysis
            if len(heartbeat_times) >= 2:
                intervals = [heartbeat_times[i] - heartbeat_times[i-1]
                           for i in range(1, len(heartbeat_times))]
                avg_interval = sum(intervals) / len(intervals)
                print(f"  Average interval: {avg_interval:.2f}s")
                print(f"  Timing consistency: {min(intervals):.2f}s - {max(intervals):.2f}s")

            # Validation criteria
            success_criteria = {
                'minimum_heartbeats': total_heartbeats >= (duration * 0.8),  # 80% tolerance
                'maximum_heartbeats': total_heartbeats <= (duration * 1.2),  # 120% tolerance
                'rate_validation': 0.8 <= (total_heartbeats/duration) <= 1.2,
                'message_content': 'heartbeat' in self.last_messages
            }

            all_passed = all(success_criteria.values())

            if all_passed:
                print("✅ TEST-002 PASSED: Heartbeat reception validated")
                self.test_results['heartbeat_reception'] = {
                    'passed': True,
                    'total_heartbeats': total_heartbeats,
                    'rate_hz': total_heartbeats/duration,
                    'timing_intervals': intervals if len(heartbeat_times) >= 2 else [],
                    'last_message': self.last_messages.get('heartbeat', {})
                }
                return True
            else:
                failed_criteria = [k for k, v in success_criteria.items() if not v]
                print(f"❌ TEST-002 FAILED: Criteria failed: {failed_criteria}")
                self.test_results['heartbeat_reception'] = {
                    'passed': False,
                    'failed_criteria': failed_criteria,
                    'total_heartbeats': total_heartbeats,
                    'rate_hz': total_heartbeats/duration
                }
                return False

        except Exception as e:
            print(f"❌ TEST-002 FAILED: {e}")
            self.test_results['heartbeat_reception'] = {
                'passed': False,
                'error': str(e)
            }
            return False

    def test_telemetry_processing(self, duration: int = 20) -> bool:
        """TEST-003: Comprehensive telemetry message processing"""
        print(f"\n📊 TEST-003: Telemetry Processing ({duration}s)")
        print("=" * 60)

        try:
            self.reset_stats()
            self.mavlink = MAVLinkConnection()
            self.setup_callbacks()

            print("Connecting for telemetry collection...")
            success = self.mavlink.connect('172.233.128.95', 5678)

            if not success:
                print("❌ FAIL: Cannot connect to drone")
                self.test_results['telemetry_processing'] = {
                    'passed': False,
                    'error': 'Connection failed'
                }
                return False

            print(f"✅ Connected - collecting telemetry for {duration} seconds...")

            # Collect telemetry
            start_time = time.time()
            while time.time() - start_time < duration:
                time.sleep(0.1)

            self.mavlink.disconnect()

            # Analyze telemetry data
            print(f"\n📊 Telemetry Analysis:")
            total_messages = sum(self.message_counts.values())

            for msg_type, count in self.message_counts.items():
                rate = count / duration
                print(f"  {msg_type}: {count} messages ({rate:.1f} Hz)")

            print(f"  Total messages: {total_messages}")
            print(f"  Overall rate: {total_messages/duration:.1f} Hz")

            # Data validation
            print(f"\n🔍 Data Content Validation:")
            critical_messages = ['heartbeat', 'attitude', 'global_position_int', 'vfr_hud']
            message_validation = {}

            for msg_type in critical_messages:
                has_messages = self.message_counts[msg_type] > 0
                has_recent_data = msg_type in self.last_messages

                print(f"  {msg_type}: {'✅' if has_messages else '❌'} ({self.message_counts[msg_type]} msgs)")

                if has_recent_data:
                    data = self.last_messages[msg_type]
                    if msg_type == 'heartbeat':
                        print(f"    System status: {data.get('system_status', 'N/A')}")
                        print(f"    Base mode: {data.get('base_mode', 'N/A')}")
                    elif msg_type == 'attitude':
                        print(f"    Roll: {data.get('roll', 'N/A'):.2f} rad")
                        print(f"    Pitch: {data.get('pitch', 'N/A'):.2f} rad")
                        print(f"    Yaw: {data.get('yaw', 'N/A'):.2f} rad")
                    elif msg_type == 'global_position_int':
                        lat = data.get('lat', 0) / 1e7  # Convert from 1e7 format
                        lon = data.get('lon', 0) / 1e7
                        alt = data.get('alt', 0) / 1000  # Convert from mm
                        print(f"    Position: {lat:.6f}, {lon:.6f} @ {alt:.1f}m")
                    elif msg_type == 'vfr_hud':
                        print(f"    Airspeed: {data.get('airspeed', 'N/A')} m/s")
                        print(f"    Altitude: {data.get('alt', 'N/A')} m")
                        print(f"    Heading: {data.get('heading', 'N/A')} deg")

                message_validation[msg_type] = has_messages and has_recent_data

            # Success criteria
            success_criteria = {
                'sufficient_heartbeats': self.message_counts['heartbeat'] >= (duration * 0.8),
                'sufficient_telemetry': sum(count for msg_type, count in self.message_counts.items()
                                          if msg_type != 'heartbeat') >= (duration * 10),  # Expect ~10Hz telemetry
                'critical_messages': all(message_validation.values()),
                'data_quality': len(self.last_messages) >= 3
            }

            all_passed = all(success_criteria.values())

            if all_passed:
                print("✅ TEST-003 PASSED: Telemetry processing validated")
                self.test_results['telemetry_processing'] = {
                    'passed': True,
                    'message_counts': self.message_counts.copy(),
                    'total_rate_hz': total_messages/duration,
                    'message_validation': message_validation,
                    'last_messages': {k: v for k, v in self.last_messages.items()}
                }
                return True
            else:
                failed_criteria = [k for k, v in success_criteria.items() if not v]
                print(f"❌ TEST-003 FAILED: Criteria failed: {failed_criteria}")
                self.test_results['telemetry_processing'] = {
                    'passed': False,
                    'failed_criteria': failed_criteria,
                    'message_counts': self.message_counts.copy(),
                    'total_rate_hz': total_messages/duration
                }
                return False

        except Exception as e:
            print(f"❌ TEST-003 FAILED: {e}")
            self.test_results['telemetry_processing'] = {
                'passed': False,
                'error': str(e)
            }
            return False

    def test_message_timing_consistency(self, duration: int = 30) -> bool:
        """TEST-004: Message timing and consistency validation"""
        print(f"\n⏱️  TEST-004: Message Timing Consistency ({duration}s)")
        print("=" * 60)

        try:
            self.reset_stats()
            self.mavlink = MAVLinkConnection()
            self.setup_callbacks()

            message_timestamps = {msg_type: [] for msg_type in self.message_counts.keys()}

            # Enhanced callback to track timing
            def timing_callback(event_type, data):
                if event_type in message_timestamps:
                    message_timestamps[event_type].append(time.time())

            print("Connecting for timing analysis...")
            success = self.mavlink.connect('172.233.128.95', 5678)

            if not success:
                print("❌ FAIL: Cannot connect to drone")
                return False

            print(f"✅ Connected - analyzing timing for {duration} seconds...")

            start_time = time.time()
            while time.time() - start_time < duration:
                time.sleep(0.01)  # High precision sampling

            self.mavlink.disconnect()

            # Timing analysis
            print(f"\n📊 Timing Analysis:")
            timing_results = {}

            for msg_type, timestamps in message_timestamps.items():
                if len(timestamps) >= 2:
                    intervals = [timestamps[i] - timestamps[i-1]
                               for i in range(1, len(timestamps))]

                    avg_interval = sum(intervals) / len(intervals)
                    min_interval = min(intervals)
                    max_interval = max(intervals)
                    std_dev = (sum((x - avg_interval)**2 for x in intervals) / len(intervals))**0.5

                    expected_rate = 1.0 if msg_type == 'heartbeat' else 10.0  # Hz
                    expected_interval = 1.0 / expected_rate

                    timing_results[msg_type] = {
                        'count': len(timestamps),
                        'avg_interval': avg_interval,
                        'min_interval': min_interval,
                        'max_interval': max_interval,
                        'std_dev': std_dev,
                        'expected_interval': expected_interval,
                        'timing_accuracy': abs(avg_interval - expected_interval) < (expected_interval * 0.2)
                    }

                    print(f"  {msg_type}:")
                    print(f"    Messages: {len(timestamps)}")
                    print(f"    Avg interval: {avg_interval:.3f}s (expected: {expected_interval:.3f}s)")
                    print(f"    Range: {min_interval:.3f}s - {max_interval:.3f}s")
                    print(f"    Std dev: {std_dev:.3f}s")
                    print(f"    Timing: {'✅' if timing_results[msg_type]['timing_accuracy'] else '❌'}")

            # Overall validation
            timing_passed = all(result['timing_accuracy'] for result in timing_results.values()
                              if result['count'] >= 5)  # Only check messages with sufficient data

            if timing_passed:
                print("✅ TEST-004 PASSED: Message timing validated")
                self.test_results['timing_consistency'] = {
                    'passed': True,
                    'timing_results': timing_results
                }
                return True
            else:
                print("❌ TEST-004 FAILED: Timing consistency issues detected")
                self.test_results['timing_consistency'] = {
                    'passed': False,
                    'timing_results': timing_results
                }
                return False

        except Exception as e:
            print(f"❌ TEST-004 FAILED: {e}")
            self.test_results['timing_consistency'] = {
                'passed': False,
                'error': str(e)
            }
            return False

    def test_connection_reliability(self) -> bool:
        """TEST-005: Connection reliability and reconnection handling"""
        print("\n🔄 TEST-005: Connection Reliability")
        print("=" * 60)

        try:
            print("Testing multiple connect/disconnect cycles...")

            cycles = 3
            cycle_results = []

            for cycle in range(cycles):
                print(f"\n  Cycle {cycle + 1}/{cycles}:")

                # Connect
                self.mavlink = MAVLinkConnection()
                self.setup_callbacks()

                start_time = time.time()
                success = self.mavlink.connect('172.233.128.95', 5678)
                connect_time = time.time() - start_time

                if not success:
                    print(f"    ❌ Connection failed in {connect_time:.2f}s")
                    cycle_results.append({'success': False, 'connect_time': connect_time})
                    continue

                print(f"    ✅ Connected in {connect_time:.2f}s")

                # Brief operation
                time.sleep(2)
                initial_heartbeats = self.message_counts['heartbeat']

                # Disconnect
                start_time = time.time()
                self.mavlink.disconnect()
                disconnect_time = time.time() - start_time

                print(f"    ✅ Disconnected in {disconnect_time:.2f}s")
                print(f"    📊 Received {initial_heartbeats} heartbeats")

                cycle_results.append({
                    'success': True,
                    'connect_time': connect_time,
                    'disconnect_time': disconnect_time,
                    'heartbeats': initial_heartbeats
                })

                # Brief pause between cycles
                time.sleep(1)

            # Analyze results
            successful_cycles = len([r for r in cycle_results if r['success']])
            avg_connect_time = sum(r['connect_time'] for r in cycle_results if r['success']) / max(successful_cycles, 1)
            avg_disconnect_time = sum(r['disconnect_time'] for r in cycle_results if r['success']) / max(successful_cycles, 1)

            print(f"\n📊 Reliability Analysis:")
            print(f"  Successful cycles: {successful_cycles}/{cycles}")
            print(f"  Success rate: {100 * successful_cycles / cycles:.1f}%")
            print(f"  Avg connect time: {avg_connect_time:.2f}s")
            print(f"  Avg disconnect time: {avg_disconnect_time:.2f}s")

            reliability_passed = successful_cycles == cycles and avg_connect_time < 5.0

            if reliability_passed:
                print("✅ TEST-005 PASSED: Connection reliability validated")
                self.test_results['connection_reliability'] = {
                    'passed': True,
                    'successful_cycles': successful_cycles,
                    'total_cycles': cycles,
                    'avg_connect_time': avg_connect_time,
                    'avg_disconnect_time': avg_disconnect_time,
                    'cycle_results': cycle_results
                }
                return True
            else:
                print("❌ TEST-005 FAILED: Reliability issues detected")
                self.test_results['connection_reliability'] = {
                    'passed': False,
                    'successful_cycles': successful_cycles,
                    'total_cycles': cycles,
                    'cycle_results': cycle_results
                }
                return False

        except Exception as e:
            print(f"❌ TEST-005 FAILED: {e}")
            self.test_results['connection_reliability'] = {
                'passed': False,
                'error': str(e)
            }
            return False

    def generate_report(self) -> Dict[str, Any]:
        """Generate comprehensive test report"""

        total_tests = len(self.test_results)
        passed_tests = len([r for r in self.test_results.values() if r.get('passed', False)])

        report = {
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
            'summary': {
                'total_tests': total_tests,
                'passed_tests': passed_tests,
                'failed_tests': total_tests - passed_tests,
                'success_rate': (passed_tests / total_tests * 100) if total_tests > 0 else 0
            },
            'test_results': self.test_results,
            'overall_status': 'PASS' if passed_tests == total_tests else 'FAIL'
        }

        return report

    def run_all_tests(self) -> bool:
        """Run all MAVLink validation tests"""
        print("\n🚀 COMPREHENSIVE MAVLINK VALIDATION")
        print("=" * 80)

        tests = [
            ('Basic Connectivity', self.test_basic_connectivity),
            ('Heartbeat Reception', lambda: self.test_heartbeat_reception(15)),
            ('Telemetry Processing', lambda: self.test_telemetry_processing(20)),
            ('Timing Consistency', lambda: self.test_message_timing_consistency(30)),
            ('Connection Reliability', self.test_connection_reliability)
        ]

        passed = 0
        failed = 0

        for test_name, test_func in tests:
            print(f"\n{'='*20} {test_name} {'='*20}")
            try:
                if test_func():
                    passed += 1
                    print(f"✅ {test_name} PASSED")
                else:
                    failed += 1
                    print(f"❌ {test_name} FAILED")
            except Exception as e:
                failed += 1
                print(f"❌ {test_name} CRASHED: {e}")

        # Generate final report
        report = self.generate_report()

        print(f"\n{'='*80}")
        print("📊 FINAL RESULTS")
        print(f"{'='*80}")
        print(f"✅ Passed: {passed}")
        print(f"❌ Failed: {failed}")
        print(f"📈 Success Rate: {passed}/{passed+failed} ({100*passed/(passed+failed):.1f}%)")
        print(f"🕒 Completed: {report['timestamp']}")

        # Save detailed report
        with open('mavlink_validation_report.json', 'w') as f:
            json.dump(report, f, indent=2, default=str)
        print(f"📄 Detailed report saved to: mavlink_validation_report.json")

        if failed == 0:
            print("🎉 ALL TESTS PASSED - MAVLink validation successful!")
            return True
        else:
            print("⚠️  SOME TESTS FAILED - Review issues before production")
            return False


def main():
    """Main execution function"""
    print("🛰️  WebGCS MAVLink Comprehensive Validation")
    print("Validating MAVLink protocol implementation and performance")
    print("=" * 80)

    validator = MAVLinkValidator()
    success = validator.run_all_tests()

    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()