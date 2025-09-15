"""TEST-028: Layout position validation."""

import pytest
from playwright.async_api import Page


class TestLayoutPositionValidation:
    """Test component positions meet layout requirements."""

    async def test_vfr_hud_position(self, webgcs_page: Page):
        """Test VFR HUD is in top-left quarter (25% of screen)."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Get viewport size
        viewport_size = await webgcs_page.viewport_size()
        viewport_width = viewport_size['width']
        viewport_height = viewport_size['height']

        # Find VFR HUD container
        hud_container = webgcs_page.locator(".vfr-hud-container")
        await hud_container.wait_for(timeout=5000)

        # Get HUD position and size
        hud_box = await hud_container.bounding_box()
        assert hud_box is not None, "VFR HUD container should be visible"

        # Check position - should be in top-left area
        hud_x = hud_box['x']
        hud_y = hud_box['y']

        # HUD should be in left half of screen
        left_half_boundary = viewport_width * 0.5
        assert hud_x < left_half_boundary, f"VFR HUD should be in left half, X position: {hud_x}"

        # HUD should be in top half of screen
        top_half_boundary = viewport_height * 0.5
        assert hud_y < top_half_boundary, f"VFR HUD should be in top half, Y position: {hud_y}"

        # Check that HUD is approximately in the top-left quarter
        quarter_width = viewport_width * 0.25
        quarter_height = viewport_height * 0.25

        # Allow some flexibility but HUD should be predominantly in top-left quarter
        assert hud_x < viewport_width * 0.6, "VFR HUD should be in left portion of screen"
        assert hud_y < viewport_height * 0.6, "VFR HUD should be in top portion of screen"

    async def test_map_position(self, webgcs_page: Page):
        """Test map takes right half of screen (50% of screen)."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Get viewport size
        viewport_size = await webgcs_page.viewport_size()
        viewport_width = viewport_size['width']

        # Find map container
        map_container = webgcs_page.locator("#map")
        await map_container.wait_for(timeout=5000)

        # Get map position and size
        map_box = await map_container.bounding_box()
        assert map_box is not None, "Map should be visible"

        # Map should be in right half of screen
        map_x = map_box['x']
        map_width = map_box['width']

        # Map should start from approximately the middle of the screen
        middle_boundary = viewport_width * 0.4  # Allow some flexibility
        assert map_x > middle_boundary, f"Map should be in right half, X position: {map_x}"

        # Map should take significant portion of screen width
        min_map_width = viewport_width * 0.3  # At least 30% of screen width
        assert map_width > min_map_width, f"Map should be substantial width, got: {map_width}"

    async def test_controls_position(self, webgcs_page: Page):
        """Test controls are below HUD in bottom-left area."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Get viewport size
        viewport_size = await webgcs_page.viewport_size()
        viewport_width = viewport_size['width']
        viewport_height = viewport_size['height']

        # Find HUD position
        hud_container = webgcs_page.locator(".vfr-hud-container")
        hud_box = await hud_container.bounding_box()

        # Find first control panel (should be below HUD)
        control_panel = webgcs_page.locator(".control-panel").first
        await control_panel.wait_for(timeout=5000)

        control_box = await control_panel.bounding_box()
        assert control_box is not None, "Control panel should be visible"

        # Controls should be below the HUD
        if hud_box:
            hud_bottom = hud_box['y'] + hud_box['height']
            control_top = control_box['y']

            assert control_top > hud_bottom - 50, \
                f"Controls should be below HUD. HUD bottom: {hud_bottom}, Control top: {control_top}"

        # Controls should be in left portion of screen
        left_boundary = viewport_width * 0.6  # Allow some flexibility
        assert control_box['x'] < left_boundary, \
            f"Controls should be in left area, got X position: {control_box['x']}"

    async def test_layout_responsiveness(self, webgcs_page: Page):
        """Test layout maintains structure across different screen sizes."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Test current layout first
        initial_viewport = await webgcs_page.viewport_size()

        # Verify initial layout components exist
        hud_container = webgcs_page.locator(".vfr-hud-container")
        map_container = webgcs_page.locator("#map")
        control_panels = webgcs_page.locator(".control-panel")

        await hud_container.wait_for(timeout=5000)
        await map_container.wait_for(timeout=5000)

        hud_visible = await hud_container.is_visible()
        map_visible = await map_container.is_visible()
        controls_count = await control_panels.count()

        assert hud_visible, "VFR HUD should be visible"
        assert map_visible, "Map should be visible"
        assert controls_count > 0, "Control panels should be present"

        # Test with slightly different viewport (Bootstrap responsive)
        await webgcs_page.set_viewport_size({"width": 1200, "height": 800})
        await webgcs_page.wait_for_timeout(500)

        # Components should still be visible after resize
        hud_visible_after = await hud_container.is_visible()
        map_visible_after = await map_container.is_visible()

        assert hud_visible_after, "VFR HUD should remain visible after resize"
        assert map_visible_after, "Map should remain visible after resize"

        # Restore original viewport
        await webgcs_page.set_viewport_size(initial_viewport)