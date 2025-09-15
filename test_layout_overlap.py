#!/usr/bin/env python3
"""
Test layout overlap - verify map and HUD don't overlap
"""

from playwright.sync_api import sync_playwright
import time

def test_layout_overlap():
    """Test TEST-043: Map and HUD Horizontal Separation"""
    print("🖥️ TESTING MAP AND HUD LAYOUT OVERLAP")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # Capture ALL console messages
        def handle_console(msg):
            print(f"🟦 [{msg.type}] {msg.text}")

        page.on("console", handle_console)

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)

            print("\n📏 TEST-043: Map and HUD Horizontal Separation")

            # Test left column (HUD) and right column (map) don't overlap
            left_column = page.locator(".col-md-6").first
            right_column = page.locator(".col-md-6").last

            if left_column.count() > 0 and right_column.count() > 0:
                left_box = left_column.bounding_box()
                right_box = right_column.bounding_box()

                print(f"   Left column box: {left_box}")
                print(f"   Right column box: {right_box}")

                # Check for horizontal overlap
                left_right = left_box['x'] + left_box['width']
                right_left = right_box['x']

                overlap = left_right > right_left
                print(f"   Left column ends at: {left_right}px")
                print(f"   Right column starts at: {right_left}px")
                print(f"   Horizontal overlap: {'YES - FAILED' if overlap else 'NO - PASSED'}")
            else:
                print("   ❌ FAIL: Could not find both columns")

            print("\n📐 TEST-044: HUD Canvas Size Constraints")

            # Test HUD canvas dimensions
            hud_canvas = page.locator("#vfr-hud")
            if hud_canvas.count() > 0:
                canvas_box = hud_canvas.bounding_box()
                print(f"   HUD canvas box: {canvas_box}")

                # Check if canvas exceeds expected dimensions (800x600)
                width_ok = canvas_box['width'] <= 800
                height_ok = canvas_box['height'] <= 600

                print(f"   Canvas width: {canvas_box['width']}px ({'PASSED' if width_ok else 'FAILED - exceeds 800px'})")
                print(f"   Canvas height: {canvas_box['height']}px ({'PASSED' if height_ok else 'FAILED - exceeds 600px'})")
            else:
                print("   ❌ FAIL: Could not find HUD canvas")

            print("\n📐 TEST-045: Map Container Size Validation")

            # Test map container
            map_container = page.locator(".map-container")
            map_element = page.locator("#map")

            if map_container.count() > 0:
                container_box = map_container.bounding_box()
                print(f"   Map container box: {container_box}")

                # Check if container height is 600px
                height_ok = abs(container_box['height'] - 600) <= 10  # Allow 10px tolerance
                print(f"   Container height: {container_box['height']}px ({'PASSED' if height_ok else 'FAILED - should be ~600px'})")
            else:
                print("   ❌ FAIL: Could not find map container")

            if map_element.count() > 0:
                map_box = map_element.bounding_box()
                print(f"   Map element box: {map_box}")
            else:
                print("   ❌ FAIL: Could not find map element")

            print("\n📊 TEST-046: Responsive Layout Breakpoint Testing")

            # Test different viewport sizes
            viewports = [
                (1200, 800, "Desktop"),
                (768, 1024, "Tablet"),
                (576, 812, "Mobile")
            ]

            for width, height, device_name in viewports:
                print(f"\n   Testing {device_name} viewport: {width}x{height}")
                page.set_viewport_size({"width": width, "height": height})
                time.sleep(1)

                columns = page.locator(".col-md-6")
                if columns.count() >= 2:
                    left_box = columns.first.bounding_box()
                    right_box = columns.last.bounding_box()

                    # Check if columns stack vertically on mobile
                    if width < 768:  # Bootstrap md breakpoint
                        vertical_stack = left_box['y'] + left_box['height'] <= right_box['y'] + 20  # 20px tolerance
                        print(f"   Mobile stacking: {'PASSED' if vertical_stack else 'FAILED - columns should stack vertically'}")
                    else:
                        # Check horizontal separation on larger screens
                        left_right = left_box['x'] + left_box['width']
                        right_left = right_box['x']
                        overlap = left_right > right_left
                        print(f"   Horizontal separation: {'FAILED - overlap detected' if overlap else 'PASSED'}")
                else:
                    print(f"   ❌ FAIL: Could not find columns for {device_name}")

            # Reset to desktop viewport
            page.set_viewport_size({"width": 1200, "height": 800})

            print("\n📋 LAYOUT TEST SUMMARY:")
            print("✅ Layout tests completed - check results above for any failures")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_layout_overlap()