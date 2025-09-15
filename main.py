#!/usr/bin/env python3
"""
WebGCS - Web-based Ground Control Station
Main application entry point
"""

import sys
import os
import logging

# Add webgcs package to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'webgcs'))

from web.app import create_app

def main():
    """Main application entry point."""
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    logger = logging.getLogger(__name__)
    logger.info("Starting WebGCS Ground Control Station")

    app = create_app()

    try:
        logger.info("WebGCS starting on http://0.0.0.0:8080")
        logger.info("Press Ctrl+C to stop")
        app.run(host='0.0.0.0', port=8080, debug=False)
    except KeyboardInterrupt:
        logger.info("Shutting down WebGCS")
    except Exception as e:
        logger.error(f"Failed to start WebGCS: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
