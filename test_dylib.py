import ctypes, sys

lib = ctypes.CDLL("./libtunuk_test.dylib")
lib.scale.argtypes = [ctypes.c_double, ctypes.c_double]
lib.scale.restype = ctypes.c_double
res = lib.scale(2.5, 4.0)
assert abs(res - 10.0) < 1e-9, f"Expected 10.0, got {res}"
print(f"MACOS_ARM64_DYLIB_OK: {res}")
