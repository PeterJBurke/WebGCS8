#!/usr/bin/env python3
"""
Test connection status display using Playwright MCP
"""

from playwright.sync_api import sync_playwright
import time

def test_connection_status():
    """Test if top-right status shows Connected/Disconnected"""
    print("🎭 PLAYWRIGHT MCP: Testing Connection Status Display")
    print("="*70)

    with sync_playwright() as p:
        print("🚀 Launching browser...")
        browser = p.chromium.launch(headless=False, slow_mo=1000)

        try:
            page = browser.new_page()
            page.set_viewport_size({"width": 1920, "height": 1080})

            print("🌐 Navigating to http://localhost:8080...")
            page.goto("http://localhost:8080", timeout=30000)
            print("✅ Page loaded successfully")

            # Take initial screenshot
            page.screenshot(path="initial_status.png")
            print("📸 Initial screenshot saved")

            # Look for status text in top-right area
            print("\n🔍 Looking for connection status text...")

            # Try multiple possible selectors for status text
            status_selectors = [
                ".connection-status",
                "#connection-status",
                ".status-text",
                ".navbar-text",
                ".status",
                "text=Connected",
                "text=Disconnected",
                "text=Status:",
                "*:has-text('Connected')",
                "*:has-text('Disconnected')",
                "*:has-text('Status')"
            ]

            initial_status = None
            for selector in status_selectors:
                try:
                    elements = page.locator(selector)
                    if elements.count() > 0:
                        for i in range(elements.count()):
                            text = elements.nth(i).text_content()
                            print(f"📊 Found status element '{selector}': '{text}'")
                            if not initial_status and ('Connected' in text or 'Disconnected' in text or 'Status' in text):
                                initial_status = text
                except:
                    continue

            if not initial_status:
                print("⚠️ No specific status text found - checking all text in top area")
                # Look for any text in the top portion of the page
                top_area = page.locator("body").first
                all_text = top_area.text_content()
                print(f"📋 All page text (first 500 chars): {all_text[:500]}...")

            print(f"\n📊 Initial status: {initial_status if initial_status else 'No status text found'}")

            # Check current state of Connect button
            connect_btn = page.locator("#connect-btn")
            if connect_btn.count() > 0:
                is_disabled = connect_btn.get_attribute("disabled")
                btn_text = connect_btn.text_content()
                print(f"🔘 Connect button: '{btn_text}', disabled: {is_disabled is not None}")

                if is_disabled:
                    print("ℹ️  Connect button is disabled - system may already be connected")
                else:
                    print("🖱️ Clicking Connect button...")
                    connect_btn.click()

                    # Wait for potential status change
                    print("⏱️ Waiting 5 seconds for status update...")
                    time.sleep(5)

                    # Take screenshot after connect
                    page.screenshot(path="after_connect.png")
                    print("📸 After-connect screenshot saved")

                    # Check status again
                    print("\n🔍 Checking status after Connect click...")
                    connect_status = None
                    for selector in status_selectors:
                        try:
                            elements = page.locator(selector)
                            if elements.count() > 0:
                                for i in range(elements.count()):
                                    text = elements.nth(i).text_content()
                                    if 'Connected' in text or 'Disconnected' in text:
                                        connect_status = text
                                        print(f"📊 Status after connect: '{text}'")
                        except:
                            continue

                    if not connect_status:
                        print("⚠️ Still no status text found after connect")

                    # Now test Disconnect button
                    disconnect_btn = page.locator("#disconnect-btn")
                    if disconnect_btn.count() > 0:
                        is_disabled = disconnect_btn.get_attribute("disabled")
                        if not is_disabled:
                            print("\n🖱️ Clicking Disconnect button...")
                            disconnect_btn.click()

                            # Wait for status change
                            print("⏱️ Waiting 3 seconds for status update...")
                            time.sleep(3)

                            # Take screenshot after disconnect
                            page.screenshot(path="after_disconnect.png")
                            print("📸 After-disconnect screenshot saved")

                            # Check final status
                            print("\n🔍 Checking status after Disconnect click...")
                            disconnect_status = None
                            for selector in status_selectors:
                                try:
                                    elements = page.locator(selector)
                                    if elements.count() > 0:
                                        for i in range(elements.count()):
                                            text = elements.nth(i).text_content()
                                            if 'Connected' in text or 'Disconnected' in text:
                                                disconnect_status = text
                                                print(f"📊 Status after disconnect: '{text}'")
                                except:
                                    continue

                            if not disconnect_status:
                                print("⚠️ Still no status text found after disconnect")

                        else:
                            print("⚠️ Disconnect button is disabled")
                    else:
                        print("❌ Disconnect button not found")

            else:
                print("❌ Connect button not found")

            # Final analysis
            print("\n📋 SUMMARY:")
            print(f"Initial status: {initial_status if initial_status else 'Not found'}")
            print(f"After connect: {connect_status if 'connect_status' in locals() else 'Not tested'}")
            print(f"After disconnect: {disconnect_status if 'disconnect_status' in locals() else 'Not tested'}")

        except Exception as e:
            print(f"❌ Test failed: {e}")
            page.screenshot(path="error_status_test.png")

        finally:
            print("🔚 Closing browser...")
            browser.close()

if __name__ == '__main__':
    test_connection_status()