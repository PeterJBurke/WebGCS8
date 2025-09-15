"""TEST-011: Command safety mechanisms."""

import pytest
from playwright.async_api import Page


class TestCommandSafety:
    """Test safety confirmation dialogs and mechanisms."""

    async def test_arm_safety_confirmation(self, webgcs_page: Page):
        """Test ARM command requires explicit confirmation."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Initially ARM button should be disabled (safety)
        arm_btn = webgcs_page.locator("#arm-btn")
        await arm_btn.wait_for(timeout=5000)

        is_initially_disabled = await arm_btn.is_disabled()
        assert is_initially_disabled, "ARM button should be disabled initially for safety"

        # Test that ARM confirmation modal exists
        arm_modal = webgcs_page.locator("#armConfirmModal")
        modal_exists = await arm_modal.count()
        assert modal_exists > 0, "ARM confirmation modal should exist"

        # Check modal content for safety warnings
        modal_content = await arm_modal.locator(".modal-body").text_content()
        assert "ARM" in modal_content, "ARM modal should contain ARM warning"
        assert "⚠️" in modal_content, "ARM modal should contain warning icon"

    async def test_takeoff_safety_confirmation(self, webgcs_page: Page):
        """Test TAKEOFF command requires explicit confirmation."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Test TAKEOFF confirmation modal exists
        takeoff_modal = webgcs_page.locator("#takeoffConfirmModal")
        modal_exists = await takeoff_modal.count()
        assert modal_exists > 0, "TAKEOFF confirmation modal should exist"

        # Check modal content for safety warnings
        modal_content = await takeoff_modal.locator(".modal-body").text_content()
        assert "TAKEOFF" in modal_content, "TAKEOFF modal should contain TAKEOFF warning"
        assert "⚠️" in modal_content, "TAKEOFF modal should contain warning icon"
        assert "Altitude" in modal_content, "TAKEOFF modal should show altitude confirmation"

    async def test_disarm_safety_confirmation(self, webgcs_page: Page):
        """Test DISARM command requires explicit confirmation."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Test DISARM confirmation modal exists
        disarm_modal = webgcs_page.locator("#disarmConfirmModal")
        modal_exists = await disarm_modal.count()
        assert modal_exists > 0, "DISARM confirmation modal should exist"

        # Check modal content for safety warnings
        modal_content = await disarm_modal.locator(".modal-body").text_content()
        assert "DISARM" in modal_content, "DISARM modal should contain DISARM warning"
        assert "⚠️" in modal_content, "DISARM modal should contain warning icon"
        assert "stop all motors" in modal_content, "DISARM modal should warn about motor stopping"

    async def test_safety_dialog_structure(self, webgcs_page: Page):
        """Test that safety dialogs follow proper structure."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Test ARM modal structure
        arm_modal = webgcs_page.locator("#armConfirmModal")

        # Should have header, body, and footer
        header = arm_modal.locator(".modal-header")
        body = arm_modal.locator(".modal-body")
        footer = arm_modal.locator(".modal-footer")

        header_exists = await header.count()
        body_exists = await body.count()
        footer_exists = await footer.count()

        assert header_exists > 0, "Safety modal should have header"
        assert body_exists > 0, "Safety modal should have body"
        assert footer_exists > 0, "Safety modal should have footer with buttons"

        # Footer should have Cancel and Confirm buttons
        cancel_btn = footer.locator('button:has-text("Cancel")')
        confirm_btn = footer.locator('button.btn-danger')

        cancel_exists = await cancel_btn.count()
        confirm_exists = await confirm_btn.count()

        assert cancel_exists > 0, "Safety modal should have Cancel button"
        assert confirm_exists > 0, "Safety modal should have danger-styled Confirm button"

    async def test_command_timeout_handling_infrastructure(self, webgcs_page: Page):
        """Test infrastructure for command timeout handling."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Verify that command response handling is implemented
        command_response_handler = await webgcs_page.evaluate("""
            () => {
                return window.webgcs &&
                       window.webgcs.socket &&
                       typeof window.webgcs.socket.on === 'function';
            }
        """)

        assert command_response_handler, "Command response handling should be implemented"

        # Test that message log exists for command feedback
        message_log = webgcs_page.locator("#message-log")
        await message_log.wait_for(timeout=5000)

        log_visible = await message_log.is_visible()
        assert log_visible, "Message log should be available for command feedback"

    async def test_fail_safe_behaviors_infrastructure(self, webgcs_page: Page):
        """Test fail-safe behavior infrastructure."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Test connection status monitoring (fail-safe infrastructure)
        connection_status = webgcs_page.locator("#connection-status")
        await connection_status.wait_for(timeout=5000)

        status_text = await connection_status.text_content()
        assert status_text in ["Connected", "Disconnected"], \
            f"Connection status monitoring should be active, got: {status_text}"

        # Test that disconnect button exists (fail-safe option)
        disconnect_btn = webgcs_page.locator("#disconnect-btn")
        await disconnect_btn.wait_for(timeout=5000)

        disconnect_exists = await disconnect_btn.count()
        assert disconnect_exists > 0, "Disconnect button should exist as fail-safe option"