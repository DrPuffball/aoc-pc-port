# Changelog

## 0.1.2 (early test version)

- The port updates itself: it asks GitHub at start for a newer port and a newer Age of Calamity world for Archipelago, and
  installs them when you say yes. No new builder download, and your game files are not needed again. Help > Check for
  Updates asks at any time; Help > Check for Updates at Start turns the question at start off
- The port says which Archipelago game mod it was built with, so the client can tell you when the two don't match (from the next
  Age of Calamity world on)
- A build that fails half way leaves the old port playable
- The builder's progress bar follows the whole build and names the part it is at
- Building again skips translating the game's code when nothing in it changed

Coming from 0.1.0 or 0.1.1, run this builder once with the same files and the same install folder.

## 0.1.1 (early test version)

- NVIDIA DLSS is included: Graphics > NVIDIA DLSS, from DLAA to Ultra Performance, changed while playing. The menu only shows on
  PCs that can run it (GeForce RTX cards)
- Help > About names NVIDIA DLSS and AMD FSR; NVIDIA's licence and notices are in the `licenses` folder

## 0.1.0 (early test version)

First public version of the builder.

- Builds the port from your own base game, update 1.4.1 and optional DLC
- Resolution up to 5120x2880, 30 to 240 FPS at normal game speed, changed while playing
- Keyboard and mouse with mouse camera and aiming; Switch, Switch 2, Xbox and PlayStation controllers
- Two players in split screen; three and four players and online play as experimental features
- Archipelago support (Age of Calamity world 0.9.104)

Tested on one PC only. See "Known problems" in README.md.
