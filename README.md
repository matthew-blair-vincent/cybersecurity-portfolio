<h1 align="center">🛡️ Cybersecurity Portfolio</h1>
<h2 align="center">Matthew Blair-Vincent</h2>

<p align="center">
  <strong>Security Lead at Oceander CIC</strong><br>
  Intelligence Analysis · Security Operations · Governance
</p>

<p align="center">
  <a href="https://www.credly.com/badges/1161a5aa-82f5-4195-b02c-9c63b625ac55/public_url"><img src="https://img.shields.io/badge/CompTIA-Security%2B-B42332?style=for-the-badge" alt="CompTIA Security+ — verify on Credly"></a>
  <a href="https://www.credly.com/badges/ae342fa7-93d7-44d9-a6d9-e1c93e198db0/public_url"><img src="https://img.shields.io/badge/Google-Cybersecurity-185ABC?style=for-the-badge&amp;logo=google&amp;logoColor=white" alt="Google Cybersecurity Professional Certificate — verify on Credly"></a>
</p>

<p align="center">
  <a href="https://github.com/matthew-blair-vincent/cybersecurity-portfolio/raw/refs/heads/main/Matthew_Blair-Vincent_Cybersecurity_CV.pdf"><img src="https://img.shields.io/badge/Download-CV_%C2%B7_PDF-0077B5?style=for-the-badge&amp;logo=readme&amp;logoColor=white" alt="Download Matthew Blair-Vincent’s CV (PDF)"></a>
</p>

<p align="center">
  <a href="#investigations">Investigations</a> ·
  <a href="#oceander">Security at work</a> ·
  <a href="#labs">Lab results</a> ·
  <a href="https://www.linkedin.com/in/matthew-b-5254b6113/">LinkedIn (sign-in may be required)</a>
</p>

I’m Matt. In the Parachute Regiment I compared reports of insurgent activity and briefed commanders on the risks to planned operations in Afghanistan. Later, I trained rangers in French in the DRC and combined open-source research with undercover work on a wildlife trafficking investigation in South Africa.

Today I lead security at Oceander CIC. One part of the job is checking whether the evidence supports what’s been reported. A colleague and I compared incident reports with CCTV and occupancy records. In some cases, the records didn’t support the original attribution.

<a name="investigations"></a>
## 🔎 Investigations and case notes

### 📡 [Wireless capture review · 56 packets, no authentication evidence](./lab-notes/wireless-capture-review.md)

**Immersive Labs** · The saved file and the live monitor showed different access points. Here’s why I couldn’t use one to explain the other.

### 🔀 [UniFi · Fixing a VLAN issue and getting the office connected](./lab-notes/vlan-design.md)

**Workplace networking** · I resolved a VLAN issue, ran Ethernet above a suspended ceiling and installed another access point so we could connect from the office.

### 🛡️ [Cyber Essentials · My contribution to certification](./lab-notes/cyber-essentials.md)

**Workplace case study** · Endpoint protection, account access and the evidence I’d retain for renewal.

### 🛠️ [WordPress recovery · The site loaded, but the layout was wrong](./lab-notes/wordpress-recovery.md)

**Operational case study** · A same-day restore brought the site back. Checking navigation and footer links revealed what still needed fixing.

### 📊 [Splunk · Five failures before a successful sign-in](./lab-notes/splunk/README.md)

**Synthetic investigation** · Compare two detection rules on 18 sign-in events. Includes the CSV, SPL and a tested Python cross-check.

### 🐧 [Ubuntu hardening · What did the disk layout actually prove?](./lab-notes/ubuntu-hardening.md)

**Personal lab** · Tracing the encrypted root volume and checking the boot configuration separately.

<a name="oceander"></a>
## 🏢 Security at work · Oceander CIC

[![Verify Oceander CIC’s Cyber Essentials certificate on BlockMark](https://img.shields.io/badge/Oceander_CIC-Cyber_Essentials_%C2%B7_Apr_2026-087F6D?style=flat-square)](https://registry.blockmarktech.com/certificates/90a676bc-394d-4950-abbd-68a28a8a03fa/)

As co-founder, director and Security Lead, I work across IT security, data protection and safeguarding. In supported accommodation, even a routine request for information can affect a resident’s safety.

- **[Cyber Essentials](./lab-notes/cyber-essentials.md)** — helped Oceander achieve certification by strengthening endpoint protection and reviewing password and account access policies.
- **[Information sharing](./lab-notes/cyber-essentials.md#a-practical-example-of-the-judgement-involved)** — assess what partner agencies need to know and which personal details should stay private.
- **AI governance** — wrote guidance for staff on keeping sensitive information out of public AI tools.
- **[Service recovery](./lab-notes/wordpress-recovery.md)** — restored our WordPress site from a same-day backup after a failed plugin update.

<a name="labs"></a>
## 📊 Lab results

*Figures from 28 November 2026, with the TryHackMe ranking updated on 27 December 2026.*

### Immersive Labs

I completed **316 labs** and earned **20,000 points**, ranking **364th of 8,284** (top 4.4%). My exercises covered incident response, digital forensics and wireless security.

[How I spotted a mismatch between a saved capture and a live wireless monitor →](./lab-notes/wireless-capture-review.md)

### [TryHackMe · Shouldersurfer](https://tryhackme.com/p/Shouldersurfer)

[![TryHackMe top 7 percent](https://img.shields.io/badge/TryHackMe-Top_7%25-B42332?style=for-the-badge&logo=tryhackme&logoColor=white)](https://tryhackme.com/p/Shouldersurfer)
[![Longest streak of 48 days](https://img.shields.io/badge/Streak-48_days-B45309?style=for-the-badge)](https://tryhackme.com/p/Shouldersurfer)

My longest streak was **48 days**, with 742 activity events recorded over the year.

## 🧰 Tools in practice

| Tool | What I worked on | Explore |
| --- | --- | --- |
| Splunk | Set out two sign-in rules in SPL. The Python check ran against 18 events. The SPL is untested. | [Synthetic case](./lab-notes/splunk/README.md) · [Python check](./lab-notes/splunk/check.py) |
| Linux | Traced the root filesystem back to its encrypted container. | [Ubuntu checks](./lab-notes/ubuntu-hardening.md) |
| Aircrack-ng | Checked whether a lab capture contained evidence of an authentication exchange. | [Wireless analysis](./lab-notes/wireless-capture-review.md) |
| Wireshark | Used display filters to isolate traffic and inspect packets. | [Wireshark filter guide](https://www.wireshark.org/docs/wsug_html_chunked/ChWorkBuildDisplayFilterSection.html) |
| Windows | Examined Registry entries for signs of suspicious activity. | [Microsoft guide to startup keys](https://learn.microsoft.com/en-us/windows/win32/setupapi/run-and-runonce-registry-keys) |

## 🤝 Get in touch

I’m interested in SOC analyst, cyber threat intelligence and security governance roles, especially with organisations that serve the public.

[LinkedIn (sign-in may be required) →](https://www.linkedin.com/in/matthew-b-5254b6113/) · [GitHub profile](https://github.com/matthew-blair-vincent) · [View my CV (PDF)](./Matthew_Blair-Vincent_Cybersecurity_CV.pdf)
