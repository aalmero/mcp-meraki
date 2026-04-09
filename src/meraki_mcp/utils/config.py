"""
Configuration module for the Meraki MCP server.
"""

from typing import Optional

from pydantic import BaseModel, Field


class ServerConfig(BaseModel):
    """Server configuration for Meraki MCP."""

    api_key: str = Field(..., description="Meraki Dashboard API key")
    base_url: str = Field(
        default="https://api.meraki.com/api/v1",
        description="Meraki API base URL",
    )
    org_id: Optional[str] = Field(
        default=None,
        description="Default organization ID (optional filter)",
    )
    debug: bool = False
    timeout: int = 30
