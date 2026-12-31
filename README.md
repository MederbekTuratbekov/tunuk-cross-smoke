<!-- SPDX-License-Identifier: Apache-2.0 -->
# Tunuk Cross-Platform Live CI (`tunuk-cross-smoke`)

Public pre-compiled cross-platform verification repository for **Tunuk v3.38.71** across all four native GitHub-hosted runner platforms:

- **Windows x64** (`windows-latest`):
  - `win-x64/cross_probe_win.exe` вЂ” 16-arg ABI, structs, enums/match, fixed-point `dec`, contracts, unsafe arena, Ed25519 sign/verify/tamper, 2-bit MDR weights (`modules.ai.tensor_mdr`), DLPack tensor inspection (`std.dlpack`), OS epoch time (`std.sys_pal`), PQC CNG probe
  - `win-x64/smoke_win.exe` вЂ” standalone float smoke executable
  - `win-x64/tunuk_win.dll` вЂ” PE32+ shared library (`scale`, `mix_sum4` verified via `ctypes.CDLL`)
- **Linux x64** (`ubuntu-24.04` / OpenSSL 3.0.13 + Pure-Tunuk FIPS 204 ML-DSA-65):
  - `linux-x64/cross_probe_x64` вЂ” ELF64 runtime + MDR + DLPack + Universal Pure-Tunuk ML-DSA-65 (`pqc_mldsa65=1 pqc_pers=1`) + Zstd dict / WebP anim / WOFF2 v0 / PBKDF2 / X.509 PEM / Phase 9 + Vulkan/Wayland WSI
  - `linux-x64/libtunuk_x64.so` вЂ” ELF64 shared library (`scale`, `mix_sum4`)
- **Linux ARM64** (`ubuntu-24.04-arm`):
  - `linux-arm64/cross_probe_arm64` вЂ” native AArch64 ELF64 runtime + MDR + DLPack + `clock_gettime` epoch probe
  - `linux-arm64/libtunuk_arm64.so` вЂ” AArch64 ELF64 shared library (`scale`, `mix_sum4`)
- **macOS Apple Silicon** (`macos-latest`):
  - `macos-arm64/cross_probe_macos` вЂ” signed ARM64 Mach-O runtime + MDR + DLPack + `libSystem.B.dylib!gettimeofday` epoch probe (`codesign --verify`)
  - `macos-arm64/extern_mac_probe` вЂ” signed ARM64 Mach-O dynamic `extern "C"` call into `/usr/lib/libSystem.B.dylib!strlen`
  - `macos-arm64/libtunuk_macos.dylib` вЂ” signed ARM64 Mach-O `.dylib` (`scale`, `mix_sum4`)

Zero compiler, studio, standard library, test-suite, or signing-key sources are present in this repository.