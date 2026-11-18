/*
 * Copyright (C) 2023 The LineageOS Project
 *
 * SPDX-License-Identifier: Apache-2.0
 */

#include <stdbool.h>
#include <stdint.h>

void _ZN7android18BnProducerListener16onBufferDetachedEi() {
    return;
}

/*
 * HyperOS 4 (Android 17) extends android::lockImageFromBuffer(sp<GraphicBuffer>,
 * uint32_t, const Rect&, int, CpuConsumer::LockedBuffer*) with a trailing bool.
 * sp<> is non-trivially copyable, so it is passed by reference to a caller-owned
 * temporary on arm64 and the leading arguments line up with the AOSP variant.
 */
int _ZN7android19lockImageFromBufferENS_2spINS_13GraphicBufferEEEjRKNS_4RectEiPNS_11CpuConsumer12LockedBufferE(
        void* buffer, uint32_t usage, const void* rect, int fence_fd, void* out);

int _ZN7android19lockImageFromBufferENS_2spINS_13GraphicBufferEEEjRKNS_4RectEiPNS_11CpuConsumer12LockedBufferEb(
        void* buffer, uint32_t usage, const void* rect, int fence_fd, void* out, bool unused) {
    (void)unused;
    return _ZN7android19lockImageFromBufferENS_2spINS_13GraphicBufferEEEjRKNS_4RectEiPNS_11CpuConsumer12LockedBufferE(
            buffer, usage, rect, fence_fd, out);
}
