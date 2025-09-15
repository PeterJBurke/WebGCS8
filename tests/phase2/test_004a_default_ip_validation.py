"""TEST-004a: Default IP Address UI Validation."""

import pytest
from playwright.async_api import Page


class TestDefaultIPValidation:
    """Test default IP address display in browser UI."""

    async def test_default_ip_address_display(self, webgcs_page: Page):
        """Test that default IP shows 172.233.128.95 in browser."""

        # Wait for page to fully load
        await webgcs_page.wait_for_load_state("networkidle")

        # Locate the IP address input field
        ip_field = webgcs_page.locator("#drone-ip")
        await ip_field.wait_for(timeout=5000)

        # Read the actual value displayed in the UI
        ip_value = await ip_field.input_value()

        # Verify default IP address
        expected_ip = "172.233.128.95"
        assert ip_value == expected_ip, f"Default IP should be {expected_ip}, got: {ip_value}"

    async def test_default_port_display(self, webgcs_page: Page):
        """Test that default port shows 5678 in browser."""

        # Wait for page to fully load
        await webgcs_page.wait_for_load_state("networkidle")

        # Locate the port input field
        port_field = webgcs_page.locator("#drone-port")
        await port_field.wait_for(timeout=5000)

        # Read the actual value displayed in the UI
        port_value = await port_field.input_value()

        # Verify default port
        expected_port = "5678"
        assert port_value == expected_port, f"Default port should be {expected_port}, got: {port_value}"

    async def test_connection_form_visibility(self, webgcs_page: Page):
        """Test that connection form is visible and properly structured."""

        # Wait for page to fully load
        await webgcs_page.wait_for_load_state("networkidle")

        # Check that connection form elements are visible
        ip_field = webgcs_page.locator("#drone-ip")
        port_field = webgcs_page.locator("#drone-port")
        connect_btn = webgcs_page.locator("#connect-btn")
        disconnect_btn = webgcs_page.locator("#disconnect-btn")

        # All elements should be present
        await ip_field.wait_for(timeout=5000)
        await port_field.wait_for(timeout=5000)
        await connect_btn.wait_for(timeout=5000)
        await disconnect_btn.wait_for(timeout=5000)

        # Verify initial button states
        is_connect_enabled = await connect_btn.is_enabled()
        is_disconnect_enabled = await disconnect_btn.is_enabled()

        assert is_connect_enabled, "Connect button should be enabled initially"
        assert not is_disconnect_enabled, "Disconnect button should be disabled initially"

    async def test_ui_field_accessibility(self, webgcs_page: Page):
        """Test that IP and port fields are user-accessible."""

        # Wait for page to fully load
        await webgcs_page.wait_for_load_state("networkidle")

        # Test that fields can be modified by user
        ip_field = webgcs_page.locator("#drone-ip")
        port_field = webgcs_page.locator("#drone-port")

        # Clear and type in IP field
        await ip_field.clear()
        await ip_field.type("192.168.1.100")

        ip_value = await ip_field.input_value()
        assert ip_value == "192.168.1.100", "IP field should accept user input"

        # Clear and type in port field
        await port_field.clear()
        await port_field.type("14550")

        port_value = await port_field.input_value()
        assert port_value == "14550", "Port field should accept user input"

        # Restore defaults for other tests
        await ip_field.clear()
        await ip_field.type("172.233.128.95")
        await port_field.clear()
        await port_field.type("5678")