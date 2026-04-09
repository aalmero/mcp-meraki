"""
Organization tools for the Meraki MCP server.
"""

import logging
from typing import Optional

from pydantic import BaseModel, Field

from meraki_mcp.utils.api_client import MerakiAPIClient

logger = logging.getLogger(__name__)


# --- Parameter Models ---

class ListOrganizationsParams(BaseModel):
    """Parameters for listing organizations."""
    pass


class GetOrganizationParams(BaseModel):
    """Parameters for getting a single organization."""
    organization_id: str = Field(..., description="Organization ID")


class ListOrganizationNetworksParams(BaseModel):
    """Parameters for listing networks in an organization."""
    organization_id: str = Field(..., description="Organization ID")
    per_page: int = Field(default=50, description="Number of results per page (max 100000)")


class ListOrganizationDevicesParams(BaseModel):
    """Parameters for listing devices in an organization."""
    organization_id: str = Field(..., description="Organization ID")
    per_page: int = Field(default=50, description="Number of results per page")
    product_types: Optional[str] = Field(
        default=None,
        description="Filter by product type (e.g. wireless, switch, appliance, camera)",
    )


class GetOrganizationDeviceStatusesParams(BaseModel):
    """Parameters for getting device statuses in an organization."""
    organization_id: str = Field(..., description="Organization ID")
    per_page: int = Field(default=50, description="Number of results per page")


class ListOrganizationAdminsParams(BaseModel):
    """Parameters for listing admins in an organization."""
    organization_id: str = Field(..., description="Organization ID")


# --- Tool Functions ---

def list_organizations(client: MerakiAPIClient, params: ListOrganizationsParams) -> dict:
    """List the organizations the API key has access to."""
    resp = client.get("/organizations")
    orgs = resp.json()
    return {"success": True, "count": len(orgs), "organizations": orgs}


def get_organization(client: MerakiAPIClient, params: GetOrganizationParams) -> dict:
    """Get details for a single organization."""
    resp = client.get(f"/organizations/{params.organization_id}")
    return {"success": True, "organization": resp.json()}


def list_organization_networks(
    client: MerakiAPIClient, params: ListOrganizationNetworksParams
) -> dict:
    """List the networks in an organization."""
    query = {"perPage": params.per_page}
    resp = client.get(f"/organizations/{params.organization_id}/networks", params=query)
    networks = resp.json()
    return {"success": True, "count": len(networks), "networks": networks}


def list_organization_devices(
    client: MerakiAPIClient, params: ListOrganizationDevicesParams
) -> dict:
    """List the devices in an organization."""
    query: dict = {"perPage": params.per_page}
    if params.product_types:
        query["productTypes[]"] = params.product_types
    resp = client.get(f"/organizations/{params.organization_id}/devices", params=query)
    devices = resp.json()
    return {"success": True, "count": len(devices), "devices": devices}


def get_organization_device_statuses(
    client: MerakiAPIClient, params: GetOrganizationDeviceStatusesParams
) -> dict:
    """Get the device statuses for an organization."""
    query = {"perPage": params.per_page}
    resp = client.get(
        f"/organizations/{params.organization_id}/devices/statuses", params=query
    )
    statuses = resp.json()
    return {"success": True, "count": len(statuses), "statuses": statuses}


def list_organization_admins(
    client: MerakiAPIClient, params: ListOrganizationAdminsParams
) -> dict:
    """List the admins in an organization."""
    resp = client.get(f"/organizations/{params.organization_id}/admins")
    admins = resp.json()
    return {"success": True, "count": len(admins), "admins": admins}
