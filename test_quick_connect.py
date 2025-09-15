#!/usr/bin/env python3
"""
Quick test to verify Connect/Disconnect status changes
"""

from playwright.sync_api import sync_playwright
import time

def test_quick_connect():
    """Quick test to see status changes"""
    print("🎭 TESTING: Connect/Disconnect Status Changes")
    print("="*60)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()
        page.goto("http://localhost:8080", timeout=15000)

        try:
            print("📊 INITIAL STATE:")
            # Check navbar status
            navbar_status = page.locator(".navbar-text").text_content()
            print(f"   Navbar: {navbar_status.strip()}")

            # Check connection status element
            status_elem = page.locator("#connection-status").text_content()
            print(f"   Status: {status_elem}")

            # Take screenshot
            page.screenshot(path="before_connect_test.png")

            # Click Connect button
            print("\n🖱️ CLICKING CONNECT...")
            page.locator("#connect-btn").click()

            # Wait for response
            time.sleep(5)

            print("📊 AFTER CONNECT:")
            # Check status again
            navbar_status = page.locator(".navbar-text").text_content()
            print(f"   Navbar: {navbar_status.strip()}")

            status_elem = page.locator("#connection-status").text_content()
            print(f"   Status: {status_elem}")

            # Take screenshot
            page.screenshot(path="after_connect_test.png")

            # Now test Disconnect
            print("\n🖱️ CLICKING DISCONNECT...")
            page.locator("#disconnect-btn").click()

            time.sleep(3)

            print("📊 AFTER DISCONNECT:")
            navbar_status = page.locator(".navbar-text").text_content()
            print(f"   Navbar: {navbar_status.strip()}")

            status_elem = page.locator("#connection-status").text_content()
            print(f"   Status: {status_elem}")

            # Take final screenshot
            page.screenshot(path="after_disconnect_test.png")

            print("\n✅ Test completed - check screenshots!")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_quick_connect()