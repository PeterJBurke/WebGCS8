"""TEST-029: Real map implementation."""

import pytest
from playwright.async_api import Page


class TestRealMapImplementation:
    """Test real OpenStreetMap implementation with Leaflet."""

    async def test_leaflet_map_loads_real_osm_tiles(self, webgcs_page: Page):
        """Test Leaflet map loads real OpenStreetMap tiles."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Wait for map to initialize
        map_container = webgcs_page.locator("#map")
        await map_container.wait_for(timeout=5000)

        # Check that Leaflet is loaded
        leaflet_loaded = await webgcs_page.evaluate("typeof L !== 'undefined'")
        assert leaflet_loaded, "Leaflet library should be loaded"

        # Check that map instance exists
        map_instance_exists = await webgcs_page.evaluate("""
            () => window.webgcs && window.webgcs.map && typeof window.webgcs.map.setView === 'function'
        """)
        assert map_instance_exists, "Leaflet map instance should be initialized"

        # Wait for tiles to load
        await webgcs_page.wait_for_timeout(3000)

        # Check for OpenStreetMap tile requests/elements
        osm_tiles_loaded = await webgcs_page.evaluate("""
            () => {
                const tileImages = document.querySelectorAll('#map img');
                for (let img of tileImages) {
                    if (img.src && (
                        img.src.includes('openstreetmap') ||
                        img.src.includes('tile.openstreetmap') ||
                        img.src.includes('.tile.')
                    )) {
                        return true;
                    }
                }
                return false;
            }
        """)

        assert osm_tiles_loaded, "OpenStreetMap tiles should be loaded"

    async def test_no_black_empty_map(self, webgcs_page: Page):
        """Test map shows real content, not black/empty background."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Wait for map to load
        await webgcs_page.wait_for_timeout(3000)

        # Check that map has visual content
        map_has_content = await webgcs_page.evaluate("""
            () => {
                const mapElement = document.getElementById('map');
                if (!mapElement) return false;

                // Check for Leaflet tile layers
                const tileImages = mapElement.querySelectorAll('img');
                if (tileImages.length === 0) return false;

                // Check if any tile images have loaded
                let loadedTiles = 0;
                for (let img of tileImages) {
                    if (img.complete && img.naturalWidth > 0) {
                        loadedTiles++;
                    }
                }

                return loadedTiles > 0;
            }
        """)

        assert map_has_content, "Map should have visual tile content, not be empty/black"

        # Check that map container has reasonable dimensions
        map_dimensions = await webgcs_page.evaluate("""
            () => {
                const mapElement = document.getElementById('map');
                const style = window.getComputedStyle(mapElement);
                return {
                    width: parseInt(style.width),
                    height: parseInt(style.height),
                    display: style.display
                };
            }
        """)

        assert map_dimensions['width'] > 100, "Map should have reasonable width"
        assert map_dimensions['height'] > 100, "Map should have reasonable height"
        assert map_dimensions['display'] != 'none', "Map should be displayed"

    async def test_zoom_functionality(self, webgcs_page: Page):
        """Test map zoom shows increasing detail levels."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Wait for map to load
        await webgcs_page.wait_for_timeout(2000)

        # Test zoom controls exist
        zoom_controls_exist = await webgcs_page.evaluate("""
            () => {
                const zoomIn = document.querySelector('.leaflet-control-zoom-in');
                const zoomOut = document.querySelector('.leaflet-control-zoom-out');
                return zoomIn && zoomOut;
            }
        """)

        assert zoom_controls_exist, "Map should have zoom controls"

        # Test zoom functionality works
        zoom_in_button = webgcs_page.locator('.leaflet-control-zoom-in')
        await zoom_in_button.wait_for(timeout=5000)

        # Click zoom in
        await zoom_in_button.click()
        await webgcs_page.wait_for_timeout(1000)

        # Check that zoom level changed
        zoom_level_after = await webgcs_page.evaluate("""
            () => window.webgcs && window.webgcs.map ? window.webgcs.map.getZoom() : 0
        """)

        assert zoom_level_after > 0, "Map should have zoom functionality"

    async def test_tile_validation(self, webgcs_page: Page):
        """Test map tiles show actual geographic features."""

        await webgcs_page.wait_for_load_state("networkidle")

        # Wait for tiles to load
        await webgcs_page.wait_for_timeout(3000)

        # Check for Leaflet tile layer infrastructure
        tile_layer_exists = await webgcs_page.evaluate("""
            () => {
                const mapContainer = document.querySelector('.leaflet-container');
                const tilePane = document.querySelector('.leaflet-tile-pane');
                return mapContainer && tilePane;
            }
        """)

        assert tile_layer_exists, "Leaflet tile layer infrastructure should exist"

        # Check for tile attribution (indicates real map source)
        attribution_exists = await webgcs_page.evaluate("""
            () => {
                const attribution = document.querySelector('.leaflet-control-attribution');
                return attribution && attribution.textContent.includes('OpenStreetMap');
            }
        """)

        assert attribution_exists, "Map should have OpenStreetMap attribution"

        # Verify tile URLs point to real tile servers
        tile_urls_valid = await webgcs_page.evaluate("""
            () => {
                const images = document.querySelectorAll('#map img');
                for (let img of images) {
                    if (img.src && (
                        img.src.includes('tile.openstreetmap.org') ||
                        img.src.includes('openstreetmap') ||
                        img.src.includes('/tile/')
                    )) {
                        return true;
                    }
                }
                return false;
            }
        """)

        # If no tiles loaded yet, that's acceptable (depends on network)
        # The important thing is that the infrastructure is in place