#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2024 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/xiaomi/dada-miuicamera',
]

lib_camera_metadata_syms = [
    'add_camera_metadata_entry',
    'allocate_copy_camera_metadata_checked',
    'find_camera_metadata_entry',
    'free_camera_metadata',
    'get_camera_metadata_size',
    'get_camera_metadata_vendor_id',
    'get_local_camera_metadata_tag_type',
    'update_camera_metadata_entry',
]


def clear_camera_metadata_versions(fixup: blob_fixup) -> blob_fixup:
    for sym in lib_camera_metadata_syms:
        fixup = fixup.clear_symbol_version(sym)
    return fixup


blob_fixups: blob_fixups_user_type = {
    'system/lib64/libcamera_algoup_jni.xiaomi.so': clear_camera_metadata_versions(blob_fixup()
        .add_needed('libgui_shim_miuicamera.so'))
        .sig_replace('08 AD 40 F9', '08 A9 40 F9'),
    'system/lib64/libcamera_mianode_jni.xiaomi.so': clear_camera_metadata_versions(blob_fixup()
        .add_needed('libgui_shim_miuicamera.so')),
    'system/lib64/libmicampostproc_client.so': clear_camera_metadata_versions(blob_fixup()
        .remove_needed('libhidltransport.so')),
    'system/priv-app/MiuiCamera/MiuiCamera.apk': blob_fixup()
        .apktool_patch('blob-patches/MiuiCamera'),
}  # fmt: skip

module = ExtractUtilsModule(
    'dada-miuicamera',
    'xiaomi',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
