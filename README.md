# Meraki MCP Server

A [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server for the [Cisco Meraki Dashboard API](https://developer.cisco.com/meraki/api-v1/), built with [FastMCP 2.0](https://gofastmcp.com).

Allows LLMs to manage and monitor Meraki networks, devices, SSIDs, switch ports, and more.

## Quick Start

```bash
# Install
uv sync

# Set your API key
export MERAKI_API_KEY=your_key_here

# Run with stdio (for Claude Desktop, Kiro, etc.)
uv run meraki-mcp

# Run with HTTP transport
uv run meraki-mcp --transport streamable-http --port 8080
```

## Configuration

| Env Variable | CLI Flag | Description |
|---|---|---|
| `MERAKI_API_KEY` | `--api-key` | Meraki Dashboard API key (required) |
| `MERAKI_BASE_URL` | `--base-url` | API base URL (default: `https://api.meraki.com/api/v1`) |
| `MERAKI_ORG_ID` | `--org-id` | Default organization ID |
| `MCP_TRANSPORT` | `--transport` | Transport: `stdio`, `sse`, `streamable-http` |
| `MCP_TOOL_PACKAGE` | — | Tool package: `full`, `monitoring`, `network_admin`, `none` |

## Tool Packages

- **full** (default) — All 25 tools
- **monitoring** — Read-only tools for observability
- **network_admin** — Full CRUD including network/device/SSID/port management
- **none** — No tools loaded

## Available Tools

### Organizations
- `list_organizations` — List accessible organizations
- `get_organization` — Get organization details
- `list_organization_networks` — List networks in an org
- `list_organization_devices` — List devices in an org
- `get_organization_device_statuses` — Device online/offline status
- `list_organization_admins` — List org admins

### Networks
- `get_network` / `create_network` / `update_network` / `delete_network`
- `get_network_clients` — Connected clients
- `get_network_traffic` — Traffic analysis

### Devices
- `get_device` / `update_device`
- `get_device_clients` — Clients on a device
- `get_device_uplink` — Management interface
- `blink_device_leds` / `reboot_device`
- `get_device_lldp_cdp` — Neighbor discovery

### Wireless
- `list_ssids` / `get_ssid` / `update_ssid`

### Switch
- `list_switch_ports` / `get_switch_port` / `update_switch_port`
- `get_switch_port_statuses`

## MCP Client Config

```json
{
  "mcpServers": {
    "meraki": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/meraki-mcp", "meraki-mcp"],
      "env": {
        "MERAKI_API_KEY": "your_key_here"
      }
    }
  }
}
```
