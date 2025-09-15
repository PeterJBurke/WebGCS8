#!/usr/bin/env python3
"""
Simple page load test
"""

from playwright.sync_api import sync_playwright
import time

def test_simple_load():
    """Test basic page loading"""
    print("🎭 SIMPLE PAGE LOAD TEST")
    print("="*40)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            print("✅ Page loaded")

            title = page.title()
            print(f"📄 Title: {title}")

            # Take screenshot
            page.screenshot(path="simple_load.png")
            print("📸 Screenshot saved")

            # Check if any elements exist
            elements = [
                "#connection-status",
                "#main-connection-status",
                "#connect-btn",
                "#disconnect-btn"
            ]

            for elem in elements:
                try:
                    count = page.locator(elem).count()
                    if count > 0:
                        text = page.locator(elem).text_content()
                        print(f"✅ {elem}: '{text}'")
                    else:
                        print(f"❌ {elem}: Not found")
                except Exception as e:
                    print(f"❌ {elem}: Error - {e}")

        except Exception as e:
            print(f"❌ Page load failed: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_simple_load()