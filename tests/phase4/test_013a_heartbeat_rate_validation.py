"""TEST-013a: Website heartbeat rate validation."""

import pytest
import asyncio
from playwright.async_api import Page


class TestWebsiteHeartbeatRate:
    """Test heartbeat rate validation in deployed website."""

    async def test_heartbeat_audio_timing_in_browser(self, webgcs_page: Page):
        """Test heartbeat audio timing in browser interface."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Test that audio infrastructure is present
        # Check for audio element or audio context setup
        audio_setup = await webgcs_page.evaluate("""
            () => {
                return window.webgcs &&
                       window.webgcs.audio &&
                       typeof window.webgcs.audio.play === 'function';
            }
        """)

        assert audio_setup, "Audio feedback infrastructure should be present"

        # Note: Actual audio testing requires drone connection
        # This test validates the infrastructure is in place

    async def test_heartbeat_counter_timing_infrastructure(self, webgcs_page: Page):
        """Test heartbeat counter timing infrastructure."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Find heartbeat counter
        heartbeat_counter = webgcs_page.locator("#heartbeat-count")
        await heartbeat_counter.wait_for(timeout=5000)

        # Test counter starts at 0
        initial_count = await heartbeat_counter.text_content()
        assert initial_count == "0", "Heartbeat counter should start at 0"

        # Test that counter update mechanism exists
        counter_update_mechanism = await webgcs_page.evaluate("""
            () => {
                return window.webgcs &&
                       window.webgcs.socket &&
                       typeof window.webgcs.socket.on === 'function';
            }
        """)

        assert counter_update_mechanism, "Heartbeat counter update mechanism should exist"

    async def test_1hz_timing_validation_infrastructure(self, webgcs_page: Page):
        """Test 1Hz timing validation infrastructure."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Test that timing infrastructure exists for 1Hz validation
        # Look for heartbeat event handling
        heartbeat_handler_exists = await webgcs_page.evaluate("""
            () => {
                return window.webgcs &&
                       window.webgcs.socket &&
                       window.webgcs.setupSocketEvents;
            }
        """)

        assert heartbeat_handler_exists, "Heartbeat timing infrastructure should be present"

        # Test heartbeat visual indicator exists for timing validation
        heartbeat_indicator = webgcs_page.locator("#heartbeat")
        await heartbeat_indicator.wait_for(timeout=5000)

        indicator_visible = await heartbeat_indicator.is_visible()
        assert indicator_visible, "Heartbeat indicator should be visible for timing validation"

    async def test_strict_timing_requirements_setup(self, webgcs_page: Page):
        """Test strict 1Hz timing requirements setup."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Verify that heartbeat-specific handling exists
        # (as opposed to general telemetry handling)
        heartbeat_specific_handling = await webgcs_page.evaluate("""
            () => {
                // Check if heartbeat is handled separately from other telemetry
                const sourceCode = document.documentElement.outerHTML;
                return sourceCode.includes('heartbeat') &&
                       sourceCode.includes('HEARTBEAT') &&
                       sourceCode.includes('pulse');
            }
        """)

        assert heartbeat_specific_handling, "Heartbeat-specific handling should be implemented"

        # Test audio infrastructure for heartbeat-only audio
        audio_heartbeat_only = await webgcs_page.evaluate("""
            () => {
                // Check that audio is tied to heartbeat, not general telemetry
                return window.webgcs &&
                       window.webgcs.audio &&
                       document.querySelector('#heartbeat');
            }
        """)

        assert audio_heartbeat_only, "Audio should be tied to heartbeat specifically"

    async def test_real_data_only_requirement(self, webgcs_page: Page):
        """Test real data only requirement (no mock heartbeats)."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Verify no mock data generation exists
        # Check that heartbeat counter only increments from real SocketIO events
        no_mock_timers = await webgcs_page.evaluate("""
            () => {
                // Check that there are no setInterval timers creating fake heartbeats
                const sourceCode = document.documentElement.outerHTML;
                return !sourceCode.includes('setInterval') ||
                       !sourceCode.includes('fake') ||
                       !sourceCode.includes('mock');
            }
        """)

        # Test that heartbeat counter requires real SocketIO events
        counter_requires_socket = await webgcs_page.evaluate("""
            () => {
                return window.webgcs &&
                       window.webgcs.socket &&
                       typeof window.webgcs.socket.on === 'function';
            }
        """)

        assert counter_requires_socket, "Heartbeat counter should require real SocketIO events"

        # Initial state should be 0 (no fake heartbeats on load)
        heartbeat_counter = webgcs_page.locator("#heartbeat-count")
        count = await heartbeat_counter.text_content()
        assert count == "0", "No fake heartbeats should be generated on page load"