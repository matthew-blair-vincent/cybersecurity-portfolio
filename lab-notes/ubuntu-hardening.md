# Ubuntu hardening | Checking storage and boot protection separately

**Personal lab laptop · Ubuntu · December 2026**

I set up a dedicated Ubuntu laptop for cybersecurity training. I wanted to answer two questions. What protects the files if somebody removes the drive? What checks the software that starts the machine?

## Reading the disk layout

I used `lsblk -f` to see how the filesystems fitted together. This is a simplified interpretation of my output, with identifiers and sizes removed.

| Layer | What I saw | Interpretation |
| --- | --- | --- |
| Disk partition | LUKS2 | Encrypted container for the system volume |
| Inside the unlocked container | LVM2 | Logical volume management inside the encrypted boundary |
| Root filesystem | ext4 mounted at `/` | Root data sits inside the encrypted container |
| Boot partitions | Separate `/boot` and `/boot/efi` | These sit outside that container |

The important part was the parent-child relationship. Seeing ext4 beside the root mount didn't tell me whether the data underneath was encrypted. Tracing the volume back to its parent did.

## A second check changed the picture

The initial Secure Boot check reported that it was disabled. The storage layout still showed LUKS2. That combination made sense once I separated protection of stored data from verification of boot software.

I reviewed the firmware settings and the Secure Boot database updates offered by the system. A firmware menu selection or an available update doesn't establish what the running OS sees after a restart.

## Repeatable checks

```bash
lsblk -o NAME,TYPE,FSTYPE,MOUNTPOINTS
mokutil --sb-state
pro status
fwupdmgr get-updates
```

| Check | What I can report |
| --- | --- |
| Root volume | LUKS2-backed layout confirmed |
| Secure Boot | Initially disabled. A fresh post-reboot result is needed before recording a final state. |
| Ubuntu Pro | Activation confirmed. Individual service status is a separate check. |
| Firmware | Reviewed update information. Installation of every offered update remains unverified. |

I would retain the post-reboot results privately and publish only a summary. Device serial numbers, volume identifiers, recovery material and account details have no place in a public lab report.

[Portfolio](../README.md)
