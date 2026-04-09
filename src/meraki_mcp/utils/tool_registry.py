"""
Tool registry for the Meraki MCP server.

Centralizes all tool definitions: function, params model, and description.
"""

from typing import Any, Callable, Dict, Tuple, Type

from meraki_mcp.tools.organization_tools import (
    GetOrganizationDeviceStatusesParams,
    GetOrganizationParams,
    ListOrganizationAdminsParams,
    ListOrganizationDevicesParams,
    ListOrganizationNetworksParams,
    ListOrganizationsParams,
    get_organization,
    get_organization_device_statuses,
    list_organization_admins,
    list_organization_devices,
    list_organization_networks,
    list_organizations,
)
from meraki_mcp.tools.network_tools import (
    CreateNetworkParams,
    DeleteNetworkParams,
    GetNetworkClientsParams,
    GetNetworkParams,
    GetNetworkTrafficParams,
    UpdateNetworkParams,
    create_network,
    delete_network,
    get_network,
    get_network_clients,
    get_network_traffic,
    update_network,
)
from meraki_mcp.tools.device_tools import (
    BlinkDeviceLEDsParams,
    GetDeviceClientsParams,
    GetDeviceLLDPCDPParams,
    GetDeviceParams,
    GetDeviceUplinkParams,
    RebootDeviceParams,
    UpdateDeviceParams,
    blink_device_leds,
    get_device,
    get_device_clients,
    get_device_lldp_cdp,
    get_device_uplink,
    reboot_device,
    update_device,
)
from meraki_mcp.tools.wireless_tools import (
    GetSSIDParams,
    ListSSIDsParams,
    UpdateSSIDParams,
    get_ssid,
    list_ssids,
    update_ssid,
)
from meraki_mcp.tools.switch_tools import (
    GetSwitchPortParams,
    GetSwitchPortStatusesParams,
    ListSwitchPortsParams,
    UpdateSwitchPortParams,
    get_switch_port,
    get_switch_port_statuses,
    list_switch_ports,
    update_switch_port,
)

# (impl_func, params_model, description)
ToolDefinition = Tuple[Callable, Type[Any], str]


def get_tool_definitions() -> Dict[str, ToolDefinition]:
    """Return all available Meraki tool definitions."""
    return {
        # Organization tools
        "list_organizations": (
            list_organizations, ListOrganizationsParams,
            "List the organizations the API key has access to",
        ),
        "get_organization": (
            get_organization, GetOrganizationParams,
            "Get details for a single organization",
        ),
        "list_organization_networks": (
            list_organization_networks, ListOrganizationNetworksParams,
            "List the networks in an organization",
        ),
        "list_organization_devices": (
            list_organization_devices, ListOrganizationDevicesParams,
            "List the devices in an organization",
        ),
        "get_organization_device_statuses": (
            get_organization_device_statuses, GetOrganizationDeviceStatusesParams,
            "Get the online/offline status of devices in an organization",
        ),
        "list_organization_admins": (
            list_organization_admins, ListOrganizationAdminsParams,
            "List the admins in an organization",
        ),
        # Network tools
        "get_network": (
            get_network, GetNetworkParams,
            "Get details for a single network",
        ),
        "create_network": (
            create_network, CreateNetworkParams,
            "Create a new network in an organization",
        ),
        "update_network": (
            update_network, UpdateNetworkParams,
            "Update an existing network",
        ),
        "delete_network": (
            delete_network, DeleteNetworkParams,
            "Delete a network",
        ),
        "get_network_clients": (
            get_network_clients, GetNetworkClientsParams,
            "List the clients on a network within a given timespan",
        ),
        "get_network_traffic": (
            get_network_traffic, GetNetworkTrafficParams,
            "Get the traffic analysis data for a network",
        ),
        # Device tools
        "get_device": (
            get_device, GetDeviceParams,
            "Get details for a single device by serial number",
        ),
        "update_device": (
            update_device, UpdateDeviceParams,
            "Update attributes of a device (name, tags, address, notes)",
        ),
        "get_device_clients": (
            get_device_clients, GetDeviceClientsParams,
            "List the clients of a device within a given timespan",
        ),
        "get_device_uplink": (
            get_device_uplink, GetDeviceUplinkParams,
            "Get the management interface settings for a device",
        ),
        "blink_device_leds": (
            blink_device_leds, BlinkDeviceLEDsParams,
            "Blink the LEDs on a device to physically identify it",
        ),
        "reboot_device": (
            reboot_device, RebootDeviceParams,
            "Reboot a device",
        ),
        "get_device_lldp_cdp": (
            get_device_lldp_cdp, GetDeviceLLDPCDPParams,
            "Get LLDP and CDP neighbor information for a device",
        ),
        # Wireless tools
        "list_ssids": (
            list_ssids, ListSSIDsParams,
            "List the MR SSIDs in a wireless network",
        ),
        "get_ssid": (
            get_ssid, GetSSIDParams,
            "Get details for a single SSID",
        ),
        "update_ssid": (
            update_ssid, UpdateSSIDParams,
            "Update the attributes of an SSID (name, auth, PSK, VLAN, etc.)",
        ),
        # Switch tools
        "list_switch_ports": (
            list_switch_ports, ListSwitchPortsParams,
            "List the switch ports for a switch",
        ),
        "get_switch_port": (
            get_switch_port, GetSwitchPortParams,
            "Get details for a single switch port",
        ),
        "update_switch_port": (
            update_switch_port, UpdateSwitchPortParams,
            "Update the attributes of a switch port (VLAN, PoE, type, etc.)",
        ),
        "get_switch_port_statuses": (
            get_switch_port_statuses, GetSwitchPortStatusesParams,
            "Get the status of all ports on a switch",
        ),
    }
