# VaniCho Kernel — Samsung Galaxy J6+ (SM-J610F)

**CREDIT to:** [J415-dev/android_kernel_samsung_msm8917](https://github.com/J415-dev/android_kernel_samsung_msm8917) (`lineage-17.1` branch) — original Samsung MSM8917 Linux 3.18 kernel source.  
**Root solution:** [Baka-SU/BakaSU](https://github.com/Baka-SU/BakaSU) (integrated as `KernelSU` submodule using Manual Hook).

## Target Device
- **Model:** Samsung Galaxy J6+ (`SM-J610F` / `j6primelte`, `XID`)
- **Platform:** Qualcomm `MSM8917` (`armv7l`, 32-bit `ARCH=arm`)
- **Stock Firmware Tested:** Android 10 (`QP1A.190711.020.J610FXXS8CVK1`)
- **Kernel Version:** `3.18.124-19470558` (bumped from `3.18.120` to match stock vermagic)
- **Toolchain:** GCC 4.9 (`arm-linux-androideabi-4.9-lineage-18.1`)

## Changes Over Upstream (`origin/lineage-17.1`)
- **Stock Android 10 compatibility:**
  - Restored `CONFIG_ANDROID_BINDER_IPC_32BIT` default to `y` in `drivers/staging/android/Kconfig` (reverted commit `a064e7cc725b` Kconfig change so Android 10 userspace binder ABI matches stock)
  - Added stock Android 10 defconfig at `arch/arm/configs/j610f_stock_defconfig`
  - Bumped `SUBLEVEL` from `120` to `124` in `Makefile`
  - Built with `CONFIG_SEC_DEBUG_GAF_V5=y` and disabled `CONFIG_TIMA`, `CONFIG_TIMA_LKMAUTH`, `CONFIG_TIMA_UEVENT`
- **BakaSU integration (`KernelSU` submodule, Manual Hook mode):**
  - Enabled via `CONFIG_KSU=y`, `CONFIG_KSU_MANUAL_HOOK=y` with auto LSM/input hooks (`AUTO_SETUID_HOOK`, `AUTO_INITRC_HOOK`, `AUTO_INPUT_HOOK`)
  - Added manual hooks in `fs/exec.c`, `fs/open.c`, `fs/stat.c`, and `kernel/reboot.c`
  - Symlinked `drivers/kernelsu -> ../KernelSU/kernel` and wired into `drivers/Kconfig` and `drivers/Makefile`
  - Note: SUSFS is **not** supported on 32-bit ARM Linux 3.18 (`CONFIG_KSU_SUSFS` requires `64BIT && THREAD_INFO_IN_TASK`)
- **Build fixes:**
  - Ported `scripts/gcc-wrapper.py` from Python 2 to Python 3 and skipped warning-as-error for `drivers/kernelsu/`
  - Fixed relative include paths in `include/trace/events/msm_cam.h`, `drivers/platform/msm/ipa/ipa_v2/ipa_trace.h`, `drivers/net/ethernet/msm/rndis_ipa_trace.h`, `drivers/media/platform/msm/camera_v2/sensor/msm_sensor.h`, `drivers/video/msm/msm_dba/msm_dba.c`, `drivers/usb/gadget/function/f_midi.c`, `drivers/usb/gadget/function/f_gsi.c`, and `drivers/usb/gadget/function/f_rndis.c`

## Clone & Build
```bash
git clone --recursive https://github.com/LoggingNewMemory/VaniCho-Kernel-SM-J610F.git
cd VaniCho-Kernel-SM-J610F
```
Using `arm-linux-androideabi-4.9`:
```bash
cp arch/arm/configs/j610f_stock_defconfig .config
# Set CONFIG_LOCALVERSION="-19470558", disable CONFIG_LOCALVERSION_AUTO, disable TIMA*, enable CONFIG_SEC_DEBUG_GAF_V5=y and CONFIG_KSU* (MANUAL_HOOK)
make ARCH=arm CROSS_COMPILE=arm-linux-androideabi- olddefconfig
make -j$(nproc) ARCH=arm CROSS_COMPILE=arm-linux-androideabi-
```
> **Note:** When repacking stock `boot.img`, preserve `second_addr` (`0x80f00000`), append `SEANDROIDENFORCE`, and use the **stock appended DTBs** with your built `arch/arm/boot/zImage`.

## Support Me
- [SociaBuzz (Global)](https://sociabuzz.com/kanagawa_yamada/tribe)
- [QRIS (Local/ID)](https://github.com/user-attachments/assets/52d65172-16c5-4408-a8be-b2afd955676f)
- [PayPal](https://www.paypal.me/KanagawaYamada)
