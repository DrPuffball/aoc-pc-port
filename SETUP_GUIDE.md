# Setup guide

## 1. What you need

- Windows 10 or 11, 64-bit, and a graphics card with Vulkan 1.3 and a current driver
- About 30 GB of free space
- Your own copy of the game, as files:
  - the base game (one NSP file)
  - update **1.4.1** (one NSP file; no other version works)
  - your keys file for that game (`prod.keys`)
  - optional: the DLC (Pulse of the Ancients, Guardian of Remembrance) and the bonuses (Digital Preorder Bonus, Expansion
    Pass Purchase Bonus), one NSP file each, all or only some

Nothing is provided or linked here, and this guide can't tell you how to get these files.

## 2. Build the port

1. Unzip the whole `AoC PC Port Builder` folder. Don't start the app from inside the zip.
2. Start `AoC PC Port Builder.exe`. Windows may say the publisher is unknown, because the app is not signed.
3. Press **Find my files in a folder...** and pick the folder your files are in. The app recognises the base game, the
   update, the DLC and your keys file by their contents and fills in the list. It looks only in that folder and the
   folders inside it. If your keys file is somewhere else, choose it yourself and the search finishes.
   You can also pick each file with its **Choose...** button. Each DLC and bonus has its own row; leave the
   ones you don't have empty. **Clear** empties a row. Then choose the folder where the port should go.
4. Press **Build**. The app checks your files first and says in plain words if one is wrong. Then it extracts the game
   data, rebuilds the game's code for your processor and prepares the shaders for your graphics card.
5. Wait for "Done". On the test PC a first build took about 25 minutes. The PC is busy meanwhile.

The app makes a desktop shortcut, "Hyrule Warriors AoC (PC port)". Your settings and saves are in the `port` folder
inside the install folder.

**No DLC?** Leave those rows empty. The game is built without it. To add DLC later, choose the files and build again.

**Updates:** the port updates itself, see [section 8](#8-updates). From version 0.1.0 or 0.1.1, run the newest builder once
with the same files and the same install folder. Your saves and settings stay.

**Moving to another PC or graphics card:** build again there. The port is made for the PC it was built on.

## 3. First start

The start window lists your saves with when each was last played. Pick one and press **Play Vanilla** for the normal game.

- **New** adds an empty save, **Import** copies an existing Age of Calamity save (the file named `svdt`) into the list.
- **Rename** (or F2) gives the save a name of your own. **Remove** takes it off the list; the file is kept in `saves\backups`.
- **Play Archipelago** is for multiworld randomizer games, see [section 7](#7-archipelago). You can ignore it otherwise.

To change to another save later, use **File > Choose Another Save**. **File > Show Start Window at Launch** turns the window off;
the game then starts with the vanilla save you played last.

**Mods...** in the start window adds mods and turns them on and off, see [MODDING.md](MODDING.md#for-players).

Good settings to begin with, in the **Graphics** menu:

| Your goal | Preset |
|---|---|
| Like the console | Switch |
| Smooth on most PCs | Balanced (60 FPS, 1080p) |
| Sharper | High (60 FPS, 1440p) |
| Fast graphics card and screen | Ultra (120 FPS, 1440p) |

The presets also set two things the Switch could not afford. You can set them one by one as well:

- **Render Distance**: how far away grass, bushes and small rocks are drawn, 1 to 8 times as far as on the Switch. Changes at once.
- **Shadow Quality**: finer sun shadows, 2 or 4 times.

**Battle Picture Shape > Fill the Window** lets battles fill a window or screen of any shape and show more of the battlefield. The map, menus and
cutscenes stay 16:9. In split screen every player gets the same share. Online games stay 16:9 for everyone.
**Battle Display Position** says where the hearts, small map and objective go then: to the window's edges, or in their standard 16:9 places. Button prompts
always stay near the middle.

If it doesn't run smoothly, lower **Resolution** first, then **Frame Rate**. Both change while you play.
Only **Graphics Card** needs the game to be started again; it asks first.

## 4. Controls

| Action | Keyboard and mouse |
|---|---|
| Move | W A S D |
| A / B | C or mouse button 4 / Space |
| X (strong attack) | I or right mouse button |
| Y (attack) | U or left mouse button |
| L / R | Q / E |
| ZL / ZR | Left Shift / R |
| Left / right stick click | Z / F or middle mouse button |
| Plus / Minus | 2 / 1 |
| D-pad up / down | Mouse wheel up / down |
| D-pad left / right | 3 / 4 |
| Camera and aiming | Mouse (click in the window during a battle) |
| Free the mouse | Ctrl+M or Esc |

In menus a mouse click is A and a right click is B. Change the keys in **Controls > Configure Keyboard and Mouse**.

Other keys: F7 changes the frame rate, F11 full screen, F12 takes a screenshot.

Controllers work when you plug them in or pair them. Buttons follow the Switch's positions; for Xbox and PlayStation
controllers you can switch to the printed letters in **Controls > Face Buttons**.

If aiming with the gyro drifts by itself, use **Controls > Calibrate Motion Controls (Gyro)**: lay the controllers flat on a
table, press OK and leave them alone for 3 seconds. The port remembers the result for each controller.

## 5. Two to four players on one PC

Two players use the game's own split screen: start it as in the original game. The keyboard and mouse are always
player 1. Every player has one controller; choose who has which in **Controls > Player 1-4 Controller**. To play with controllers
only, switch off **Controls > Play with Keyboard and Mouse**.

Three and four players are experimental, with a quarter of the screen each. In missions with fewer heroes, other
heroes you have unlocked join in.

## 6. Online play (experimental)

One PC runs the game (the host). The others get its picture and sound and send their controls. Nobody needs an account.

**Host:** Game > Host Online Game. Pick a room name, a password and how many players sit at your PC. Press **Copy Code** and
send the code to your friends.

**Join, with the small program:** download `AoC.Join.exe` from the Releases page and start it. Paste the code, press **Join**.
The host can also save it with **Game > Save Join Program for a Friend...** and send it: it is a single file.
It needs no game files, builds nothing and updates itself when it starts. Windows may say the publisher is unknown, because it is
not signed. It keeps its settings in `%LOCALAPPDATA%\AoC Join`.

**Join, with the full port:** Game > Join Online Game, paste the code, press **Join**.

The host's window says who can reach the room:

- *Ready: friends can join directly* - nothing else to do.
- *For friends elsewhere, press the button below* - your router or internet provider keeps friends out. Press **Connect
  through Cloudflare** and copy the code again. The first time, this gets Cloudflare's own connection program (about 55 MB,
  from their release page, signature checked). It makes a free, temporary address without an account; it is gone when you
  close the room. Cloudflare makes this free service for testing and promises nothing about how well it runs.

Things to know:

- Everyone needs the same version.
- The code contains the room's password: send it only to people you want in your game. Copy and send it again each time you open a
  room, because an old one may not work any more.
- Guests can only send controls. The connection is encrypted with the password on its whole way, also through Cloudflare.
- The host's upload speed decides how sharp the picture is. The port adapts it by itself, from 1280x720 to 2560x1440, using about 3 to
  26 Mbit/s for each guest PC.
- While joined, the **Controls** menu picks a controller for each player at that PC, changes the keyboard and mouse keys and
  calibrates the gyro. **View** has the volume and full screen.
- Multiplayer mode goes on by itself on the battle preparation screen. A friend who joins during a battle that
  began without friends plays from the next one on.
- A friend who leaves can come back in the middle of the battle with the same code. Until then the computer plays their
  hero, and anybody can change to it.
- Everyone hears the fight around their own hero; music, dialogue and announcements are the same for all.

## 7. Archipelago

1. Install [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases) and the
   [Age of Calamity world](https://github.com/DrPuffball/aoc-archipelago), version 0.9.104 or newer.
2. Start the port, press **Play Archipelago**, type the room's address, your slot name and the password, and press **Connect**. The
   client connects, sets up this seed's save and starts the game.
3. Next time, pick that run in the list of saves and press **Connect**.

To go on with a run you began elsewhere, type its room and slot, choose **Import > Into the Archipelago game**, pick the save file, and
press **Connect**. The port's present save of that run is backed up first.

Each seed and slot has its own save, so your normal save is not touched. The options are explained in the Age of
Calamity world's own setup guide. Frame rate is set in the port's Graphics menu, not in the client.

## 8. Updates

When the port starts, it asks GitHub whether there is a newer version of the port, and of the Age of Calamity world if you
have that in Archipelago. If there is one, a window asks what to do: update now, later, or skip this version. If you are
already playing, **Update Available** appears in the menu bar instead.

- An update downloads what changed and builds only the changed parts, usually in a few minutes. You don't need the builder or
  your game files again, but keep the `game` and `updater` folders inside the install folder.
- Your saves and settings stay. If the new version can't be built, the old one is put back.
- For a new Archipelago world, close the Archipelago windows when the updater asks. The old world is kept in `updater\backup`.
  In the middle of a game with friends you can also wait until it is over.
- **Help > Check for Updates** asks at any time. **Help > Check for Updates at Start** turns the question at start off; then
  the port doesn't contact GitHub by itself.

The port only downloads from this project's and the Age of Calamity world's pages on GitHub, and checks every file against
the checksum GitHub gives. `AoC.Join.exe` does the same for itself each time it starts. Neither sends anything about you, your PC or your game files; like any download, GitHub sees your
internet address.
