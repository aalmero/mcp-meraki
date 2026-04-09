"""Tests for organization tools."""

import unittest
from unittest.mock import MagicMock, patch

from meraki_mcp.tools.organization_tools import (
    ListOrganizationsParams,
    GetOrganizationParams,
    ListOrganizationNetworksParams,
    list_organizations,
    get_organization,
    list_organization_networks,
)


class TestOrganizationTools(unittest.TestCase):
    def setUp(self):
        self.client = MagicMock()

    def test_list_organizations(self):
        self.client.get.return_value.json.return_value = [
            {"id": "123", "name": "Test Org"}
        ]
        result = list_organizations(self.client, ListOrganizationsParams())
        self.assertTrue(result["success"])
        self.assertEqual(result["count"], 1)
        self.client.get.assert_called_once_with("/organizations")

    def test_get_organization(self):
        self.client.get.return_value.json.return_value = {"id": "123", "name": "Test Org"}
        result = get_organization(self.client, GetOrganizationParams(organization_id="123"))
        self.assertTrue(result["success"])
        self.assertEqual(result["organization"]["id"], "123")
        self.client.get.assert_called_once_with("/organizations/123")

    def test_list_organization_networks(self):
        self.client.get.return_value.json.return_value = [
            {"id": "N_1", "name": "Net1"},
            {"id": "N_2", "name": "Net2"},
        ]
        params = ListOrganizationNetworksParams(organization_id="123", per_page=10)
        result = list_organization_networks(self.client, params)
        self.assertTrue(result["success"])
        self.assertEqual(result["count"], 2)
        self.client.get.assert_called_once_with(
            "/organizations/123/networks", params={"perPage": 10}
        )


if __name__ == "__main__":
    unittest.main()
