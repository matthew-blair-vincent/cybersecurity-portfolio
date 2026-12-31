# The UniFi port that served more than one device

**Workplace case study · Network segmentation · VLANs**

I changed the VLAN on a switch port for what I thought was a single wired device. An access point then disappeared from the UniFi controller. That was my first clue that the port was doing more than I’d assumed.

## Following the cable

I traced the connection and found a switch uplink. The port carried traffic for several devices, including the access point.

| Connection | What the link needed to carry |
| --- | --- |
| Wired device | The one network assigned to that device |
| Switch uplink | The networks needed by the devices beyond it, including the management path to the access point |

Restricting the uplink to one VLAN could interrupt management traffic. Losing sight of the access point in the controller told me I had a management problem. It couldn’t tell me which wireless clients, if any, had lost access.

## Getting the office connected

Once I’d resolved the VLAN issue and restored connectivity, I ran an Ethernet cable and installed an additional UniFi access point. That gave us access to the staff network from the office.

My takeaway was to trace the link before changing a port’s VLAN assignment and check controller access and client connectivity separately.

[Back to the portfolio](../README.md) · [Workplace security and Cyber Essentials](./cyber-essentials.md)
