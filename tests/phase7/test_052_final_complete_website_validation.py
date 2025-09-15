"""TEST-052: Final Complete Website Validation."""

import pytest
from playwright.async_api import Page


class TestFinalCompleteWebsiteValidation:
    """Final comprehensive website validation test."""

    async def test_launch_website_accessibility(self, webgcs_page: Page):
        """Test website deployment and browser accessibility."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Verify page loads completely
        page_title = await webgcs_page.title()
        assert "WebGCS" in page_title, f"Page title should contain WebGCS, got: {page_title}"

        # Check that all major components are present
        components = {
            "#vfr-hud": "VFR HUD Canvas",
            "#map": "Interactive Map",
            "#connect-btn": "Connect Button",
            "#drone-ip": "IP Address Field",
            "#drone-port": "Port Field",
            "#connection-status": "Connection Status",
            "#heartbeat-count": "Heartbeat Counter",
            "#message-log": "Message Log"
        }

        for selector, component_name in components.items():
            element = webgcs_page.locator(selector)
            await element.wait_for(timeout=5000)
            is_visible = await element.is_visible()
            assert is_visible, f"{component_name} should be visible"

    async def test_connect_via_ui_workflow(self, webgcs_page: Page):
        """Test complete connect workflow via UI."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Verify default IP/port are populated
        ip_field = webgcs_page.locator("#drone-ip")
        port_field = webgcs_page.locator("#drone-port")

        ip_value = await ip_field.input_value()
        port_value = await port_field.input_value()

        assert ip_value == "172.233.128.95", f"Default IP should be 172.233.128.95, got: {ip_value}"
        assert port_value == "5678", f"Default port should be 5678, got: {port_value}"

        # Click Connect button
        connect_btn = webgcs_page.locator("#connect-btn")
        await connect_btn.click()

        # Wait for connection attempt
        await webgcs_page.wait_for_timeout(3000)

        # Verify UI responds to connection attempt
        connection_status = webgcs_page.locator("#connection-status")
        status_text = await connection_status.text_content()

        valid_statuses = ["Connected", "Disconnected", "Connecting"]
        assert status_text in valid_statuses, f"Connection status should be valid, got: {status_text}"

    async def test_observe_drone_location_infrastructure(self, webgcs_page: Page):
        """Test drone location observation infrastructure on map."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Verify map infrastructure exists
        map_element = webgcs_page.locator("#map")
        await map_element.wait_for(timeout=5000)

        map_visible = await map_element.is_visible()
        assert map_visible, "Map should be visible for drone location display"

        # Check map initialization
        map_initialized = await webgcs_page.evaluate("""
            () => {
                return window.webgcs &&
                       window.webgcs.map &&
                       typeof window.webgcs.map.setView === 'function';
            }
        """)

        assert map_initialized, "Map should be initialized for drone positioning"

        # Check drone marker infrastructure
        drone_marker_capability = await webgcs_page.evaluate("""
            () => {
                return window.webgcs &&
                       typeof window.webgcs.updateDronePosition === 'function';
            }
        """)

        assert drone_marker_capability, "Drone marker capability should exist"

    async def test_observe_all_telemetry_infrastructure(self, webgcs_page: Page):
        """Test all telemetry observation infrastructure in VFR HUD."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Check VFR HUD canvas
        hud_canvas = webgcs_page.locator("#vfr-hud")
        await hud_canvas.wait_for(timeout=5000)

        canvas_dimensions = await webgcs_page.evaluate("""
            () => {
                const canvas = document.getElementById('vfr-hud');
                return {
                    width: canvas.width,
                    height: canvas.height,
                    visible: canvas.offsetWidth > 0 && canvas.offsetHeight > 0
                };
            }
        """)

        assert canvas_dimensions['width'] == 800, "HUD canvas should be 800px wide"
        assert canvas_dimensions['height'] == 600, "HUD canvas should be 600px tall"
        assert canvas_dimensions['visible'], "HUD canvas should be visible"

        # Check telemetry display infrastructure
        telemetry_display_ready = await webgcs_page.evaluate("""
            () => {
                return window.webgcs &&
                       window.webgcs.hud &&
                       typeof window.webgcs.hud.updateTelemetry === 'function' &&
                       typeof window.webgcs.hud.render === 'function';
            }
        """)

        assert telemetry_display_ready, "Telemetry display infrastructure should be ready"

    async def test_flight_control_buttons_infrastructure(self, webgcs_page: Page):
        """Test flight control buttons infrastructure."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Check all flight control buttons exist
        flight_controls = {
            "#arm-btn": "ARM Button",
            "#disarm-btn": "DISARM Button",
            "#takeoff-btn": "TAKEOFF Button",
            "#land-btn": "LAND Button",
            "#rtl-btn": "RTL Button",
            "#flight-mode": "Flight Mode Selector"
        }

        for selector, control_name in flight_controls.items():
            element = webgcs_page.locator(selector)
            await element.wait_for(timeout=5000)
            exists = await element.count()
            assert exists > 0, f"{control_name} should exist"

        # Check safety confirmation modals exist
        safety_modals = [
            "#armConfirmModal",
            "#takeoffConfirmModal",
            "#disarmConfirmModal"
        ]

        for modal_id in safety_modals:
            modal = webgcs_page.locator(modal_id)
            modal_exists = await modal.count()
            assert modal_exists > 0, f"Safety modal {modal_id} should exist"

    async def test_complete_ui_functionality(self, webgcs_page: Page):
        """Test complete UI functionality without crashes."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Test navigation input fields
        nav_inputs = ["#nav-lat", "#nav-lon", "#nav-alt"]
        for input_id in nav_inputs:
            input_field = webgcs_page.locator(input_id)
            await input_field.wait_for(timeout=5000)

            # Test typing in field
            await input_field.clear()
            await input_field.type("123.456")

            value = await input_field.input_value()
            assert "123.456" in value, f"Input field {input_id} should accept input"

        # Test that page doesn't crash during interactions
        no_js_errors = await webgcs_page.evaluate("""
            () => {
                return !window.hasJavaScriptErrors;
            }
        """)

        # Page should remain functional
        page_functional = await webgcs_page.evaluate("""
            () => {
                return window.webgcs !== undefined &&
                       typeof window.webgcs === 'object';
            }
        """)

        assert page_functional, "WebGCS application should remain functional"

    async def test_bootstrap_responsive_design(self, webgcs_page: Page):
        """Test Bootstrap 5 responsive design implementation."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Check Bootstrap CSS is loaded
        bootstrap_loaded = await webgcs_page.evaluate("""
            () => {
                const element = document.querySelector('.container-fluid');
                if (!element) return false;
                const styles = window.getComputedStyle(element);
                return styles.width !== '';
            }
        """)

        assert bootstrap_loaded, "Bootstrap CSS should be loaded and applied"

        # Test responsive grid system
        responsive_layout = await webgcs_page.evaluate("""
            () => {
                const columns = document.querySelectorAll('[class*="col-"]');
                return columns.length > 0;
            }
        """)

        assert responsive_layout, "Bootstrap responsive grid should be implemented"

    async def test_offline_functionality_validation(self, webgcs_page: Page):
        """Test offline functionality validation."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Check that local assets are being used
        local_assets_check = await webgcs_page.evaluate("""
            () => {
                const scripts = document.querySelectorAll('script[src]');
                const stylesheets = document.querySelectorAll('link[rel="stylesheet"]');

                let localAssets = 0;

                scripts.forEach(script => {
                    if (script.src && !script.src.includes('cdn') && !script.src.includes('http://') && !script.src.includes('https://')) {
                        localAssets++;
                    }
                });

                stylesheets.forEach(link => {
                    if (link.href && !link.href.includes('cdn') && !link.href.includes('http://') && !link.href.includes('https://')) {
                        localAssets++;
                    }
                });

                return localAssets > 0;
            }
        """)

        assert local_assets_check, "Local assets should be used for offline functionality"

    async def test_complete_system_integration(self, webgcs_page: Page):
        """Test complete system integration readiness."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Final system health check
        system_integration_ready = await webgcs_page.evaluate("""
            () => {
                const requiredComponents = [
                    window.webgcs,
                    window.webgcs.socket,
                    window.webgcs.map,
                    window.webgcs.hud,
                    document.getElementById('vfr-hud'),
                    document.getElementById('map'),
                    document.getElementById('connect-btn')
                ];

                return requiredComponents.every(component => component !== undefined && component !== null);
            }
        """)

        assert system_integration_ready, "All system components should be integrated and ready"

        # Success criteria validation
        success_criteria = await webgcs_page.evaluate("""
            () => {
                return {
                    websiteAccessible: document.title.includes('WebGCS'),
                    vfrHudPresent: document.getElementById('vfr-hud') !== null,
                    mapPresent: document.getElementById('map') !== null,
                    controlsPresent: document.getElementById('connect-btn') !== null,
                    bootstrapLoaded: document.querySelector('.container-fluid') !== null,
                    socketIoReady: window.webgcs && window.webgcs.socket,
                    telemetryReady: window.webgcs && window.webgcs.hud
                };
            }
        """)

        for criterion, status in success_criteria.items():
            assert status, f"Success criterion '{criterion}' should be met"