<h1 align=center>Bully360Recomp</h1>

<p align=center>An unofficial port of <b>Bully: Scholarship Edition</b> (Xbox 360) to the Nintendo Switch, built on the Renut renderer.</p>

> [!IMPORTANT]
> This repository contains **no game files, no game executable and no code generated from the game**. You need your own
> legally obtained copy of the game (for example, a dump of a disc you own) to build or run anything. Pirated copies are
> not supported. This project is not affiliated with, endorsed by or connected to Rockstar Games, Take-Two Interactive
> or Nintendo.

## What it is

The Xbox 360 executable is statically recompiled to C++ with the [ReXGlue](sdk/) SDK, and the game's Direct3D calls are
translated to deko3d by the Renut renderer. This repository starts from
[renut_nx_ultimate_base](https://github.com/ChanseyIsTheBest/renut_nx_ultimate_base) and replaces the game layer (code
generation manifest, hooks, input, configuration) with Bully's.

Version 0.9.0.

## State

Tested on a Nintendo Switch OLED (Atmosphere, firmware 21.2.0):

- Boots, plays, saves and loads. Loads take under 5 seconds.
- Text and subtitles work in Spanish (`language = "Spanish"`) and the other languages the game ships with.
- Controller layout follows the Switch face-button letters.

Known issues:

- **Frame rate drops in crowded areas** (down to roughly 15 FPS with many animated characters on screen; typically
  25 to 40 FPS elsewhere). Profiling shows the main game thread is CPU-bound and the profile is flat, so there is no
  single cause to fix. Lowering MSAA, the GPU clock or the frame cap does not change it.
- Not every area has been played through.

## What you need

- A Nintendo Switch running custom firmware that can launch homebrew (`.nro` files). This project does not explain how
  to set that up.
- Your own dump of the game, in the layout described in [docs/building.md](docs/building.md).
- A Windows PC with devkitPro to build, as described in the same document.

## Building

See [docs/building.md](docs/building.md). In short: the generated sources are produced locally from your own game
executable and are ignored by git (`app/generated/`, `app/assets/`); then `tools\build_switch.bat` builds the NRO.
A couple of manual fixes to generated code are listed in [tools/generated_patches.md](tools/generated_patches.md).

## Configuration

Settings are compiled in from `app/katamari_switch_defaults.toml` and `app/katamari_switch.toml` (the file names come
from the base project). A `bully.toml` placed next to the NRO overrides them. A key that appears twice makes the whole
file invalid, and it is then ignored.

## Credits and licence

This is free software under the **GNU General Public License v3.0** (see [LICENSE](LICENSE)). If you distribute it, you
must do so under the same licence and provide the source.

It stands on the work of others:

- [ChanseyIsTheBest](https://github.com/ChanseyIsTheBest): `renut_nx_ultimate_base` and `katamari-nx`, and the Switch
  ports whose fixes it collects.
- [masterspike52](https://github.com/masterspike52): [reNut](https://github.com/masterspike52/reNut), the Direct3D-level
  renderer this is based on.
- The ReXGlue SDK and its authors, and the third-party libraries under `sdk/thirdparty` and `app/thirdparty`, each under
  its own licence.

See [docs/ultimate-fixes.md](docs/ultimate-fixes.md) for the per-port sources of the shared fixes.
