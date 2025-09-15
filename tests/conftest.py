"""Pytest configuration and fixtures."""

import pytest
import asyncio
import time
from playwright.async_api import async_playwright, Page, Browser
from threading import Thread
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# Set async mode for pytest-asyncio
pytest_plugins = ('pytest_asyncio',)

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'webgcs'))
from web.app import create_app


@pytest.fixture(scope="session")
def event_loop():
    """Create an event loop for the test session."""
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
def webgcs_server():
    """Start WebGCS server for testing."""
    app = create_app()

    def run_server():
        app.run(host='127.0.0.1', port=8081, debug=False)

    server_thread = Thread(target=run_server, daemon=True)
    server_thread.start()

    # Wait for server to start
    time.sleep(2)

    yield "http://127.0.0.1:8081"


@pytest.fixture(scope="session")
async def browser():
    """Launch browser for testing."""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        yield browser
        await browser.close()


@pytest.fixture
async def page(browser: Browser):
    """Create a new page for each test."""
    page = await browser.new_page()
    yield page
    await page.close()


@pytest.fixture
async def webgcs_page(page: Page, webgcs_server):
    """Navigate to WebGCS application."""
    await page.goto(webgcs_server)
    await page.wait_for_load_state("networkidle")
    yield page


class TestConstants:
    """Test constants and configuration."""
    DRONE_IP = "172.233.128.95"
    DRONE_PORT = 5678
    EXPECTED_HEARTBEAT_RATE = 1.0  # 1Hz
    TELEMETRY_UPDATE_RATE = 0.1  # 10Hz
    MAX_LATENCY_MS = 100
    MAX_LOG_LATENCY_MS = 1


@pytest.fixture
def test_constants():
    """Provide test constants."""
    return TestConstants()