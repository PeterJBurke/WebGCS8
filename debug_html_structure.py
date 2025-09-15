#!/usr/bin/env python3
"""
Debug HTML structure to identify column issues
"""

from playwright.sync_api import sync_playwright
import time

def debug_html_structure():
    """Debug HTML structure for columns"""
    print("🔍 DEBUGGING HTML STRUCTURE")
    print("=" * 50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        try:
            # Set to Mobile Large viewport
            page.set_viewport_size({"width": 576, "height": 768})
            cache_buster = str(int(time.time()))
            page.goto(f"http://localhost:8080?v={cache_buster}", timeout=15000)
            time.sleep(3)

            # Get all column elements
            column_info = page.evaluate("""() => {
                const rowElement = document.querySelector('.row');
                const allColumns = rowElement.querySelectorAll('[class*="col-"]');

                const columns = Array.from(allColumns).map((col, index) => {
                    const rect = col.getBoundingClientRect();
                    return {
                        index: index,
                        className: col.className,
                        id: col.id || 'no-id',
                        width: rect.width,
                        x: rect.x,
                        right: rect.right,
                        innerHTML: col.innerHTML.substring(0, 100) + '...'
                    };
                });

                return columns;
            }""")

            print("ALL COLUMN ELEMENTS:")
            for col in column_info:
                print(f"  [{col['index']}] {col['className']}")
                print(f"      ID: {col['id']}")
                print(f"      Width: {col['width']}px, Position: x={col['x']} to {col['right']}")
                print(f"      Content: {col['innerHTML'][:50]}...")
                print()

            # Check what the test is finding
            test_selection = page.evaluate("""() => {
                const row = document.querySelector('.row');
                const firstChild = row.querySelector('div:first-child');
                const lastChild = row.querySelector('div:last-child');

                return {
                    firstChild: {
                        className: firstChild.className,
                        rect: firstChild.getBoundingClientRect()
                    },
                    lastChild: {
                        className: lastChild.className,
                        rect: lastChild.getBoundingClientRect()
                    }
                };
            }""")

            print("TEST SELECTION LOGIC:")
            print(f"  First child: {test_selection['firstChild']['className']}")
            print(f"    Width: {test_selection['firstChild']['rect']['width']}px")
            print(f"  Last child: {test_selection['lastChild']['className']}")
            print(f"    Width: {test_selection['lastChild']['rect']['width']}px")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            time.sleep(2)
            browser.close()

if __name__ == '__main__':
    debug_html_structure()