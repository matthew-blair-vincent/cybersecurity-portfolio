# Wireless packet analysis | 56 packets, no authentication evidence

**Immersive Labs · 17 November 2026 · Kali Linux and Aircrack-ng**

The capture opened and the tool identified a wireless network. I initially had two reasons to think I had useful data. The line that mattered was further down the output.

> Packets contained no EAPOL data

## What I could establish

I went back through two screenshots from the exercise. I've labelled the access points A and B so the network identifiers stay out of this report.

| Evidence | Observation | What it supports |
| --- | --- | --- |
| Saved capture | 56 packets read, one network listed | The file contained readable traffic for access point A. |
| Analysis of that file | Zero handshakes detected and no EAPOL data reported | I couldn't assess an authentication exchange from this file. |
| Later live view | 331 beacons and 187 data frames in a 30-second view | The monitor was seeing traffic for access point B. |

## The detail I nearly missed

The access point identifier (BSSID) in the saved file differed from the one in the live view. It would have been easy to point to those 187 data frames and say the file should have contained the exchange. That comparison would have mixed two different sources. The live counters also described a different observation window.

EAPOL is the protocol I'd expect to see carrying key exchange messages in this exercise. A total packet count doesn't tell me which protocols were present.

## My assessment

**The saved file was insufficient to answer the question.** I couldn't infer that authentication had failed, that nobody had connected or that the network was secure. I also couldn't establish why the relevant frames were absent.

For a future investigation I'd record the file name, observation window and a consistent pseudonym for each access point beside every screenshot. That gives the next analyst a way to check whether two observations belong together.

[Back to the portfolio](../README.md)
