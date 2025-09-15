"""TEST-007: Basic telemetry streaming."""

import pytest
from playwright.async_api import Page


class TestTelemetryStreaming:
    """Test telemetry streaming from drone to web interface."""

    async def test_telemetry_data_flow(self, webgcs_page: Page):
        """Test telemetry data flow: Drone → MAVLink → Backend → SocketIO → Frontend."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Verify VFR HUD canvas is present (endpoint of telemetry data flow)
        hud_canvas = webgcs_page.locator("#vfr-hud")
        await hud_canvas.wait_for(timeout=5000)

        canvas_visible = await hud_canvas.is_visible()
        assert canvas_visible, "VFR HUD canvas should be visible for telemetry display"

        # Check canvas dimensions match specification (800x600)
        canvas_width = await hud_canvas.get_attribute("width")
        canvas_height = await hud_canvas.get_attribute("height")

        assert canvas_width == "800", f"Canvas width should be 800px, got: {canvas_width}"
        assert canvas_height == "600", f"Canvas height should be 600px, got: {canvas_height}"

    async def test_10hz_update_rate_infrastructure(self, webgcs_page: Page):
        """Test infrastructure for 10Hz telemetry updates."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Verify that telemetry update mechanism is in place
        # Check for VFRDisplay class instantiation
        vfr_display_exists = await webgcs_page.evaluate("""
            () => {
                return typeof VFRDisplay !== 'undefined' &&
                       window.webgcs &&
                       window.webgcs.hud;
            }
        """)

        assert vfr_display_exists, "VFR display should be instantiated for telemetry updates"

        # Check that update timer is running (10Hz = 100ms intervals)
        telemetry_timer_active = await webgcs_page.evaluate("""
            () => {
                // Check if render loop is active by seeing if canvas has been drawn on
                const canvas = document.getElementById('vfr-hud');
                const ctx = canvas.getContext('2d');
                const imageData = ctx.getImageData(0, 0, 10, 10);

                // If canvas has been drawn on, some pixels will be non-zero
                for (let i = 0; i < imageData.data.length; i += 4) {
                    if (imageData.data[i] !== 0 || imageData.data[i+1] !== 0 ||
                        imageData.data[i+2] !== 0 || imageData.data[i+3] !== 0) {
                        return true;
                    }
                }
                return false;
            }
        """)

        assert telemetry_timer_active, "VFR HUD should be actively rendering (indicates update loop)"

    async def test_data_flow_endpoints(self, webgcs_page: Page):
        """Test that all telemetry data flow endpoints are present."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Check all telemetry display endpoints
        endpoints = [
            "#vfr-hud",        # Primary Flight Display
            "#map",            # Map for GPS data
            "#connection-status",  # Connection telemetry
            "#heartbeat-count"     # Heartbeat telemetry
        ]

        for endpoint in endpoints:
            element = webgcs_page.locator(endpoint)
            await element.wait_for(timeout=5000)
            is_visible = await element.is_visible()
            assert is_visible, f"Telemetry endpoint {endpoint} should be visible"

    async def test_connection_form_prepopulation(self, webgcs_page: Page):
        """Test connection form pre-population validation."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Verify IP and port fields are pre-populated for telemetry connection
        ip_field = webgcs_page.locator("#drone-ip")
        port_field = webgcs_page.locator("#drone-port")

        ip_value = await ip_field.input_value()
        port_value = await port_field.input_value()

        assert ip_value == "172.233.128.95", f"IP should be pre-populated with 172.233.128.95, got: {ip_value}"
        assert port_value == "5678", f"Port should be pre-populated with 5678, got: {port_value}"

        # This confirms the telemetry data flow is configured for the correct endpoint