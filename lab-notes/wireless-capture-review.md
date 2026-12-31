# Could this capture show a Wi-Fi handshake?

**Immersive Labs · Wireless packet analysis · Kali Linux and Aircrack-ng · November 2026**

The saved file contained **56 packets** and listed one wireless network. A live monitor showed **187 data frames** in just 30 seconds. I checked whether those figures described the same traffic before using one to explain the other.

## Comparing the two sources

| Source | Observation | What I could establish |
| --- | --- | --- |
| Saved capture | 56 packets, one network, no EAPOL frames reported | The file was readable. I couldn’t reconstruct a four-way handshake from it. |
| Later live view | 331 beacons and 187 data frames in 30 seconds | The monitor was seeing traffic in that interval. |

The **BSSIDs** differed. These identifiers distinguish wireless service sets even when they share a network name. The time windows differed too. That ruled out treating the live counters as a measure of what the file should contain.

## My assessment

In this exercise I was looking for the EAPOL key frames that make up the WPA four-way handshake. The analysis tool reported none in the file. A busy network can still produce a capture that misses the exchange.

I could report that the capture lacked the frames I needed. Whether a device had successfully connected remained an open question.

[Back to the portfolio](../README.md) · [Sign-in analysis with Splunk and Python](./splunk/README.md)
