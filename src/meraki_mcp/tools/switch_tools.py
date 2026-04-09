"""
Switch tools for the Meraki MCP server.
"""

import logging
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field

from meraki_mcp.utils.api_client import MerakiAPIClient

logger = logging.getLogger(__name__)


# --- Parameter Models ---

class ListSwitchPortsParams(BaseModel):
    """Parameters for listing switch ports."""
    serial: str = Field(..., description="Switch serial number")


class GetSwitchPortParams(BaseModel):
    """Parameters for getting a single switch port."""
    serial: str = Field(..., description="Switch serial number")
    port_id: str = Field(..., description="Port ID (e.g. '1', '2')")


class UpdateSwitchPortParams(BaseModel):
    """Parameters for updating a switch port."""
    serial: str = Field(..., description="Switch serial number")
    port_id: str = Field(..., description="Port ID")
    name: Optional[str] = Field(default=None, description="Port name/label")
    enabled: Optional[bool] = Field(default=None, description="Whether the port is enabled")
    type: Optional[str] = Field(default=None, description="Port type (trunk or access)")
    vlan: Optional[int] = Field(default=None, description="Native VLAN for access ports")
    voice_vlan: Optional[int] = Field(default=None, description="Voice VLAN")
    allowed_vlans: Optional[str] = Field(
        default=None, description="Allowed VLANs for trunk ports (e.g. '1,2,3' or 'all')"
    )
    poe_enabled: Optional[bool] = Field(default=None, description="Whether PoE is enabled")
    tags: Optional[List[str]] = Field(default=None, description="Port tags")


class GetSwitchPortStatusesParams(BaseModel):
    """Parameters for getting switch port statuses."""
    serial: str = Field(..., description="Switch serial number")


# --- Tool Functions ---

def list_switch_ports(client: MerakiAPIClient, params: ListSwitchPortsParams) -> dict:
    """List the switch ports for a switch."""
    resp = client.get(f"/devices/{params.serial}/switch/ports")
    ports = resp.json()
    return {"success": True, "count": len(ports), "ports": ports}


def get_switch_port(client: MerakiAPIClient, params: GetSwitchPortParams) -> dict:
    """Get details for a single switch port."""
    resp = client.get(f"/devices/{params.serial}/switch/ports/{params.port_id}")
    return {"success": True, "port": resp.json()}


def update_switch_port(client: MerakiAPIClient, params: UpdateSwitchPortParams) -> dict:
    """Update the attributes of a switch port."""
    data: Dict[str, Any] = {}
    if params.name is not None:
        data["name"] = params.name
    if params.enabled is not None:
        data["enabled"] = params.enabled
    if params.type is not None:
        data["type"] = params.type
    if params.vlan is not None:
        data["vlan"] = params.vlan
    if params.voice_vlan is not None:
        data["voiceVlan"] = params.voice_vlan
    if params.allowed_vlans is not None:
        data["allowedVlans"] = params.allowed_vlans
    if params.poe_enabled is not None:
        data["poeEnabled"] = params.poe_enabled
    if params.tags is not None:
        data["tags"] = params.tags

    resp = client.put(
        f"/devices/{params.serial}/switch/ports/{params.port_id}", json=data
    )
    return {"success": True, "message": "Switch port updated", "port": resp.json()}


def get_switch_port_statuses(
    client: MerakiAPIClient, params: GetSwitchPortStatusesParams
) -> dict:
    """Get the status of all ports on a switch."""
    resp = client.get(f"/devices/{params.serial}/switch/ports/statuses")
    statuses = resp.json()
    return {"success": True, "count": len(statuses), "statuses": statuses}
