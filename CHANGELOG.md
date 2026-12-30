# Changelog

## 0.1.5 (early test version)

- Mods work together better. Several mods that bring an archive of their own no longer push each other out, and when two mods change the same
  file, the port combines them where it can: different pictures of one texture file, different rows or texts of one table, different objects of
  one list. Only where both change the very same piece does the higher mod in the list win
- Mods made for an older version of the game no longer bring back old versions of files they never meant to change
- The extra memory the port gives the game is now always on, so its switch is gone from the Game menu. A PC that is short of memory gets the
  normal amount by itself
- Archipelago missions with very many kinds of enemies and allies no longer freeze at the end of the loading screen: the game's memory for
  textures is 1 GB bigger than on the console
- About 2 GB less video memory used at the same picture quality
- Mod archives with leftovers of other systems in them (`__MACOSX`, `.DS_Store`) are added cleanly

## 0.1.4 (early test version)

- New start window: all your saves in one list with when each was last played. Pick one, rename it, import one, start a new one or remove one
  (a removed save is kept in `saves\backups`). **Play Vanilla** starts the normal game; **Play Archipelago** opens the fields for a
  multiworld game. Archipelago runs stand in the same list and remember their server and slot
- **Mods**: the start window has a Mods list. Add a .zip or a folder, tick what you want, put mods in order. Mods made for the Switch game work
  too: replaced files as they are, patches of the program are translated on your PC. Mods that change the same archive no longer undo each other.
  Mods can bring a program part of their own, which runs only after you allow it. For making mods: `MODDING.md`
- An existing save, for example from an emulator, can be brought into an Archipelago run
- File > Choose Another Save goes back to that window. Closing the window no longer starts the game
- Split screen and online: the camera is as far away and sees as much as in single player, for all four players. It was closer before
- Online: the picture adapts to the host's connection, from 1280x720 up to 2560x1440. On a slow connection it no longer crawls at the start
- Players 3 and 4: special attacks work and stay on their own part of the screen, Zelda's slate attack included
- Changing the resolution or DLSS while the game is paused no longer turns the picture behind the menu black
- Online: a player can leave and come back in the middle of a battle. Their hero is free as soon as they are gone (the computer plays it,
  anybody can change to it), and whoever joins gets their old hero, or another one nobody is playing. Before, the battle paused and the
  picture fell apart
- Online: aiming with Link's bow keeps its sight together in the middle of the picture. It jumped up and down and came apart before
- Online: hearts, the map, the KO counter and button hints no longer jump to another place for a moment
- Online: every PC gets its own sound. You hear the fight around your own hero, not the other player's far away. Music, dialogue and
  announcements stay the same for everybody
- Online: the picture frame of Zelda's special attack with the Sheikah Slate fits the screen of the player who joined
- Online: names of picked-up items, the boss bar and the "Captured!" note stay in their places

## 0.1.3 (early test version)

- Online play needs one invite code instead of an address: the host presses Copy Code, friends paste it and press Join
- The host's window opens the way in at the router by itself where the router allows it, and says plainly whether friends
  elsewhere can reach you. Where it can't work (shared addresses, mobile internet), one button connects the room through
  Cloudflare's free service: no account for anyone, and nothing is downloaded or used before the host presses it
- Game > Save Join Program for a Friend: saves that small program (below) where you want it, ready to send
- New small program for friends who only join: `AoC.Join.exe`. One file, no game files, nothing to build, and it keeps
  itself up to date
- People who join have their own menu: a controller for each player at their PC, keyboard and mouse with keys to change,
  mouse camera, volume, full screen
- With online players connected, multiplayer mode goes on by itself on the battle preparation screen
- Fixed online: both halves on one screen and stretched pictures around the pause menu and during bright attacks
- Fixed in multiplayer: map, markers and arrows in the wrong place when the small map was zoomed in
- The mouse camera works for people who join
- Everyone in an online game needs 0.1.3 or newer
- Controls > Calibrate Motion Controls (Gyro): lay the controllers on a table, and the port measures and removes their drift. Also in the
  join window
- New default keys for keyboard and mouse (see the setup guide). Keys you changed yourself stay
- The mouse wheel also works as D-pad up and down in menus and on the map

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
