"""
Wireless (SSID) tools for the Meraki MCP server.
"""

import logging
from typing import Any, Dict, Optional

from pydantic import BaseModel, Field

from meraki_mcp.utils.api_client import MerakiAPIClient

logger = logging.getLogger(__name__)


# --- Parameter Models ---

class ListSSIDsParams(BaseModel):
    """Parameters for listing SSIDs on a network."""
    network_id: str = Field(..., description="Network ID")


class GetSSIDParams(BaseModel):
    """Parameters for getting a single SSID."""
    network_id: str = Field(..., description="Network ID")
    ssid_number: int = Field(..., description="SSID number (0-14)")


class UpdateSSIDParams(BaseModel):
    """Parameters for updating an SSID."""
    network_id: str = Field(..., description="Network ID")
    ssid_number: int = Field(..., description="SSID number (0-14)")
    name: Optional[str] = Field(default=None, description="SSID name")
    enabled: Optional[bool] = Field(default=None, description="Whether the SSID is enabled")
    auth_mode: Optional[str] = Field(
        default=None,
        description="Auth mode (open, psk, 8021x-meraki, 8021x-radius, etc.)",
    )
    psk: Optional[str] = Field(default=None, description="Pre-shared key (for psk auth mode)")
    encryption_mode: Optional[str] = Field(
        default=None, description="Encryption mode (wep, wpa)"
    )
    wpa_encryption_mode: Optional[str] = Field(
        default=None, description="WPA encryption mode (WPA1 only, WPA1 and WPA2, WPA2 only, WPA3 only, etc.)"
    )
    splash_page: Optional[str] = Field(
        default=None, description="Splash page type (None, Click-through, etc.)"
    )
    vlan_id: Optional[int] = Field(default=None, description="VLAN ID")
    ip_assignment_mode: Optional[str] = Field(
        default=None, description="IP assignment mode (NAT, Bridge, etc.)"
    )
    visible: Optional[bool] = Field(default=None, description="Whether the SSID is advertised")
    band_selection: Optional[str] = Field(
        default=None, description="Band selection (Dual band, 5 GHz only, etc.)"
    )


# --- Tool Functions ---

def list_ssids(client: MerakiAPIClient, params: ListSSIDsParams) -> dict:
    """List the MR SSIDs in a network."""
    resp = client.get(f"/networks/{params.network_id}/wireless/ssids")
    ssids = resp.json()
    return {"success": True, "count": len(ssids), "ssids": ssids}


def get_ssid(client: MerakiAPIClient, params: GetSSIDParams) -> dict:
    """Get details for a single SSID."""
    resp = client.get(
        f"/networks/{params.network_id}/wireless/ssids/{params.ssid_number}"
    )
    return {"success": True, "ssid": resp.json()}


def update_ssid(client: MerakiAPIClient, params: UpdateSSIDParams) -> dict:
    """Update the attributes of an SSID."""
    data: Dict[str, Any] = {}
    if params.name is not None:
        data["name"] = params.name
    if params.enabled is not None:
        data["enabled"] = params.enabled
    if params.auth_mode is not None:
        data["authMode"] = params.auth_mode
    if params.psk is not None:
        data["psk"] = params.psk
    if params.encryption_mode is not None:
        data["encryptionMode"] = params.encryption_mode
    if params.wpa_encryption_mode is not None:
        data["wpaEncryptionMode"] = params.wpa_encryption_mode
    if params.splash_page is not None:
        data["splashPage"] = params.splash_page
    if params.vlan_id is not None:
        data["vlanId"] = params.vlan_id
    if params.ip_assignment_mode is not None:
        data["ipAssignmentMode"] = params.ip_assignment_mode
    if params.visible is not None:
        data["visible"] = params.visible
    if params.band_selection is not None:
        data["bandSelection"] = params.band_selection

    resp = client.put(
        f"/networks/{params.network_id}/wireless/ssids/{params.ssid_number}",
        json=data,
    )
    return {"success": True, "message": "SSID updated", "ssid": resp.json()}
