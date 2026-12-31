# A WordPress restore that needed a second look

**Workplace case study · Service recovery · WordPress and Elementor**

Our website went offline after a plugin update failed. I restored it from a backup taken earlier that day. The pages loaded again, but the header and footer had reverted to an older layout.

## Finding the fault

The page content looked right. The parts that had changed were common to several pages. That led me to the shared templates in Elementor, where I could fix the layout once for the whole site.

## Checking the live site

I reconnected the header and footer, checked the footer links and cleared the site cache. I then went back through the published pages to check the layout and navigation a visitor would see.

For a site that people use to find support, getting to the right contact information matters as much as getting the homepage to load.

[Back to the portfolio](../README.md) · [UniFi troubleshooting](./vlan-design.md)
