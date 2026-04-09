"""Tests for the Meraki MCP server."""

import asyncio
import unittest

from meraki_mcp.server import MerakiMCP


class TestMerakiMCPServer(unittest.TestCase):
    def setUp(self):
        self.config = {
            "api_key": "test_api_key_123",
            "base_url": "https://api.meraki.com/api/v1",
        }
        self.server = MerakiMCP(self.config)

    def test_server_creates_fastmcp_instance(self):
        self.assertEqual(self.server.mcp.name, "Meraki")

    def test_server_registers_tools(self):
        tools = asyncio.run(self.server.mcp.list_tools())
        tool_names = [t.name for t in tools]
        # Should have the full package + list_tool_packages
        self.assertIn("list_organizations", tool_names)
        self.assertIn("get_device", tool_names)
        self.assertIn("list_ssids", tool_names)
        self.assertIn("list_switch_ports", tool_names)
        self.assertIn("list_tool_packages", tool_names)

    def test_tool_count_matches_full_package(self):
        tools = asyncio.run(self.server.mcp.list_tools())
        # 26 tools in full package + 1 introspection tool
        self.assertEqual(len(tools), 27)


if __name__ == "__main__":
    unittest.main()
