<h1 align="center">Matthew Blair-Vincent</h1>

<p align="center">
  <strong>Cybersecurity &amp; Intelligence</strong> · North East England · English &amp; French
</p>

<p align="center">
  <a href="https://www.credly.com/badges/1161a5aa-82f5-4195-b02c-9c63b625ac55/public_url"><img src="https://img.shields.io/badge/CompTIA-Security%2B-B42332?style=for-the-badge" alt="CompTIA Security+ — verify on Credly"></a>
  <a href="https://www.credly.com/badges/ae342fa7-93d7-44d9-a6d9-e1c93e198db0/public_url"><img src="https://img.shields.io/badge/Google-Cybersecurity-185ABC?style=for-the-badge&amp;logo=google&amp;logoColor=white" alt="Google Cybersecurity Professional Certificate — verify on Credly"></a>
</p>

<p align="center">
  <strong><a href="./Matthew_Blair-Vincent_Cybersecurity_CV.pdf">View CV (PDF)</a></strong> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/matthew-b-5254b6113/">LinkedIn</a> &nbsp;·&nbsp;
  <a href="https://tryhackme.com/p/Shouldersurfer">TryHackMe</a>
</p>

I’m Matt, **Security Lead at Oceander CIC**. I configured endpoint protection on every workstation and helped us achieve Cyber Essentials across the whole organisation. Before that, I worked in tactical intelligence with the Parachute Regiment and investigated the wildlife trade in South Africa.

I’m looking for a role in **security operations (SOC), cyber threat intelligence or security governance**. I’m particularly interested in work that protects public services.

<a name="investigations"></a>
## Which sign-in would you investigate?

**[Splunk SPL and Python · Detection exercise](./lab-notes/splunk/README.md)**

I checked 18 synthetic events for a successful sign-in after five failures in five minutes. Counting by IP address flagged **finch** and **robin**. Two of the failures counted against robin belonged to a different user on the same IP.

[![Failed attempts in the five minutes before each success. Finch had five on the same account. Robin had three and shared an IP with another account that had two. Tern had three. Only finch met the threshold.](./lab-notes/splunk/sign-in-comparison.svg)](./lab-notes/splunk/README.md)

[Read my analysis and handover](./lab-notes/splunk/README.md) · [Inspect the events](./lab-notes/splunk/auth_events.csv) · [View the Python check](./lab-notes/splunk/check.py)

<a name="oceander"></a>
## Security at work

Oceander provides supported accommodation. I lead on IT security, data protection and safeguarding.

- **[Cyber Essentials and data protection](./lab-notes/cyber-essentials.md)** — I reviewed password and access policies and wrote guidance on keeping sensitive information out of public AI tools. [Oceander’s certificate](https://registry.blockmarktech.com/certificates/90a676bc-394d-4950-abbd-68a28a8a03fa/)
- **[UniFi network segmentation](./lab-notes/vlan-design.md)** — I traced a VLAN issue to a shared switch uplink, restored connectivity and installed an additional access point so we could use the staff network from the office.
- **[WordPress recovery](./lab-notes/wordpress-recovery.md)** — I restored the site from a same-day backup and repaired the shared header and footer after spotting that both had reverted.

## Intelligence and investigations

In Afghanistan I compared reports of insurgent activity and briefed commanders on the risks to planned operations. I later trained rangers in French in the Democratic Republic of the Congo. In South Africa I combined open-source intelligence (OSINT) with field research and wrote reports for a journalistic investigation.

One habit I’ve kept is checking an account against a second source. At Oceander, a colleague and I compared incident reports with independent records. I flagged cases where the evidence didn’t support the initial claim about who was involved.

<a name="labs"></a>
## Technical labs

- **[Wireless packet analysis](./lab-notes/wireless-capture-review.md)** — Why 187 live data frames couldn’t explain what was missing from a 56-packet capture.
- **[Linux hardening](./lab-notes/ubuntu-hardening.md)** — How I traced Ubuntu’s root filesystem to a LUKS2 encrypted volume and checked Secure Boot separately.

I completed **316 Immersive Labs exercises** by November 2026, ranking **364th of 8,284**. I reached the **[top 7% on TryHackMe](https://tryhackme.com/p/Shouldersurfer)** in December 2026.

---

**[Get in touch on LinkedIn](https://www.linkedin.com/in/matthew-b-5254b6113/)** · [Download my two-page CV](https://github.com/matthew-blair-vincent/cybersecurity-portfolio/raw/refs/heads/main/Matthew_Blair-Vincent_Cybersecurity_CV.pdf)
