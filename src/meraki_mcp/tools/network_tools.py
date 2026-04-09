"""
Network tools for the Meraki MCP server.
"""

import logging
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field

from meraki_mcp.utils.api_client import MerakiAPIClient

logger = logging.getLogger(__name__)


# --- Parameter Models ---

class GetNetworkParams(BaseModel):
    """Parameters for getting a network."""
    network_id: str = Field(..., description="Network ID")


class CreateNetworkParams(BaseModel):
    """Parameters for creating a network."""
    organization_id: str = Field(..., description="Organization ID")
    name: str = Field(..., description="Network name")
    product_types: List[str] = Field(
        ...,
        description="Product types (e.g. ['wireless', 'switch', 'appliance'])",
    )
    timezone: Optional[str] = Field(default=None, description="Timezone (e.g. America/Los_Angeles)")
    tags: Optional[List[str]] = Field(default=None, description="Network tags")
    notes: Optional[str] = Field(default=None, description="Notes for the network")


class UpdateNetworkParams(BaseModel):
    """Parameters for updating a network."""
    network_id: str = Field(..., description="Network ID")
    name: Optional[str] = Field(default=None, description="Network name")
    timezone: Optional[str] = Field(default=None, description="Timezone")
    tags: Optional[List[str]] = Field(default=None, description="Network tags")
    notes: Optional[str] = Field(default=None, description="Notes for the network")


class DeleteNetworkParams(BaseModel):
    """Parameters for deleting a network."""
    network_id: str = Field(..., description="Network ID")


class GetNetworkClientsParams(BaseModel):
    """Parameters for listing clients on a network."""
    network_id: str = Field(..., description="Network ID")
    timespan: int = Field(
        default=86400,
        description="Timespan in seconds to look back (max 2592000 = 30 days)",
    )
    per_page: int = Field(default=50, description="Number of results per page")


class GetNetworkTrafficParams(BaseModel):
    """Parameters for getting network traffic analysis."""
    network_id: str = Field(..., description="Network ID")
    timespan: int = Field(
        default=7200,
        description="Timespan in seconds (must be at least 2 hours = 7200)",
    )
    device_type: Optional[str] = Field(
        default=None, description="Filter by device type (wireless, combined)"
    )


# --- Tool Functions ---

def get_network(client: MerakiAPIClient, params: GetNetworkParams) -> dict:
    """Get details for a single network."""
    resp = client.get(f"/networks/{params.network_id}")
    return {"success": True, "network": resp.json()}


def create_network(client: MerakiAPIClient, params: CreateNetworkParams) -> dict:
    """Create a new network in an organization."""
    data: Dict[str, Any] = {
        "name": params.name,
        "productTypes": params.product_types,
    }
    if params.timezone:
        data["timeZone"] = params.timezone
    if params.tags:
        data["tags"] = params.tags
    if params.notes:
        data["notes"] = params.notes

    resp = client.post(f"/organizations/{params.organization_id}/networks", json=data)
    return {"success": True, "message": f"Network '{params.name}' created", "network": resp.json()}


def update_network(client: MerakiAPIClient, params: UpdateNetworkParams) -> dict:
    """Update an existing network."""
    data: Dict[str, Any] = {}
    if params.name is not None:
        data["name"] = params.name
    if params.timezone is not None:
        data["timeZone"] = params.timezone
    if params.tags is not None:
        data["tags"] = params.tags
    if params.notes is not None:
        data["notes"] = params.notes

    resp = client.put(f"/networks/{params.network_id}", json=data)
    return {"success": True, "message": "Network updated", "network": resp.json()}


def delete_network(client: MerakiAPIClient, params: DeleteNetworkParams) -> dict:
    """Delete a network."""
    client.delete(f"/networks/{params.network_id}")
    return {"success": True, "message": f"Network {params.network_id} deleted"}


def get_network_clients(client: MerakiAPIClient, params: GetNetworkClientsParams) -> dict:
    """List the clients on a network within a given timespan."""
    query = {"timespan": params.timespan, "perPage": params.per_page}
    resp = client.get(f"/networks/{params.network_id}/clients", params=query)
    clients = resp.json()
    return {"success": True, "count": len(clients), "clients": clients}


def get_network_traffic(client: MerakiAPIClient, params: GetNetworkTrafficParams) -> dict:
    """Get the traffic analysis data for a network."""
    query: dict = {"timespan": params.timespan}
    if params.device_type:
        query["deviceType"] = params.device_type
    resp = client.get(f"/networks/{params.network_id}/traffic", params=query)
    traffic = resp.json()
    return {"success": True, "count": len(traffic), "traffic": traffic}
