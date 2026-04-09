"""
API client for the Meraki Dashboard API.
"""

import logging
from typing import Any, Dict, Optional

import requests

from meraki_mcp.utils.config import ServerConfig

logger = logging.getLogger(__name__)


class MerakiAPIClient:
    """HTTP client for Meraki Dashboard API requests."""

    def __init__(self, config: ServerConfig):
        self.config = config
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {config.api_key}",
            "Accept": "application/json",
            "Content-Type": "application/json",
        })

    def get(
        self, path: str, params: Optional[Dict[str, Any]] = None
    ) -> requests.Response:
        """Send a GET request to the Meraki API."""
        url = f"{self.config.base_url}{path}"
        logger.debug(f"GET {url} params={params}")
        resp = self.session.get(url, params=params, timeout=self.config.timeout)
        resp.raise_for_status()
        return resp

    def post(
        self, path: str, json: Optional[Dict[str, Any]] = None
    ) -> requests.Response:
        """Send a POST request to the Meraki API."""
        url = f"{self.config.base_url}{path}"
        logger.debug(f"POST {url}")
        resp = self.session.post(url, json=json, timeout=self.config.timeout)
        resp.raise_for_status()
        return resp

    def put(
        self, path: str, json: Optional[Dict[str, Any]] = None
    ) -> requests.Response:
        """Send a PUT request to the Meraki API."""
        url = f"{self.config.base_url}{path}"
        logger.debug(f"PUT {url}")
        resp = self.session.put(url, json=json, timeout=self.config.timeout)
        resp.raise_for_status()
        return resp

    def delete(self, path: str) -> requests.Response:
        """Send a DELETE request to the Meraki API."""
        url = f"{self.config.base_url}{path}"
        logger.debug(f"DELETE {url}")
        resp = self.session.delete(url, timeout=self.config.timeout)
        resp.raise_for_status()
        return resp
