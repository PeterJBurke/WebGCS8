"""TEST-005: Flask-SocketIO server startup."""

import pytest
import requests
from playwright.async_api import Page


class TestFlaskStartup:
    """Test Flask web application startup and basic functionality."""

    def test_flask_server_accessibility(self, webgcs_server):
        """Test that Flask server is accessible via HTTP."""

        # Test basic HTTP accessibility
        response = requests.get(webgcs_server, timeout=5)
        assert response.status_code == 200, f"Server should return 200, got: {response.status_code}"

        # Check that we get HTML content
        content_type = response.headers.get('content-type', '')
        assert 'text/html' in content_type, f"Should return HTML, got: {content_type}"

        # Check for WebGCS in the response
        html_content = response.text
        assert 'WebGCS' in html_content, "Page should contain WebGCS title"

    async def test_socketio_integration(self, webgcs_page: Page):
        """Test SocketIO integration with Flask."""

        # Wait for page to load
        await webgcs_page.wait_for_load_state("networkidle")

        # Check that Socket.IO client script is loaded
        # We can verify this by checking if WebGCS JavaScript object exists
        webgcs_exists = await webgcs_page.evaluate("typeof window.webgcs !== 'undefined'")
        assert webgcs_exists, "WebGCS JavaScript application should be initialized"

        # Check for SocketIO connection indicators
        connection_status = webgcs_page.locator("#connection-status")
        await connection_status.wait_for(timeout=5000)

        status_text = await connection_status.text_content()
        assert status_text is not None, "Connection status should be displayed"

    async def test_static_file_serving(self, webgcs_page: Page):
        """Test that static files are served correctly."""

        # Wait for page to load
        await webgcs_page.wait_for_load_state("networkidle")

        # Check that Bootstrap CSS is loaded by looking for Bootstrap classes
        bootstrap_loaded = await webgcs_page.evaluate("""
            () => {
                const element = document.querySelector('.container-fluid');
                if (!element) return false;
                const styles = window.getComputedStyle(element);
                return styles.display !== '';
            }
        """)
        assert bootstrap_loaded, "Bootstrap CSS should be loaded and applied"

        # Check that Leaflet is loaded for the map
        leaflet_loaded = await webgcs_page.evaluate("typeof L !== 'undefined'")
        assert leaflet_loaded, "Leaflet JavaScript library should be loaded"

        # Check that Socket.IO client is loaded
        socketio_loaded = await webgcs_page.evaluate("typeof io !== 'undefined'")
        assert socketio_loaded, "Socket.IO client library should be loaded"

    async def test_template_rendering(self, webgcs_page: Page):
        """Test that Flask templates render correctly."""

        # Wait for page to load
        await webgcs_page.wait_for_load_state("networkidle")

        # Check for key UI components that should be rendered
        components = [
            "#vfr-hud",           # VFR HUD canvas
            "#map",               # Leaflet map
            "#connect-btn",       # Connection button
            "#heartbeat-count",   # Heartbeat counter
            "#message-log"        # Message log area
        ]

        for component in components:
            element = webgcs_page.locator(component)
            await element.wait_for(timeout=5000)
            is_visible = await element.is_visible()
            assert is_visible, f"Component {component} should be visible"

        # Check page title
        page_title = await webgcs_page.title()
        assert "WebGCS" in page_title, f"Page title should contain WebGCS, got: {page_title}"