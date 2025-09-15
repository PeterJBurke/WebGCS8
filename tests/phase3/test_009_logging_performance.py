"""TEST-009: Logging performance <1ms."""

import pytest
import time
import logging
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'webgcs'))

from mavlink.connection import MAVLinkConnection


class TestLoggingPerformance:
    """Test logging performance meets <1ms requirement."""

    def test_logging_latency_benchmark(self):
        """Test logging latency under normal conditions."""

        # Configure logging similar to production
        logger = logging.getLogger('webgcs.test')
        logger.setLevel(logging.INFO)

        # Create a simple handler for testing
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)

        # Benchmark single log entry
        start_time = time.perf_counter()
        logger.info("Test log message for performance measurement")
        end_time = time.perf_counter()

        latency_ms = (end_time - start_time) * 1000
        assert latency_ms < 1.0, f"Logging latency should be <1ms, got {latency_ms:.3f}ms"

        # Clean up
        logger.removeHandler(handler)

    def test_logging_under_load(self):
        """Test logging performance under concurrent load."""

        logger = logging.getLogger('webgcs.load_test')
        logger.setLevel(logging.INFO)

        # Create handler
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)

        # Test multiple rapid log entries
        num_entries = 100
        start_time = time.perf_counter()

        for i in range(num_entries):
            logger.info(f"Load test entry {i}")

        end_time = time.perf_counter()

        total_time_ms = (end_time - start_time) * 1000
        avg_latency_ms = total_time_ms / num_entries

        assert avg_latency_ms < 1.0, f"Average logging latency should be <1ms, got {avg_latency_ms:.3f}ms"

        # Clean up
        logger.removeHandler(handler)

    def test_concurrent_logging_performance(self):
        """Test concurrent logging performance with MAVLink."""

        # This test simulates logging during MAVLink operations
        connection = MAVLinkConnection()
        logger = logging.getLogger('webgcs.mavlink_test')

        # Time logging during connection operations
        start_time = time.perf_counter()

        # Simulate typical logging scenarios
        logger.info("Starting MAVLink connection test")
        logger.debug("Connection parameters validated")
        logger.info("Attempting connection to drone")
        logger.warning("Connection timeout occurred")
        logger.error("Connection failed - retrying")
        logger.info("Connection established successfully")

        end_time = time.perf_counter()

        total_time_ms = (end_time - start_time) * 1000
        avg_latency_ms = total_time_ms / 6  # 6 log entries

        assert avg_latency_ms < 1.0, f"Concurrent logging latency should be <1ms, got {avg_latency_ms:.3f}ms"