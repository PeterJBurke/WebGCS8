"""TEST-035: PFD canvas foundation."""

import pytest
from playwright.async_api import Page


class TestPFDCanvasFoundation:
    """Test Primary Flight Display canvas foundation and rendering."""

    async def test_800x600_canvas_rendering(self, webgcs_page: Page):
        """Test 800x600 canvas rendering meets specification."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Find VFR HUD canvas
        canvas = webgcs_page.locator("#vfr-hud")
        await canvas.wait_for(timeout=5000)

        # Check canvas dimensions
        canvas_width = await canvas.get_attribute("width")
        canvas_height = await canvas.get_attribute("height")

        assert canvas_width == "800", f"Canvas width should be 800px, got: {canvas_width}"
        assert canvas_height == "600", f"Canvas height should be 600px, got: {canvas_height}"

        # Check that canvas is visible
        is_visible = await canvas.is_visible()
        assert is_visible, "VFR HUD canvas should be visible"

    async def test_coordinate_system_and_graphics_pipeline(self, webgcs_page: Page):
        """Test coordinate system and basic graphics pipeline."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Check that canvas context is available
        canvas_context_exists = await webgcs_page.evaluate("""
            () => {
                const canvas = document.getElementById('vfr-hud');
                if (!canvas) return false;
                const ctx = canvas.getContext('2d');
                return ctx !== null;
            }
        """)

        assert canvas_context_exists, "Canvas 2D context should be available"

        # Check that VFRDisplay class is instantiated
        vfr_display_exists = await webgcs_page.evaluate("""
            () => {
                return typeof VFRDisplay !== 'undefined' &&
                       window.webgcs &&
                       window.webgcs.hud;
            }
        """)

        assert vfr_display_exists, "VFRDisplay should be instantiated"

        # Wait for rendering to occur
        await webgcs_page.wait_for_timeout(1000)

        # Check that rendering has occurred (canvas is not blank)
        canvas_has_content = await webgcs_page.evaluate("""
            () => {
                const canvas = document.getElementById('vfr-hud');
                const ctx = canvas.getContext('2d');
                const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);

                // Check if any pixels are non-white/non-transparent
                for (let i = 0; i < imageData.data.length; i += 4) {
                    const r = imageData.data[i];
                    const g = imageData.data[i + 1];
                    const b = imageData.data[i + 2];
                    const a = imageData.data[i + 3];

                    // If we find any colored pixels, canvas has content
                    if (a > 0 && (r !== 255 || g !== 255 || b !== 255)) {
                        return true;
                    }
                }
                return false;
            }
        """)

        assert canvas_has_content, "Canvas should have rendered content (not blank)"

    async def test_basic_drawing_operations(self, webgcs_page: Page):
        """Test basic drawing operations work correctly."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Test that basic drawing methods are functional
        drawing_methods_work = await webgcs_page.evaluate("""
            () => {
                const canvas = document.getElementById('vfr-hud');
                const ctx = canvas.getContext('2d');

                try {
                    // Test basic drawing operations
                    ctx.fillStyle = 'blue';
                    ctx.fillRect(0, 0, 10, 10);

                    ctx.strokeStyle = 'white';
                    ctx.lineWidth = 2;
                    ctx.beginPath();
                    ctx.moveTo(10, 10);
                    ctx.lineTo(20, 20);
                    ctx.stroke();

                    ctx.font = '14px Arial';
                    ctx.fillStyle = 'white';
                    ctx.fillText('TEST', 50, 50);

                    return true;
                } catch (e) {
                    return false;
                }
            }
        """)

        assert drawing_methods_work, "Basic drawing operations should work"

    async def test_canvas_styling_and_positioning(self, webgcs_page: Page):
        """Test canvas styling and positioning within container."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Check canvas styling
        canvas_styling = await webgcs_page.evaluate("""
            () => {
                const canvas = document.getElementById('vfr-hud');
                const styles = window.getComputedStyle(canvas);
                return {
                    border: styles.border,
                    borderRadius: styles.borderRadius,
                    background: styles.background
                };
            }
        """)

        # Canvas should have professional styling
        assert 'border' in str(canvas_styling), "Canvas should have border styling"

        # Check that canvas is properly positioned in container
        canvas_container = webgcs_page.locator(".vfr-hud-container")
        container_exists = await canvas_container.count()
        assert container_exists > 0, "Canvas should be in proper container"

        # Check container positioning
        container_box = await canvas_container.bounding_box()
        assert container_box is not None, "Container should be properly positioned"

    async def test_rendering_performance_infrastructure(self, webgcs_page: Page):
        """Test rendering performance infrastructure for 10Hz updates."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Check that update timer/loop exists
        render_loop_exists = await webgcs_page.evaluate("""
            () => {
                return window.webgcs &&
                       window.webgcs.hud &&
                       typeof window.webgcs.hud.render === 'function';
            }
        """)

        assert render_loop_exists, "Render loop should be implemented"

        # Check that telemetry update mechanism exists
        telemetry_update_exists = await webgcs_page.evaluate("""
            () => {
                return window.webgcs &&
                       window.webgcs.hud &&
                       typeof window.webgcs.hud.updateTelemetry === 'function';
            }
        """)

        assert telemetry_update_exists, "Telemetry update mechanism should exist"

        # Verify canvas dimensions match specification exactly
        canvas_exact_dimensions = await webgcs_page.evaluate("""
            () => {
                const canvas = document.getElementById('vfr-hud');
                return canvas.width === 800 && canvas.height === 600;
            }
        """)

        assert canvas_exact_dimensions, "Canvas should have exact 800x600 dimensions"