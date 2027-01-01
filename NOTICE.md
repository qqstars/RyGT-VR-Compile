# Notice

This repository builds a modified, unofficial version of [RyGT](https://github.com/RyGT-Team/RyGT),
Copyright RyGT Team and contributors (the renderer also shadPS4 Emulator Project and contributors).
It is not affiliated with or endorsed by them.

The patches and scripts here are distributed under the GNU General Public License, version 2
(see [LICENSE](LICENSE)). Source files keep the licence in their own headers (some are
GPL-2.0-or-later). They come with no warranty.

## Changes

| Patch | Changes | Date |
|---|---|---|
| `patches/renderer/gt7-chinese-prx.patch` | Traditional and Simplified Chinese in GT7's US edition (renderer) | 2026-12-31 |
| `patches/renderer/gt7-vr-aa-level.patch` | VR edge smoothing levels, `SHADGT_VR_AA_LEVEL` | 2026-12-31 |
| `patches/renderer/gt7-quad-view-fov-fix.patch.disabled` | Quad view FOV fix (not applied) | 2026-12-31 |
| `patches/gt7-chinese.patch` | Chinese languages in the launcher's GT7 setup | 2026-12-31 |
| `patches/gt7-171-modified-eboot.patch` | GT7 1.71 setup with a modified executable (launcher) | 2026-12-31 |

The patches were written with AI assistance (Claude).

## Source code

Each release carries the binaries together with the source they were built from
(`RyGT-VR-source-<version>.tar.gz`): RyGT with the patches applied, its submodules, the build
scripts and the OpenXR SDK. In the archive, `r/` is RyGT, `openxr/` the OpenXR SDK, and
`l/` (patched launcher builds only) holds the launcher files to lay over `r/`.

## Third party

The renderer links the Khronos OpenXR loader (Apache-2.0 OR MIT), used here under the MIT licence.
Other libraries keep their own licences, found with their sources in the source archive.
