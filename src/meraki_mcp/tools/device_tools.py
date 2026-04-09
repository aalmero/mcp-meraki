"""
Device tools for the Meraki MCP server.
"""

import logging
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field

from meraki_mcp.utils.api_client import MerakiAPIClient

logger = logging.getLogger(__name__)


# --- Parameter Models ---

class GetDeviceParams(BaseModel):
    """Parameters for getting a device."""
    serial: str = Field(..., description="Device serial number")


class UpdateDeviceParams(BaseModel):
    """Parameters for updating a device."""
    serial: str = Field(..., description="Device serial number")
    name: Optional[str] = Field(default=None, description="Device name")
    tags: Optional[List[str]] = Field(default=None, description="Device tags")
    address: Optional[str] = Field(default=None, description="Physical address")
    notes: Optional[str] = Field(default=None, description="Notes")
    move_map_marker: Optional[bool] = Field(
        default=None, description="Move the map marker to the address"
    )


class GetDeviceClientsParams(BaseModel):
    """Parameters for listing clients on a device."""
    serial: str = Field(..., description="Device serial number")
    timespan: int = Field(default=86400, description="Timespan in seconds (max 2592000)")


class GetDeviceUplinkParams(BaseModel):
    """Parameters for getting device management interface settings."""
    serial: str = Field(..., description="Device serial number")


class BlinkDeviceLEDsParams(BaseModel):
    """Parameters for blinking a device's LEDs."""
    serial: str = Field(..., description="Device serial number")
    duration: int = Field(default=20, description="Duration in seconds (default 20)")
    period: int = Field(default=160, description="Period in milliseconds")
    duty: int = Field(default=50, description="Duty cycle (percent, 10-90)")


class RebootDeviceParams(BaseModel):
    """Parameters for rebooting a device."""
    serial: str = Field(..., description="Device serial number")


class GetDeviceLLDPCDPParams(BaseModel):
    """Parameters for getting LLDP/CDP info for a device."""
    serial: str = Field(..., description="Device serial number")


# --- Tool Functions ---

def get_device(client: MerakiAPIClient, params: GetDeviceParams) -> dict:
    """Get details for a single device by serial number."""
    resp = client.get(f"/devices/{params.serial}")
    return {"success": True, "device": resp.json()}


def update_device(client: MerakiAPIClient, params: UpdateDeviceParams) -> dict:
    """Update attributes of a device."""
    data: Dict[str, Any] = {}
    if params.name is not None:
        data["name"] = params.name
    if params.tags is not None:
        data["tags"] = params.tags
    if params.address is not None:
        data["address"] = params.address
    if params.notes is not None:
        data["notes"] = params.notes
    if params.move_map_marker is not None:
        data["moveMapMarker"] = params.move_map_marker

    resp = client.put(f"/devices/{params.serial}", json=data)
    return {"success": True, "message": "Device updated", "device": resp.json()}


def get_device_clients(client: MerakiAPIClient, params: GetDeviceClientsParams) -> dict:
    """List the clients of a device within a given timespan."""
    query = {"timespan": params.timespan}
    resp = client.get(f"/devices/{params.serial}/clients", params=query)
    clients = resp.json()
    return {"success": True, "count": len(clients), "clients": clients}


def get_device_uplink(client: MerakiAPIClient, params: GetDeviceUplinkParams) -> dict:
    """Get the management interface settings for a device."""
    resp = client.get(f"/devices/{params.serial}/managementInterface")
    return {"success": True, "management_interface": resp.json()}


def blink_device_leds(client: MerakiAPIClient, params: BlinkDeviceLEDsParams) -> dict:
    """Blink the LEDs on a device to identify it."""
    data = {
        "duration": params.duration,
        "period": params.period,
        "duty": params.duty,
    }
    resp = client.post(f"/devices/{params.serial}/blinkLeds", json=data)
    return {"success": True, "message": f"LEDs blinking on {params.serial}", "result": resp.json()}


def reboot_device(client: MerakiAPIClient, params: RebootDeviceParams) -> dict:
    """Reboot a device."""
    resp = client.post(f"/devices/{params.serial}/reboot")
    return {"success": True, "message": f"Reboot initiated for {params.serial}", "result": resp.json()}


def get_device_lldp_cdp(client: MerakiAPIClient, params: GetDeviceLLDPCDPParams) -> dict:
    """Get LLDP and CDP information for a device."""
    resp = client.get(f"/devices/{params.serial}/lldpCdp")
    return {"success": True, "lldp_cdp": resp.json()}
