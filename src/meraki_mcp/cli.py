"""
Command-line interface for the Meraki MCP server.
"""

import argparse
import logging
import os
import sys

from dotenv import load_dotenv

from meraki_mcp.server import MerakiMCP
from meraki_mcp.utils.config import ServerConfig

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Meraki MCP Server")

    parser.add_argument(
        "--api-key",
        help="Meraki Dashboard API key",
        default=os.environ.get("MERAKI_API_KEY"),
    )
    parser.add_argument(
        "--base-url",
        help="Meraki API base URL",
        default=os.environ.get("MERAKI_BASE_URL", "https://api.meraki.com/api/v1"),
    )
    parser.add_argument(
        "--org-id",
        help="Default organization ID",
        default=os.environ.get("MERAKI_ORG_ID"),
    )
    parser.add_argument(
        "--transport",
        choices=["stdio", "sse", "streamable-http"],
        default=os.environ.get("MCP_TRANSPORT", "stdio"),
        help="Transport protocol",
    )
    parser.add_argument("--host", default="0.0.0.0", help="Host for network transports")
    parser.add_argument("--port", type=int, default=8080, help="Port for network transports")
    parser.add_argument("--debug", action="store_true", help="Enable debug logging")

    return parser.parse_args()


def main():
    """Main entry point."""
    load_dotenv()

    try:
        args = parse_args()

        if args.debug:
            logging.getLogger().setLevel(logging.DEBUG)

        if not args.api_key:
            logger.error("Meraki API key is required (--api-key or MERAKI_API_KEY env var)")
            sys.exit(1)

        config = ServerConfig(
            api_key=args.api_key,
            base_url=args.base_url,
            org_id=args.org_id,
            debug=args.debug,
        )

        logger.info(f"Starting Meraki MCP server (base_url={config.base_url})")
        server = MerakiMCP(config)
        server.run(transport=args.transport, host=args.host, port=args.port)

    except Exception as e:
        logger.exception(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
