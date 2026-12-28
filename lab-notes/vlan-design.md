# UniFi | Fixing a VLAN issue and getting the office connected

I wanted to put some wired equipment on a separate VLAN. I changed the network on a switch port and promptly lost management access to one of our wireless access points.

## Where the cable went

I'd treated the port as though it only served the kit I wanted to move. When I traced the cable, I realised it fed another switch. Both the wired equipment and the access point were connected to it.

That changed how I looked at the problem. The link between the switches had to carry several networks. The wired equipment only needed one.

One possible explanation was that I'd moved the access point's management traffic onto the wrong network. Seeing it go offline in the controller didn't tell me whether people on Wi-Fi had lost their connection as well.

## Getting the office connected

I got the original issue sorted and the setup worked well. We also wanted access to the VLAN from our office, so I ran an Ethernet cable above the suspended ceiling and installed another UniFi access point in the office myself. We could then connect to the VLAN from there.

The first thing I'd do next time is check what's on the other end of the cable before changing a port setting. In this case, one port change affected kit I hadn't intended to touch.

[UniFi port guidance](https://help.ui.com/hc/en-us/articles/26136855808919-Switch-Port-VLAN-Assignment-Trunk-Access-Ports) · [Portfolio](../README.md)
