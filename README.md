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

## Clock speeds

The game is limited by the CPU, so clocks matter. The author tested with
Horizon OC at:

| | MHz |
| --- | --- |
| CPU | 1963 |
| GPU | 768 |
| Memory | 1600 |

These are the values it was tested at, not a measured minimum. Overclocking is done at your own risk, and consoles
differ in how much they tolerate; use values your own console is stable at.

## In-game menu

A settings menu is built in. Hold **A+B+X+Y+L+R** together to open it, and press **+** to close it. The buttons that
open it can be changed from the menu itself (the "menu buttons" row) or with `input_menu_combo` in `bully.toml`:
`A+B+X+Y+L+R` (default), `L+R+MINUS`, `L+R+PLUS`, `ZL+ZR+MINUS` or `LSTICK+RSTICK` (both sticks pressed; this is what
the author uses). Changes are saved to `bully.toml` next to the NRO.

It offers, among others: language, frame rate cap, handheld and docked resolution, dynamic resolution, anti-aliasing
(MSAA, SMAA), upscale filter, button layout, Joy-Con sideways options, and the menu's own colour, font and opacity.
Which rows appear depends on the build, and not every option has been tested with Bully.

**Language.** The menu's text is available in twelve languages: English, French, German, Italian, Spanish, Polish,
Russian, Portuguese, Japanese, Korean, Chinese (Simplified) and Chinese (Traditional). The language row also has
"System", which follows the console. The game's own text and subtitles use that language only if the game itself
includes it; otherwise they fall back to English. A restart may be needed for the game's text to change.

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
