# Age of Calamity PC Port - Builder (early test version)

An app for Windows that turns **your own copy** of Hyrule Warriors: Age of Calamity (version 1.4.1) into a native PC
program: no emulator, any resolution up to 4K, up to 240 FPS.

**This project contains no game files, no keys and no copyrighted material from the game.** You supply the game
files and your keys. The app reads them on your PC, builds the port on your PC, and sends nothing anywhere. We can't
help with getting game files or keys; please don't ask for them or share them here. Don't share what the app builds
either: it contains code made from your copy of the game.

This is a fan project. It is not made, endorsed or supported by Nintendo or Koei Tecmo.

## Early test version: what that means

Nearly all testing was done on **one PC** (Windows 11, NVIDIA RTX 4060 Ti, 32 GB of memory). Other PCs, AMD and Intel
graphics cards included, are untested. Expect bugs, back up saves you care about, and please report what you find.

## What you need

- Windows 10 or 11, 64-bit
- A graphics card with Vulkan 1.3 (NVIDIA GTX 900 series, AMD RX 400 series, or newer) and a current driver
- About 30 GB of free space. 32 GB of memory was used for testing; less is untested.
- Your own files: the base game (NSP), update 1.4.1 (NSP), your keys file, and optionally the DLC (NSP). XCI and NSZ files are not supported.

## Quick start

1. Download `AoC.PC.Port.Builder.zip` from this project's Releases page and unzip the whole folder.
2. Start `AoC PC Port Builder.exe`, choose your files and press **Build**. The first build took about 25 minutes on
   the test PC.
3. Start the game from the desktop shortcut "Hyrule Warriors AoC (PC port)".

The full steps are in [SETUP_GUIDE.md](SETUP_GUIDE.md). If something goes wrong, see
[TROUBLESHOOTING.md](TROUBLESHOOTING.md).

## What works

| Feature | State |
|---|---|
| Story missions, world map, menus, cutscenes, movies, sound | Working in the battles tested; not every mission has been played |
| Resolution from 1280x720 to 5120x2880, changed while playing | Working; 3840x2160 is the highest one tested |
| 30 to 240 FPS at normal game speed | Working; story cutscenes and movies stay at 30 as in the original |
| Keyboard and mouse, with mouse camera and mouse aiming | Working |
| Controllers: Switch, Switch 2, Xbox, PlayStation, with gyro where the controller has it | Switch Pro and Switch 2 tested; the others should work |
| DLC | Working; without DLC the app builds the game without it |
| Two players on one PC | Working |
| Three and four players on one PC | **Experimental**: tested with pretend controllers only |
| Online play for two to four | **Experimental**: played for the first time between two homes over the internet on 2026-12-28, two players, with an Archipelago game running on the host. Playable, with picture faults (see below) and an address that not every home can offer (see [Troubleshooting](TROUBLESHOOTING.md#online)). Three and four players online: tested on one PC only |
| [Archipelago](https://archipelago.gg) randomizer | Working in the battles tested, with the [Age of Calamity world](https://github.com/DrPuffball/aoc-archipelago) |
| NVIDIA DLSS | Included, for GeForce RTX cards (Graphics > NVIDIA DLSS, off at first). Hidden on PCs that can't run it. Not used in split screen |
| Updates from inside the port, for the port and the Archipelago world | New in 0.1.2 ([how it works](SETUP_GUIDE.md#8-updates)) |
| Ultrawide screens | Not supported yet; the picture is 16:9 |

Measured on the test PC in five battles, one player: 3840x2160 at 60 FPS (59.8-59.9 on average), and 1920x1080 with a
120 FPS target at 116-120 on average, with dips to about 105 in the biggest crowds.

## Known problems

- Four players is heavy: about 25-45 FPS on the test PC.
- The Sheikah Tower camera can go wrong at high frame rates: in one new game it spun around the tower and rose far above
  it before the map opened. The game went on normally afterwards.
- A lake looked black instead of blue in one battle with DLSS on. The cause is not known yet.
- Online, for the player who joins: the picture can stretch or show both players' halves for a moment, mostly between
  cutscenes and play and during strong attacks; hearts, hints and map arrows can jump to the wrong place; another hero's
  portrait can stay dark; the camera feels closer than in single player; the picture is 1280x720.
- Online, for the player who joins: the mouse can't turn the camera yet, and the window has no menu for the controls.
- Windows may warn about an unknown publisher, because the app is not signed.

## Documents

- [SETUP_GUIDE.md](SETUP_GUIDE.md): building, first start, settings, controls, multiplayer, Archipelago, updates
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md): common problems and how to report one
- [REVERSE_ENGINEERING.md](REVERSE_ENGINEERING.md): how the port works and what is known about the game's code
- [CHANGELOG.md](CHANGELOG.md): what changed in each version
- [THIRD_PARTY.md](THIRD_PARTY.md): other people's software used here, with licences and where its source is

## Source code and licence

The port's full source is inside the download, in `app/native_port`: the recompiler, the runtime, the renderer and
the builder. It is licensed under the GNU General Public License, version 3 or later ([LICENSE](LICENSE)), with an
exception for NVIDIA DLSS ([LICENSE-DLSS-EXCEPTION.md](LICENSE-DLSS-EXCEPTION.md)). That licence
covers this project's own work, not the game: Hyrule Warriors: Age of Calamity belongs to its owners.
