# WordPress recovery | The site loaded, but the layout was wrong

**Operational case study · Availability and recovery**

After a failed plugin update, our website became unavailable. I restored it using a backup from the same day. When the site came back, the header and footer had reverted. A successful page load would have been a poor stopping point.

## What I worked through

1. **Recovery point.** I located the hosted backup and used a copy from that day. I had also made a separate database export through phpMyAdmin.
2. **Visible checks.** I compared the restored pages with the layout I expected. The main content was back, but the shared header and footer needed attention.
3. **Repair.** I reconnected the shared layout elements in Elementor, checked the footer links and cleared the site cache. I then reviewed the published pages.

## Two things I would record separately

| Check | Why it mattered |
| --- | --- |
| Could a visitor load the site? | This was the first sign that availability had returned. |
| Could a visitor navigate it and reach the right contact and privacy information? | Shared templates could be wrong across multiple pages even when individual pages loaded. |

A database export and a site backup serve different purposes. The database holds content and configuration, while uploaded media, plugin files and theme files may need separate recovery. I'd confirm what's included before relying on either copy for a full restore.

## What I would improve

I didn't record a measured recovery time or establish a definitive root cause. The failed update was a useful lead, but I had insufficient evidence to attribute the outage to a specific component.

For the next maintenance window I'd keep a short before-and-after checklist covering a landing page, an internal page, mobile navigation, contact links and a test form submission. I'd record the time each check passed so the recovery timeline reflects what a visitor could actually do.

[Back to the portfolio](../README.md)
