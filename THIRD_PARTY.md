# Other people's software in this project

The licence texts are in the download's `licenses` folder, `python`, and `app/native_port/toolchain/share/licenses`.

## Used by the port

| Software | Licence | How it is used |
|---|---|---|
| Eden, shader recompiler (commit e6bedeeef993) | GPL-3.0-or-later | `shadertool.exe` is built from it. Two files were changed in December 2026: `emit_spirv_floating_point.cpp` and `texture_pass.cpp`. Source: `app/native_port/third_party/eden` and `app/native_port/shadertool` |
| sirit (commit b870b0629982) | BSD-3-Clause | part of `shadertool.exe`; source in `app/native_port/third_party/sirit` |
| fmt, Boost, SPIR-V Headers | MIT, BSL-1.0, MIT | part of `shadertool.exe` |
| SDL 3.4.22 | zlib | windows, controllers and sound output; built from the official source release with libusb enabled |
| libusb 1.0.30 | LGPL-2.1-or-later | separate DLL, for Switch 2 controllers |
| libvpx | BSD-3-Clause | movies and online video |
| Opus | BSD-3-Clause | sound |
| zlib | zlib | decompression |
| Vulkan Headers and Loader | Apache-2.0 / MIT | graphics |
| NVIDIA DLSS Super Resolution (DLSS SDK) | NVIDIA RTX SDKs License: **not open source** | `nvngx_dlss.dll`, unmodified and signed by NVIDIA; NVIDIA's NGX library is also inside `aoc_dlss.dll` (our part: `app/native_port/dlss_bridge`). Used only on NVIDIA RTX cards |
| AMD FidelityFX FSR 1 and CAS | MIT | output filters, `runtime/shaders/easu.frag`, `rcas.frag` and `cas.frag` |

Copyright notices: FSR 1 and CAS (c) Advanced Micro Devices, Inc.; libvpx (c) The WebM project authors; Opus (c) Xiph.Org,
Skype Limited, Octasic, Jean-Marc Valin and others; SDL (c) Sam Lantinga; libusb (c) its contributors.

This software uses NVIDIA DLSS (NVIDIA RTX™). © NVIDIA Corporation. NVIDIA, GeForce RTX and NVIDIA RTX are trademarks or registered
trademarks of NVIDIA Corporation. NVIDIA is not involved in this project and does not endorse it. Their terms apply to you too:
`licenses/NVIDIA-RTX-SDKs-LICENSE.txt`. The third-party notices for the DLSS file are in
`licenses/NVIDIA-DLSS-third-party-notices.txt`. Our GPL licence has an exception for DLSS: `LICENSE-DLSS-EXCEPTION.md`.

`AoC.Join.exe` (the program for people who only join) uses SDL, libusb, libvpx and Opus from the list above; Help > About and Licences
shows their texts. Its source is `app/native_port/join_app` and `app/native_port/runtime`.

Not included, and only downloaded when a host presses **Connect through Cloudflare**: cloudflared (Apache-2.0), from Cloudflare's own release
page. Cloudflare's terms apply to that connection. This project has no tie to Cloudflare.

## Bundled tools the builder runs

| Software | Licence |
|---|---|
| GCC 15.2.0, GNU Binutils 2.45.1 | GPL-3.0-or-later (GCC's runtime parts with the GCC Runtime Library Exception) |
| MinGW-w64 13 | its own permissive licences |
| GMP 6.3.0, MPFR 4.2.2, MPC 1.3.1 | LGPL-3.0-or-later |
| ISL 0.27, zstd 1.5.7, ninja 1.13.2 | MIT, BSD-3-Clause, Apache-2.0 |
| libiconv 1.18, gettext runtime 0.26 | LGPL-2.1-or-later |
| Python 3.12 | PSF License |
| capstone 5.0.9, pycryptodome, lz4 | BSD-3-Clause, BSD-2-Clause / public domain, BSD-3-Clause |

## Where the source is

- The port and Eden's shader recompiler: inside the download, as listed above.
- GCC, Binutils, GMP, MPFR, MPC, libiconv, gettext and the other compiler packages are unmodified MSYS2 packages. Their
  exact versions are in `licenses/TOOLCHAIN_VERSIONS.txt`, and their source packages are at
  https://repo.msys2.org/mingw/sources/ (named `mingw-w64-<name>-<version>.src.tar.zst`).
- libusb: https://github.com/libusb/libusb/releases/tag/v1.0.30

If a source package is no longer available there, open an issue and we will provide it.

## Not included

Any emulator, and anything from the game.
