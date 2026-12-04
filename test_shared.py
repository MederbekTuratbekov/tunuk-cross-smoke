# SPDX-License-Identifier: Apache-2.0
import ctypes
import os
import platform
import sys

if len(sys.argv) < 2:
    print("Usage: python3 test_shared.py <path-to-shared-lib>", file=sys.stderr)
    sys.exit(2)

lib_path = os.path.abspath(sys.argv[1])
lib = ctypes.CDLL(lib_path)

lib.scale.argtypes = [ctypes.c_double, ctypes.c_double]
lib.scale.restype = ctypes.c_double
res_f = lib.scale(2.5, 4.0)
assert abs(res_f - 10.0) < 1e-9, f"Expected 10.0, got {res_f}"

lib.mix_sum4.argtypes = [ctypes.c_int64, ctypes.c_int64, ctypes.c_int64, ctypes.c_int64]
lib.mix_sum4.restype = ctypes.c_int64
res_i = lib.mix_sum4(10, 20, 3, 7)
assert res_i == 131, f"Expected 131, got {res_i}"

print(f"SMOKE_OK: {platform.system().lower()}-{platform.machine().lower()} {os.path.basename(lib_path)} scale={res_f} mix_sum4={res_i}")