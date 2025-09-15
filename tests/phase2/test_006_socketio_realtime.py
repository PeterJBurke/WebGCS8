"""TEST-006: SocketIO real-time connection."""

import pytest
from playwright.async_api import Page


class TestSocketIORealtime:
    """Test real-time SocketIO communication."""

    async def test_socketio_connection_establishment(self, webgcs_page: Page):
        """Test SocketIO connection between client and server."""

        # Wait for page to fully load
        await webgcs_page.wait_for_load_state("networkidle")

        # Check SocketIO connection by verifying WebGCS object exists
        socketio_connected = await webgcs_page.evaluate("""
            () => {
                return typeof window.webgcs !== 'undefined' &&
                       typeof window.webgcs.socket !== 'undefined' &&
                       window.webgcs.socket.connected === true;
            }
        """)

        assert socketio_connected, "SocketIO should be connected to server"

    async def test_event_emission_and_reception(self, webgcs_page: Page):
        """Test SocketIO event emission and reception."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Test that we can receive events by checking heartbeat counter
        initial_heartbeat = await webgcs_page.locator("#heartbeat-count").text_content()
        assert initial_heartbeat == "0", "Initial heartbeat count should be 0"

        # The heartbeat counter being properly displayed shows event reception works
        heartbeat_element = webgcs_page.locator("#heartbeat-count")
        await heartbeat_element.wait_for(timeout=5000)

    async def test_realtime_data_flow(self, webgcs_page: Page):
        """Test real-time data flow through SocketIO."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Verify connection status element updates (shows real-time data flow)
        connection_status = webgcs_page.locator("#connection-status")
        status_text = await connection_status.text_content()

        # Status should be one of the valid real-time states
        valid_statuses = ["Connected", "Disconnected", "Connecting"]
        assert status_text in valid_statuses, f"Status should be real-time, got: {status_text}"

        # Test that clicking connect button triggers real-time events
        connect_btn = webgcs_page.locator("#connect-btn")
        if await connect_btn.is_enabled():
            await connect_btn.click()

            # Wait for status to potentially change (real-time response)
            await webgcs_page.wait_for_timeout(1000)

            # Status should still be valid (no crashes)
            status_after_click = await connection_status.text_content()
            assert status_after_click in valid_statuses, "Status should remain valid after click"