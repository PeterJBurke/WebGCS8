#!/usr/bin/env python3
"""
Script to run WebGCS UI tests with Playwright
"""

import subprocess
import sys
import os
import requests
import time

def check_server_running(url="http://localhost:8080", max_attempts=5, delay=1):
    """Check if the WebGCS server is running"""
    print(f"Checking if WebGCS server is running at {url}...")

    for attempt in range(max_attempts):
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"✅ Server is running (HTTP {response.status_code})")
                return True
        except requests.exceptions.ConnectionError:
            if attempt < max_attempts - 1:
                print(f"⏳ Server not ready, waiting {delay}s... (attempt {attempt + 1}/{max_attempts})")
                time.sleep(delay)
            else:
                print(f"❌ Server not running at {url}")
                return False
        except Exception as e:
            print(f"❌ Error checking server: {e}")
            return False

    return False

def run_tests():
    """Run the UI tests"""
    if not check_server_running():
        print("\n⚠️  WebGCS server is not running!")
        print("Please start the server first with: uv run python main.py")
        print("Then run this script again.")
        return 1

    print("\n🧪 Running WebGCS UI Tests...")

    # Run all UI tests
    cmd = [
        "uv", "run", "pytest",
        "tests/test_webgcs_ui.py",
        "-v",
        "--tb=short",
        "--maxfail=3"  # Stop after 3 failures
    ]

    try:
        result = subprocess.run(cmd, check=False)
        if result.returncode == 0:
            print("\n✅ All UI tests passed!")
        else:
            print(f"\n❌ Some tests failed (exit code: {result.returncode})")
        return result.returncode
    except KeyboardInterrupt:
        print("\n⚠️  Tests interrupted by user")
        return 1
    except Exception as e:
        print(f"\n❌ Error running tests: {e}")
        return 1

def run_specific_test(test_name):
    """Run a specific test"""
    if not check_server_running():
        print("\n⚠️  WebGCS server is not running!")
        return 1

    print(f"\n🧪 Running specific test: {test_name}")

    cmd = [
        "uv", "run", "pytest",
        f"tests/test_webgcs_ui.py::TestWebGCSUI::{test_name}",
        "-v",
        "--tb=short"
    ]

    try:
        result = subprocess.run(cmd, check=False)
        return result.returncode
    except Exception as e:
        print(f"\n❌ Error running test: {e}")
        return 1

def main():
    """Main function"""
    print("🚁 WebGCS UI Test Runner")
    print("=" * 50)

    if len(sys.argv) > 1:
        test_name = sys.argv[1]
        return run_specific_test(test_name)
    else:
        return run_tests()

if __name__ == "__main__":
    sys.exit(main())