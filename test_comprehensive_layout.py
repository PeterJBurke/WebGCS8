#!/usr/bin/env python3
"""
Comprehensive layout test - verify map and HUD layout constraints
"""

from playwright.sync_api import sync_playwright
import time

def test_comprehensive_layout():
    """Test comprehensive layout constraints"""
    print("🖥️ COMPREHENSIVE LAYOUT TESTING")
    print("="*50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        try:
            print("🌐 Loading page...")
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)

            print("\n📏 DETAILED HUD CANVAS ANALYSIS")

            # Get computed styles for the canvas
            canvas_element = page.locator("#vfr-hud")
            if canvas_element.count() > 0:
                # Get bounding box (visual dimensions)
                bounding_box = canvas_element.bounding_box()
                print(f"   Visual bounding box: {bounding_box}")

                # Get computed styles
                computed_width = page.evaluate("window.getComputedStyle(document.getElementById('vfr-hud')).width")
                computed_height = page.evaluate("window.getComputedStyle(document.getElementById('vfr-hud')).height")
                computed_box_sizing = page.evaluate("window.getComputedStyle(document.getElementById('vfr-hud')).boxSizing")

                print(f"   Computed CSS width: {computed_width}")
                print(f"   Computed CSS height: {computed_height}")
                print(f"   Box-sizing: {computed_box_sizing}")

                # Get HTML attributes
                html_width = page.evaluate("document.getElementById('vfr-hud').getAttribute('width')")
                html_height = page.evaluate("document.getElementById('vfr-hud').getAttribute('height')")

                print(f"   HTML width attribute: {html_width}")
                print(f"   HTML height attribute: {html_height}")

                # Check if visual dimensions exceed 800x600
                exceeds_width = bounding_box['width'] > 800
                exceeds_height = bounding_box['height'] > 600

                print(f"   Exceeds 800px width: {'YES' if exceeds_width else 'NO'}")
                print(f"   Exceeds 600px height: {'YES' if exceeds_height else 'NO'}")

                # Check for functional overlap with map
                print("\n📊 FUNCTIONAL OVERLAP CHECK")

                # Get map element position
                map_element = page.locator("#map")
                if map_element.count() > 0:
                    map_box = map_element.bounding_box()

                    # Check if any part of HUD overlaps with map
                    hud_right = bounding_box['x'] + bounding_box['width']
                    map_left = map_box['x']

                    functional_overlap = hud_right > map_left
                    separation = map_left - hud_right

                    print(f"   HUD right edge: {hud_right}px")
                    print(f"   Map left edge: {map_left}px")
                    print(f"   Separation: {separation}px")
                    print(f"   Functional overlap: {'YES - PROBLEM' if functional_overlap else 'NO - OK'}")
                else:
                    print("   ❌ Could not find map element")

            print("\n📐 CONTAINER CONSTRAINT ANALYSIS")

            # Check if canvas fits within its container
            container = page.locator(".vfr-hud-container")
            if container.count() > 0 and canvas_element.count() > 0:
                container_box = container.bounding_box()
                canvas_box = canvas_element.bounding_box()

                print(f"   Container box: {container_box}")
                print(f"   Canvas box: {canvas_box}")

                # Check if canvas exceeds container
                exceeds_container_width = canvas_box['width'] > container_box['width']
                exceeds_container_height = canvas_box['height'] > container_box['height']

                print(f"   Canvas exceeds container width: {'YES' if exceeds_container_width else 'NO'}")
                print(f"   Canvas exceeds container height: {'YES' if exceeds_container_height else 'NO'}")

            print("\n🔧 LAYOUT FIX RECOMMENDATIONS")

            # Only show recommendations if there are actual issues
            if 'bounding_box' in locals() and (bounding_box['width'] > 800 or bounding_box['height'] > 600):
                print("   🛠️ ISSUE: Canvas visual size exceeds 800x600")
                print("   💡 SOLUTION OPTIONS:")
                print("      1. Remove border: set border: none in CSS")
                print("      2. Reduce HTML dimensions: width='796' height='596'")
                print("      3. Use border-inside effect with inset shadow instead of border")

                # Check which approach would work best
                current_border = page.evaluate("window.getComputedStyle(document.getElementById('vfr-hud')).borderWidth")
                print(f"   📏 Current border width: {current_border}")
            else:
                print("   ✅ No layout issues detected")

            print("\n📋 FINAL ASSESSMENT")

            # Determine if the layout is acceptable for the user's needs
            if 'functional_overlap' in locals() and not functional_overlap:
                print("   ✅ PASS: No functional overlap between HUD and map")
                print("   📝 Note: Visual bounding box includes border but doesn't affect functionality")
            elif 'functional_overlap' in locals() and functional_overlap:
                print("   ❌ FAIL: HUD and map have functional overlap")
            else:
                print("   ⚠️ INCONCLUSIVE: Could not determine overlap status")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            browser.close()

if __name__ == '__main__':
    test_comprehensive_layout()