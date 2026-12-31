# Ubuntu hardening | Storage encryption and boot integrity

**Personal training lab · Ubuntu · December 2026**

## Objective

Assess encryption at rest and boot integrity as separate security controls on a dedicated Linux training system.

## Method

I examined filesystem and block-device relationships using `lsblk`, tracing the root filesystem through logical volume management to its underlying encrypted container. I also reviewed Secure Boot status, firmware update information and Ubuntu Pro activation.

| Control | Assessment method |
| --- | --- |
| Storage encryption | Trace filesystem mounts to the underlying LUKS container |
| Boot integrity | Check Secure Boot status independently of disk encryption |
| Firmware maintenance | Review available firmware updates |
| Security maintenance | Check subscription and individual security service status |

## Repeatable checks

```bash
lsblk -o NAME,TYPE,FSTYPE,MOUNTPOINTS
mokutil --sb-state
pro status
fwupdmgr get-updates
```

## Findings and lessons

The storage assessment confirmed a LUKS2-backed root filesystem. Encryption of the root volume does not establish protection of every partition or verify the boot chain.

Firmware configuration changes require post-reboot verification, and available updates should not be confused with installed updates. This case study demonstrates the assessment process rather than certifying the device's current security posture.

[Portfolio](../README.md)
