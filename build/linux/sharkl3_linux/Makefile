include ../config/preconfig.mk
include ../config/window_system.mk

PVR_SYSTEM := rgx_sprd
RGX_BVNC := 22.86.104.218

PVRSRV_NEED_PVR_DPF := 1
PVRSRV_NEED_PVR_ASSERT := 1
PVR_SERVICES_DEBUG := 1

KERNEL_COMPONENTS := srvkm

HWR_DEFAULT_ENABLED := 0

include ../config/core.mk
# Do not include ../common/lws.mk. It turns on SUPPORT_BUFFER_SYNC, which is
# part of the build option word (0x810 instead of 0x10). The Android libraries
# of the phone were built without it and PVRSRVConnectKM() refuses a mismatch.
include ../common/3rdparty.mk
