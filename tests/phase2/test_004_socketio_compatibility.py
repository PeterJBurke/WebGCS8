"""TEST-004: SocketIO version compatibility."""

import pytest
from playwright.async_api import Page


class TestSocketIOCompatibility:
    """Test SocketIO client/server compatibility."""

    async def test_socketio_connection_establishment(self, webgcs_page: Page):
        """Test SocketIO connection between client and server."""

        # Wait for page to fully load
        await webgcs_page.wait_for_load_state("networkidle")

        # Check that WebGCS JavaScript is loaded and socket connection works
        # Look for connection status indicator
        connection_status = webgcs_page.locator("#connection-status")
        await connection_status.wait_for(timeout=5000)

        # Initially should show "Disconnected" (from drone, not from server)
        status_text = await connection_status.text_content()
        assert status_text in ["Disconnected", "Connected"], f"Unexpected status: {status_text}"

        # Check that heartbeat counter exists (shows SocketIO is working)
        heartbeat_counter = webgcs_page.locator("#heartbeat-count")
        await heartbeat_counter.wait_for(timeout=5000)

        counter_text = await heartbeat_counter.text_content()
        assert counter_text == "0", f"Initial heartbeat count should be 0, got: {counter_text}"

    async def test_prevent_connection_popup(self, webgcs_page: Page):
        """Test that no 'Not connected to WebGCS server' popup appears."""

        # Wait for page load
        await webgcs_page.wait_for_load_state("networkidle")

        # Wait additional time to ensure no popups appear
        await webgcs_page.wait_for_timeout(2000)

        # Check for any modal dialogs or alert popups
        modals = webgcs_page.locator(".modal.show")
        modal_count = await modals.count()
        assert modal_count == 0, "No modal popups should appear on page load"

        # Check for JavaScript alerts
        alerts = []
        webgcs_page.on("dialog", lambda dialog: alerts.append(dialog.message))

        await webgcs_page.wait_for_timeout(1000)
        assert len(alerts) == 0, f"No JavaScript alerts should appear, got: {alerts}"

    async def test_immediate_button_click_behavior(self, webgcs_page: Page):
        """Test real user behavior with immediate button clicks."""

        # Wait for page load
        await webgcs_page.wait_for_load_state("networkidle")

        # Try clicking connect button immediately (simulates real user behavior)
        connect_btn = webgcs_page.locator("#connect-btn")
        await connect_btn.wait_for(timeout=5000)

        # Should be able to click without errors
        await connect_btn.click()

        # Wait a moment for any responses
        await webgcs_page.wait_for_timeout(1000)

        # Should not crash or show error popups
        connection_status = webgcs_page.locator("#connection-status")
        status_text = await connection_status.text_content()

        # Status should either be "Connecting", "Connected", or "Disconnected"
        # (depending on whether drone is available)
        valid_statuses = ["Connecting", "Connected", "Disconnected"]
        assert status_text in valid_statuses, f"Status should be one of {valid_statuses}, got: {status_text}"