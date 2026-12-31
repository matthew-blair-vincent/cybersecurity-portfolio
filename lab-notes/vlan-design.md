# UniFi | VLAN troubleshooting and network segmentation

**Workplace networking case study**

## Objective

Separate network traffic while maintaining connectivity and access to the appropriate wireless network.

## Investigation

A switch-port configuration change caused an access point to become unavailable in the management controller. I traced the physical connection and identified that the affected port was an uplink serving multiple devices rather than a dedicated endpoint port.

The uplink needed to carry multiple networks, whereas the endpoint required only its assigned network. This distinction helped isolate the configuration issue.

Controller visibility alone was insufficient to determine the impact on wireless clients.

## Outcome

I resolved the connectivity issue and installed an additional UniFi access point to extend access to the required network.

## Lessons

- Verify physical topology and port roles before changing VLAN assignments.
- Distinguish endpoint access ports from uplinks carrying multiple networks.
- Validate management connectivity and client access separately.

[UniFi port guidance](https://help.ui.com/hc/en-us/articles/26136855808919-Switch-Port-VLAN-Assignment-Trunk-Access-Ports) · [Portfolio](../README.md)
