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
res = lib.scale(2.5, 4.0)
assert abs(res - 10.0) < 1e-9, f"Expected 10.0, got {res}"
print(f"SMOKE_OK: {platform.system().lower()}-{platform.machine().lower()} {os.path.basename(lib_path)} scale={res}")
