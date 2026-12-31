# Checking disk encryption on Ubuntu

**Personal lab · Linux · LUKS2 and Secure Boot · December 2026**

I wanted to check whether the data on my Ubuntu laptop’s root filesystem was encrypted at rest. The first thing I saw alongside the root mount was `ext4`. That told me which filesystem Ubuntu was using, but the answer about encryption was further down the storage stack.

## Tracing the root volume

I used `lsblk -f` to follow the root mount back through the devices that hold its data.

| Layer | What I found |
| --- | --- |
| Root filesystem | An `ext4` filesystem mounted at `/` |
| Logical volume | The root filesystem sat on a logical volume managed by LVM |
| Underlying storage | The logical volume was backed by a LUKS2 encrypted container |

**The root filesystem was encrypted at rest.** Tracing the mount to its parent mattered because a LUKS entry elsewhere in the output could have belonged to a different volume.

## Checking the boot process separately

Disk encryption protects stored data. Secure Boot checks the software loaded during startup. I checked Secure Boot separately and reviewed firmware updates and Ubuntu Pro services.

```bash
lsblk -f
mokutil --sb-state
fwupdmgr get-updates
pro status
```

[Back to the portfolio](../README.md) · [Wireless packet analysis on Linux](./wireless-capture-review.md)
