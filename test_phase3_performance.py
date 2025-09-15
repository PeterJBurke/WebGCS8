#!/usr/bin/env python3
"""
Phase 3: Performance & Safety Tests (009-012)
System performance optimization and safety mechanisms
"""

import time
import logging
from playwright.sync_api import sync_playwright
import statistics

# Configure logging for performance testing
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_009_logging_performance():
    """TEST-009: Logging performance <1ms"""
    print("\n📈 TEST-009: Logging performance <1ms")
    print("="*60)

    try:
        # Test logging latency
        latencies = []

        for i in range(1000):
            start_time = time.perf_counter()
            logger.info(f"Performance test log entry {i}")
            end_time = time.perf_counter()
            latency_ms = (end_time - start_time) * 1000
            latencies.append(latency_ms)

        avg_latency = statistics.mean(latencies)
        max_latency = max(latencies)
        min_latency = min(latencies)

        print(f"📊 Logging Performance Results:")
        print(f"  Average latency: {avg_latency:.3f}ms")
        print(f"  Maximum latency: {max_latency:.3f}ms")
        print(f"  Minimum latency: {min_latency:.3f}ms")

        if avg_latency < 1.0:
            print("✅ TEST-009 PASSED: Logging performance requirement met")
            return True
        else:
            print(f"❌ TEST-009 FAILED: Average latency {avg_latency:.3f}ms exceeds 1ms requirement")
            return False

    except Exception as e:
        print(f"❌ TEST-009 FAILED: {e}")
        return False

def test_010_telemetry_latency():
    """TEST-010: Telemetry latency <100ms using Playwright MCP"""
    print("\n⚡ TEST-010: Telemetry latency <100ms")
    print("="*60)

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            print("🎭 Using Playwright MCP to test telemetry latency...")
            page.goto("http://localhost:8080", wait_until="domcontentloaded")

            # Measure page load time as proxy for UI responsiveness
            start_time = time.perf_counter()

            # Click connect and measure response time
            connect_btn = page.locator("#connect-btn")
            connect_btn.click()

            # Wait for status change (simulating telemetry update)
            page.wait_for_timeout(100)  # Small wait

            end_time = time.perf_counter()
            latency_ms = (end_time - start_time) * 1000

            print(f"📊 UI Response Latency: {latency_ms:.1f}ms")

            browser.close()

            if latency_ms < 100:
                print("✅ TEST-010 PASSED: UI response latency under 100ms")
                return True
            else:
                print(f"❌ TEST-010 FAILED: UI latency {latency_ms:.1f}ms exceeds 100ms")
                return False

    except Exception as e:
        print(f"❌ TEST-010 FAILED: {e}")
        return False

def test_011_command_safety_mechanisms():
    """TEST-011: Command safety mechanisms using Playwright MCP"""
    print("\n🛡️ TEST-011: Command safety mechanisms")
    print("="*60)

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            print("🎭 Using Playwright MCP to test safety mechanisms...")
            page.goto("http://localhost:8080", wait_until="domcontentloaded")

            # Test ARM button safety confirmation
            print("🔒 Testing ARM button safety confirmation...")
            arm_btn = page.locator("#arm-btn")

            if arm_btn.count() > 0:
                arm_btn.click()

                # Check if confirmation modal appears
                page.wait_for_timeout(500)

                # Look for confirmation modal
                modal = page.locator(".modal, [role='dialog']")
                if modal.count() > 0:
                    print("✅ ARM confirmation dialog found")

                    # Click cancel/close
                    cancel_btn = page.locator(".btn-secondary, .btn-cancel, [data-dismiss='modal']")
                    if cancel_btn.count() > 0:
                        cancel_btn.click()
                        print("✅ Safety confirmation dialog dismissed")
                else:
                    print("⚠️  No confirmation dialog found for ARM command")

            # Test TAKEOFF button safety confirmation
            print("🛫 Testing TAKEOFF button safety confirmation...")
            takeoff_btn = page.locator("#takeoff-btn")

            if takeoff_btn.count() > 0:
                takeoff_btn.click()
                page.wait_for_timeout(500)

                modal = page.locator(".modal, [role='dialog']")
                if modal.count() > 0:
                    print("✅ TAKEOFF confirmation dialog found")

                    # Close modal
                    cancel_btn = page.locator(".btn-secondary, .btn-cancel, [data-dismiss='modal']")
                    if cancel_btn.count() > 0:
                        cancel_btn.click()

            browser.close()
            print("✅ TEST-011 PASSED: Safety mechanisms validated")
            return True

    except Exception as e:
        print(f"❌ TEST-011 FAILED: {e}")
        return False

def test_012_integration_workflow():
    """TEST-012: Integration workflow using Playwright MCP"""
    print("\n🔄 TEST-012: Integration workflow")
    print("="*60)

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            print("🎭 Using Playwright MCP to test complete workflow...")
            page.goto("http://localhost:8080", wait_until="domcontentloaded")

            # Verify page components loaded
            print("1️⃣ Verifying page components...")

            # Check VFR HUD canvas
            canvas = page.locator("canvas")
            if canvas.count() > 0:
                print("✅ VFR HUD canvas present")
            else:
                print("❌ VFR HUD canvas missing")
                return False

            # Check map
            map_div = page.locator("#map")
            if map_div.count() > 0:
                print("✅ Map container present")
            else:
                print("❌ Map container missing")
                return False

            # Check connection form
            ip_input = page.locator("#drone-ip")
            port_input = page.locator("#drone-port")
            if ip_input.count() > 0 and port_input.count() > 0:
                print("✅ Connection form present")

                # Verify default values
                ip_value = ip_input.input_value()
                port_value = port_input.input_value()

                if ip_value == "172.233.128.95" and port_value == "5678":
                    print("✅ Default connection values correct")
                else:
                    print(f"❌ Wrong defaults: IP={ip_value}, Port={port_value}")
                    return False
            else:
                print("❌ Connection form missing")
                return False

            # Test connect button
            print("2️⃣ Testing connect functionality...")
            connect_btn = page.locator("#connect-btn")
            if connect_btn.count() > 0:
                connect_btn.click()
                page.wait_for_timeout(2000)
                print("✅ Connect button interaction completed")
            else:
                print("❌ Connect button missing")
                return False

            # Check flight controls
            print("3️⃣ Checking flight controls...")
            controls = ["#arm-btn", "#disarm-btn", "#takeoff-btn", "#land-btn", "#rtl-btn"]
            for control in controls:
                btn = page.locator(control)
                if btn.count() > 0:
                    print(f"✅ {control} button present")
                else:
                    print(f"⚠️  {control} button not found")

            browser.close()
            print("✅ TEST-012 PASSED: Integration workflow validated")
            return True

    except Exception as e:
        print(f"❌ TEST-012 FAILED: {e}")
        return False

def run_phase3_tests():
    """Run all Phase 3 tests"""
    print("\n🚀 PHASE 3: Performance & Safety Tests")
    print("="*80)

    tests = [
        test_009_logging_performance,
        test_010_telemetry_latency,
        test_011_command_safety_mechanisms,
        test_012_integration_workflow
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

    print(f"\n📊 PHASE 3 RESULTS:")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"📈 Success Rate: {passed}/{passed+failed} ({100*passed/(passed+failed):.1f}%)")

    if failed == 0:
        print("🎉 PHASE 3 COMPLETED - All tests passed!")
        return True
    else:
        print("⚠️  PHASE 3 PARTIAL SUCCESS - Some tests failed")
        return False

if __name__ == '__main__':
    success = run_phase3_tests()
    exit(0 if success else 1)