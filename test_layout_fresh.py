#!/usr/bin/env python3
"""
Test layout with fresh browser session (no cache)
"""

from playwright.sync_api import sync_playwright
import time

def test_layout_fresh():
    """Test layout with cache disabled"""
    print("🖥️ FRESH LAYOUT TEST (NO CACHE)")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        context = browser.new_context()
        page = context.new_page()

        try:
            print("🌐 Loading page with no cache...")
            page.goto("http://localhost:8080", timeout=15000)

            # Force reload to ensure fresh content
            page.reload()
            time.sleep(3)

            # Get current HTML content to verify changes
            html_width = page.evaluate("document.getElementById('vfr-hud').getAttribute('width')")
            html_height = page.evaluate("document.getElementById('vfr-hud').getAttribute('height')")

            print(f"Current HTML width: {html_width}")
            print(f"Current HTML height: {html_height}")

            # Get computed styles
            computed_width = page.evaluate("window.getComputedStyle(document.getElementById('vfr-hud')).width")
            computed_height = page.evaluate("window.getComputedStyle(document.getElementById('vfr-hud')).height")

            print(f"Computed CSS width: {computed_width}")
            print(f"Computed CSS height: {computed_height}")

            # Get bounding box
            canvas_element = page.locator("#vfr-hud")
            if canvas_element.count() > 0:
                bounding_box = canvas_element.bounding_box()
                print(f"Visual bounding box: {bounding_box}")

                # Check overlap
                map_element = page.locator("#map")
                if map_element.count() > 0:
                    map_box = map_element.bounding_box()

                    hud_right = bounding_box['x'] + bounding_box['width']
                    map_left = map_box['x']

                    functional_overlap = hud_right > map_left
                    separation = map_left - hud_right

                    print(f"\nOverlap Analysis:")
                    print(f"   HUD right edge: {hud_right}px")
                    print(f"   Map left edge: {map_left}px")
                    print(f"   Separation: {separation}px")
                    print(f"   Functional overlap: {'YES - PROBLEM' if functional_overlap else 'NO - GOOD'}")

                    if functional_overlap:
                        print(f"   ❌ CRITICAL: HUD extends {abs(separation)}px into map area!")
                    else:
                        print(f"   ✅ SUCCESS: {separation}px separation between HUD and map")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_layout_fresh()