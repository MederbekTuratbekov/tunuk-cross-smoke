# Tunuk Cross-Platform Smoke CI

Public binary ABI and runtime smoke-test repository for the Tunuk compiler across:

- **Windows x64** (`windows-latest`) — `win-x64/smoke_win.exe` (`--target windows-x64`)
- **Linux x64** (`ubuntu-24.04`) — `linux-x64/libtunuk_x64.so` (`--target linux-x64 --shared`)
- **Linux ARM64** (`ubuntu-24.04-arm`) — `linux-arm64/libtunuk_arm64.so` (`--target arm64 --shared`)
- **macOS Apple Silicon** (`macos-latest`) — `macos-arm64/libtunuk_macos.dylib` (`--target macos-arm64 --shared`)

Each shared library exports the C ABI symbol `scale(double a, double b) -> double`, verified on live hardware runners via `ctypes.CDLL` in `test_shared.py` (`scale(2.5, 4.0) == 10.0`).

This repository contains only minimal compiled smoke artifacts and CI harnesses—zero compiler, studio, standard library, or private module sources.
