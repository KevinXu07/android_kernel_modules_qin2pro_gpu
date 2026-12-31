# GPU module for the Qin 2 Pro

`pvrsrvkm.ko` for the PowerVR Rogue GE8322 (BVNC 22.86.104.218) in the DuoQin Qin
2 Pro (Unisoc SC9863A / SharkL3) and its 4.14 kernel, `android_kernel_qin_qin2pro`
branch `lineage-24.0`. The original text about the driver is in `README`.

- Based on https://github.com/TexasInstruments/ti-img-rogue-driver, branch
  `linuxws/thud/k4.19/1.10.5187610`. The Android libraries of the phone need
  exactly this version, DDK 1.10 build 5187610.
- `services/system/rgx_sprd` is from
  https://github.com/jingpad-bsp/bsp_module_gpu, branch `W21.24.3`.
- The commits after `976f734` are the changes for this phone.

## Build

```sh
LOS=<LineageOS 24 tree> qin2pro/build.sh \
    $LOS/kernel/sprd/qin2pro \
    $LOS/out/target/product/qin2pro/obj/KERNEL_OBJ <work dir>
```

Build the kernel first (`m kernel`), and repeat this after every kernel change
that alters symbol versions: the kernel rejects modules that do not match. Check
with `tools/check_module_crc.py` of the device tree, `android_device_qin_qin2pro`.
The modules in `android_vendor_qin_qin2pro` were built this way. They do not load
on the kernel of the `lineage-19.1` branches, which is built with GCC 4.9.

Then compare with a module that works. Symbol versions do not show a missing
device name or parameter:

```sh
qin2pro/compare_modules.py <old pvrsrvkm.ko> <new pvrsrvkm.ko>
qin2pro/bvnc_tables.py <old pvrsrvkm.ko> <new pvrsrvkm.ko>
```

- The build option word must be `0x10`. Do not include `lws.mk` in
  `build/linux/sharkl3_linux/Makefile`: it changes the word to `0x810`, and the
  libraries refuse to connect.
- The tables in `hwdefs/km` must stay in ascending order. The driver uses a binary
  search and otherwise reports the GPU as unsupported.

## License

Dual MIT/GPLv2, see `MIT-COPYING` and `GPL-COPYING`.
