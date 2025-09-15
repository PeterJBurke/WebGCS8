#!/usr/bin/env python3
"""
Debug mobile layout issues for Mobile Large viewport
"""

from playwright.sync_api import sync_playwright
import time

def debug_mobile_layout():
    """Debug mobile layout calculations"""
    print("🔍 DEBUGGING MOBILE LAYOUT")
    print("=" * 50)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        try:
            # Set to Mobile Large viewport (failing case)
            page.set_viewport_size({"width": 576, "height": 768})
            page.goto("http://localhost:8080", timeout=15000)
            time.sleep(3)

            # Get detailed layout information
            layout_info = page.evaluate("""() => {
                const canvas = document.querySelector('#vfr-hud');
                const container = canvas.parentElement;
                const cardBody = container.closest('.card-body');
                const card = cardBody.closest('.card');
                const colDiv = card.closest('.col-md-6');

                const canvasRect = canvas.getBoundingClientRect();
                const containerRect = container.getBoundingClientRect();
                const cardBodyRect = cardBody.getBoundingClientRect();
                const cardRect = card.getBoundingClientRect();
                const colRect = colDiv.getBoundingClientRect();
                const bodyRect = document.body.getBoundingClientRect();

                const viewport = {width: window.innerWidth, height: window.innerHeight};
                const topLeft25 = {width: viewport.width * 0.5, height: viewport.height * 0.5};

                // Get computed styles
                const colStyles = window.getComputedStyle(colDiv);
                const cardStyles = window.getComputedStyle(card);
                const cardBodyStyles = window.getComputedStyle(cardBody);

                return {
                    viewport: viewport,
                    topLeft25: topLeft25,
                    elements: {
                        body: {width: bodyRect.width, height: bodyRect.height},
                        col: {
                            width: colRect.width,
                            height: colRect.height,
                            x: colRect.x,
                            y: colRect.y,
                            paddingLeft: colStyles.paddingLeft,
                            paddingRight: colStyles.paddingRight,
                            marginLeft: colStyles.marginLeft,
                            marginRight: colStyles.marginRight
                        },
                        card: {
                            width: cardRect.width,
                            height: cardRect.height,
                            x: cardRect.x,
                            y: cardRect.y,
                            paddingLeft: cardStyles.paddingLeft,
                            paddingRight: cardStyles.paddingRight
                        },
                        cardBody: {
                            width: cardBodyRect.width,
                            height: cardBodyRect.height,
                            x: cardBodyRect.x,
                            y: cardBodyRect.y,
                            paddingLeft: cardBodyStyles.paddingLeft,
                            paddingRight: cardBodyStyles.paddingRight
                        },
                        container: {
                            width: containerRect.width,
                            height: containerRect.height,
                            x: containerRect.x,
                            y: containerRect.y
                        },
                        canvas: {
                            width: canvas.width,
                            height: canvas.height,
                            renderedWidth: canvasRect.width,
                            renderedHeight: canvasRect.height,
                            x: canvasRect.x,
                            y: canvasRect.y,
                            right: canvasRect.right,
                            bottom: canvasRect.bottom
                        }
                    }
                };
            }""")

            print(f"Viewport: {layout_info['viewport']['width']}x{layout_info['viewport']['height']}")
            print(f"Top-left 25% boundary: {layout_info['topLeft25']['width']}x{layout_info['topLeft25']['height']}")
            print()

            # Print element hierarchy
            elements = layout_info['elements']
            print("ELEMENT HIERARCHY:")
            print(f"  Body: {elements['body']['width']}w x {elements['body']['height']}h")
            print(f"  Col (.col-md-6): {elements['col']['width']}w x {elements['col']['height']}h at ({elements['col']['x']}, {elements['col']['y']})")
            print(f"    Padding: {elements['col']['paddingLeft']} | {elements['col']['paddingRight']}")
            print(f"    Margin: {elements['col']['marginLeft']} | {elements['col']['marginRight']}")
            print(f"  Card: {elements['card']['width']}w x {elements['card']['height']}h at ({elements['card']['x']}, {elements['card']['y']})")
            print(f"    Padding: {elements['card']['paddingLeft']} | {elements['card']['paddingRight']}")
            print(f"  Card Body: {elements['cardBody']['width']}w x {elements['cardBody']['height']}h at ({elements['cardBody']['x']}, {elements['cardBody']['y']})")
            print(f"    Padding: {elements['cardBody']['paddingLeft']} | {elements['cardBody']['paddingRight']}")
            print(f"  Container: {elements['container']['width']}w x {elements['container']['height']}h at ({elements['container']['x']}, {elements['container']['y']})")
            print(f"  Canvas: {elements['canvas']['width']}x{elements['canvas']['height']} (rendered: {elements['canvas']['renderedWidth']}x{elements['canvas']['renderedHeight']})")
            print(f"    Position: ({elements['canvas']['x']}, {elements['canvas']['y']}) to ({elements['canvas']['right']}, {elements['canvas']['bottom']})")
            print()

            # Calculate overflow
            canvas_right = elements['canvas']['right']
            width_limit = layout_info['topLeft25']['width']
            overflow = canvas_right - width_limit

            print(f"OVERFLOW ANALYSIS:")
            print(f"  Canvas right edge: {canvas_right}")
            print(f"  25% width limit: {width_limit}")
            print(f"  Overflow: {overflow:.1f}px")

            # Show why this is happening
            print(f"\nISSUE ANALYSIS:")
            print(f"  The .col-md-6 div is {elements['col']['width']}px wide")
            print(f"  Canvas container has width {elements['container']['width']}px")
            print(f"  For Mobile Large (576px), 25% width = {layout_info['topLeft25']['width']}px")
            print(f"  But col width ({elements['col']['width']}px) > 25% limit ({layout_info['topLeft25']['width']}px)")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            time.sleep(2)
            browser.close()

if __name__ == '__main__':
    debug_mobile_layout()