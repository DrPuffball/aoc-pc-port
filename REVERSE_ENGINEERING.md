# How the port works, and what is known about the game's code

For the next person (human or AI) working on the port. How the game keeps its state (saves, quests, runes, battle data)
is described in the [Archipelago project's REVERSE_ENGINEERING.md](https://github.com/DrPuffball/aoc-archipelago/blob/main/REVERSE_ENGINEERING.md);
this file covers the port.

All addresses are offsets into the main module of **version 1.4.1** (build id `e5f275b5d0889899`). Labels:
**[confirmed]** seen working in the running game, **[read]** read from code or data, **[guess]** needs a test. No game
code or data is part of this project; you need your own copy to repeat any of this.

## 1. The idea

The game is one ARM64 program that reaches the system only through 411 imported functions and the NVN graphics API. It
makes no system calls and reads no system registers [read]. So its code can be translated once, ahead of time, and the
imports written again for Windows:

1. `recomp/` translates every function of the main module from ARM64 to C.
2. A normal compiler (GCC) turns that C into x86-64 code.
3. `runtime/` supplies everything the game expected from the console: memory, threads, files, input, sound, graphics.

The console's own support modules (`sdk`, `subsdk0`, `rtld`) are not used.

## 2. Where things are (in the download: app/native_port)

| File | What it does |
|---|---|
| `tools/builder/builder_app.py`, `nxextract.py` | the builder window; reading the player's packages with the player's keys |
| `tools/builder/updater.py`, `runtime/update.cpp` | updates: the check at start, downloads, the new build, going back when it fails |
| `build_port.py` | the build: recompile, compile, prepare shaders, write the settings file |
| `recomp/nso.py`, `a64c.py`, `build.py` | program loader, instruction translator, function discovery and output |
| `recomp/fps_patch.py` | the places in the game's code that are changed: frame timing and fixes |
| `recomp/port_hooks.txt` | game functions the runtime acts on at entry or exit |
| `runtime/core.cpp` | memory, start-up, calls between game functions, hooks, players 3 and 4, settings |
| `runtime/hle_*.cpp` | operating system, C library, services and display functions |
| `runtime/nvn_*.cpp`, `renderer.cpp`, `vk.cpp`, `post.cpp` | NVN recorded and drawn with Vulkan; output filters |
| `runtime/framerate.cpp` | frame pacing and everything that keeps game speed real |
| `runtime/movie.cpp`, `audio_out.cpp` | VP9 movies and sound |
| `runtime/online.cpp`, `online_rooms.cpp`, `online_net.cpp` | online play: picture and sound, rooms, ways to connect |
| `join_app/` | AoC Join: the join window alone, without game code |
| `shadertool/` | translates the game's shaders to SPIR-V (uses Eden's shader recompiler) |

## 3. The recompiler

- About 52,500 functions and 7.3 million instructions; only 170 different ARM64 instructions are used [read].
- Functions are found from exports, relocations into the code section (44,694 of them), and direct calls.
- `switch` tables are recovered from the compiler's usual pattern, with the bound taken from the comparison before it.
- Fused multiply-add must stay fused, and the C compiler must not fuse anything else (`-ffp-contract=off`), or physics drift.
- Game memory sits at a fixed place in a large reserved range, so a game address plus a constant is a PC address.

- Every game function begins with a place for a hook (0.1.4): 14 free bytes before it and a two-byte no-op at its start
  (`-fpatchable-function-entry=16,14`). `runtime/mods.cpp` puts a jump there for a mod's own function; the original goes on behind the
  no-op. The compiler may not copy game functions into each other for this (`HOOKABLE` in `build_port.py`).
- Program patches of Switch mods are translated later by `recomp/modcode.py`, from what the first recompile left in
  `gen/recomp_state.bin`: only functions with a changed instruction, and new ones they lead to, become a DLL.
- The Archipelago game mod is built into the code. The port keeps a stamp of it in unused space at `0x277B400`: "AOCMOD1",
  a 16-byte code of the mod's changes, and the addresses the port changes its own way (mod changes there are left out). The
  Archipelago client reads it from the running game to see whether port and client belong together [confirmed].

## 4. Memory

- At start-up (`0x8AD920`) the game takes one block and divides it into 15 heaps with fixed sizes. The table is at
  `0x2B63490`: pointers, then sizes at +0x78 and alignments at +0xF0 [confirmed].
- The graphics pools are fixed too: 1.5 GB for render targets, 215 MB for buffers, 101 MB for other data. They fit the
  original 1440x810 picture. Above that, loading stops without an error message. The port reports the original size for
  larger render targets, and gives the buffer pool more room [confirmed].
- The 1.5 GB pool holds the textures too. A normal mission has about 27 kinds of units; with enemies and allies randomized it can have 60 to
  89. The pool is then full, two textures can't be made, and the level never starts. No heap reports a failure. The port makes this pool
  1 GB bigger; about 1.5 GB of it was used in the heaviest missions tried [confirmed].
- The pool sizes are also in the table of heap sizes (heap 9 at `0x2B63550`), which is read only at start-up [confirmed].
- Of the texture pool, the graphics card itself reads only 330 to 400 MB (vertices and constants). The port gives just those parts video
  memory, 4 MB at a time, which saves about 2 GB.
- The heap for texture uploads is only 48 MB (size at `0x8AF578`). See section 7.

## 5. Graphics

- The game records NVN commands; the port keeps them per frame and a second thread draws them with Vulkan 1.3.
- The 3D picture is 1440x810 on the console. The finished picture and the HUD are drawn at 1920x1080 (slot `0x277BF08`).
  For higher resolutions the port enlarges both, and scales viewports to match.
- Shaders are translated before the first start. Indirect branches in shaders read their targets from the program's own
  constants, which therefore have to be saved with each shader.
- Quads drawn with an indirect command need to be turned into triangles first, or thin white lines cross the screen.
- Objects between camera and hero fade with a 4x4 dot pattern. It looks right only if the final picture is not shrunk by
  a single bilinear step. The shaders take the pixel's place in 16-bit floats, which are too coarse from pixel 1024 on; the port
  takes the place modulo 1024 first (`spirv_fade_fix`).
- Some whole-picture effects read the very picture they draw into (the colours during a special attack, for one). On PC cards, which draw in tiles,
  that breaks into bars of 16 pixels. Such a draw reads a copy (`read_twin`).
- Distances live in the game's object files. Every object type has a loader; the port changes numbers while they load
  (`runtime/detail.cpp`). What the console leaves out by distance is almost only the fields of plants and small rocks
  (type `1a83479f`, loader main+0x1100130, four distances per kind, read every picture by main+0x10F8710): only 20 of 4019 models have
  a distance of their own, and no sampled model file has a second, coarser version [confirmed]. The sun's shadow map is one texture object
  (type `72233e17`, 2048x4096, loader main+0x1528430).
- The real camera is made by main+0x13D4F70 from the scene's angle (+0x12E8, up and down) and shape (+0x12EC). For a window of another
  shape both are changed for that call only. The picture keeps its 16:9 size, is drawn squeezed and stretched when shown; the
  2D pieces are squeezed back and moved to their edge. The renderer reads the shape from each picture's own camera, so picture and display
  can't disagree.
- The HUD goes only into the finished sRGB picture. Lighting steps drawn as one big triangle keep the 2D camera of an earlier draw
  bound, so a check by camera alone takes them for HUD pieces.
- Divine Beast battles draw no depth-only pass. The scene's camera is then the one most 3D draws of the picture share.
- The results screen shows a picture of the battle that was stored when the battle stopped. With three or four players the 3D picture changes
  between half and full width at that moment, and the port carries the stored picture over.

## 6. Frame rate

The game was written for 30 updates a second. The length of an update is a number at `0x26A2290`, in 1/60 s (2.0 on the
console), with a whole-number version at `0x26A2284`. Setting them from real time keeps most of the game at normal speed.
These patterns break, and each one was found and fixed at least once [confirmed]:

| Pattern | Example |
|---|---|
| The step is cut to a whole number | the map's clock (`0x11FC40`); battle countdowns stopped above 133 FPS |
| A timer is compared with "equal" | the tower jump scene waits for exactly 320.0 (`0xFA0B20`) and could miss it: endless loading |
| A timer started on an update with whole step 0 never runs | mission scripts: "defeat the Guardian" never finished |
| A limit is written as "N frames x this update's step" | Stasis beeps (`0x141BB0`) and blinking (`0x919B0`) |
| A fixed change per update | korok pinwheels (`0xAB7A00`), rod aiming, camera smoothing |
| A formula that divides by the step | updraft glides (`0x1538C0`): heroes shot past the ledge |

Story cutscenes are made for 30 and stay there. They are recognised by the script's motion command (`0x1648E80`).

## 7. Loading that never ends

There were several causes, all confirmed by comparing a good run with a bad one:

- Too little graphics memory at high resolution (section 4).
- The tower jump timer (section 6).
- On a fast PC, many textures unpack at once and the shared upload heap is full for a few milliseconds. The game gives up
  on that texture and never asks again. The port waits and retries, and uses a larger heap.
- The loader's queue can be read before an entry is completely written. The reader now waits for it.

Method that worked for "something never happens": record which functions run in a good and a bad run, and look at the
first function that only one of them calls.

## 8. Players

- Hero manager at `[0x2780A68]`, party data at `[0x2780A80]`, camera manager at `[0x2780A70]` (cameras 0x340 apart; +0x17C
  shape, +0x31C view lines, +0x330 full screen).
- A party record holds its owner at +8 (0 or 1 = player 1 or 2, 2 = the computer), the character at +0x10, and the unit's
  place at +0x18.
- The game knows two players. Players 3 and 4 are run by letting the same code see them as player 1 or 2 for the part of
  each update that handles their hero, controls, camera or map.
- Heroes who are far away do not exist as units. In missions with fewer heroes, unlocked ones are added to the party
  before the battle, and moved along when the mission script moves player 1.
- Putting another hero's record into player 1's or 2's place (`[party+0x2990+8p]+8`) is done by several threads at once (cameras, small map, aiming sight,
  KO count). It has to be one counted exchange: with separate ones the wrong hero sometimes stayed there for good [confirmed].
- main+0xFC2DE0 prepares both views for drawing, main+0xFA78E0 one of them. The view object keeps how light the scene is at +0x1130 (1, down to 0.25 during a
  special attack) and moves it one step per call, so it has to be kept per player [confirmed].
- The camera manager also holds two story-camera paths (+0x910, 0x9C0 each). A scene that begins while players 3 and 4's cameras are in place has to be moved to
  the shared set, or it plays on two of the four views only [confirmed].
- Mission scripts are lists of conditions: a number for the question, a "not" flag, then its values (0 n = event n is done, 90 = split screen is on, 300 x = a player
  is character x, 70 a b = a player is in an area). Done events are bits at `[party manager+0x28]+0x12C514` [confirmed].
- The battle display (everything below main+0xF89840) runs on a thread of its own beside the main thread. Whatever swaps heroes or controllers for players 3 and 4
  has to wait for it, or a wheel or gauge now and then takes the wrong hero [confirmed].
- In split screen about one picture in a thousand brings only one of its two halves into the window's image; the other half then still holds an old picture
  [confirmed; the reason is unknown]. The port shows that view's picture before it once more.
- Effects can be meant for one view only (+0x12 of the effect, bits 0 and 1). They are made while their hero's update runs: the loop over all units is in
  main+0x8585C0, and the unit at its call (main+0x8597B4) tells whose effect it is [confirmed].
- Which Divine Beast a unit is stands in bits 48 to 51 of its record's word at +0x20 (Ruta, Rudania, Medoh, Naboris). Naboris counts turning to the right as positive, the
  others don't; that matters for a mouse [confirmed].
- World map: main+0xBF58E0 picks the side on which a mission's panel opens, by the marker's place. While exactly one mission is cleared it skips that question and uses
  one side for all, so panels at the map's edge are cut off. The console game should do the same [confirmed in the code].
- Online: only the host runs the game. Guests get VP8 video and Opus sound over one encrypted connection
  (PBKDF2, AES-256-GCM) and send their controls. Rooms on a home network are found by a UDP question on port 38455.
- An invite code holds the password and every address the host can be reached at (home network, public address if the router opened
  the port by UPnP, Cloudflare address), with a checksum. The guest tries them all. Many providers share one public address between
  homes; then only the Cloudflare way works. It uses Cloudflare's own program as a local tunnel, and the game's encryption stays on
  inside it. A new tunnel name is known to public name servers after some 6 s but to a home router only much later, so the port asks
  the public ones itself and still checks the certificate.
- Which picture a guest gets depends on the mission state (low byte at +0xB0 of the mission flow object) [confirmed]: 1 = the battle
  runs (own view), 97 = pause menu (shared picture). Before 0.1.3 a bright effect over the whole screen could pass for the menu.
- Multiplayer mode is one byte at main+0x2783785. The preparation screen sets it by itself when its "look at the controllers" step
  (+0x140 of the screen object) finds two controllers [confirmed]. The port starts that step when an online player is there.
- The game's sound library has one listener per split-screen player, but plays each sound once for both. Its innermost voice objects
  (vtables main+0x27750C0 and main+0x2775390) hold 0x30 bytes per listener at [+0x128], the first float being how loud that listener
  hears it [confirmed]; their players ([+0x80], next +0x10) lead to the console's audio voices at [+0x20]+0x30. The port reads these
  at every library update (hook main+0x1A50A80) and mixes the sound once per PC. Players 3 and 4 have no listener; for them the port asks
  the game's own function how loud a sound is at their camera's distance (calls at main+0x1A5124C, +0x1A51388).
- The height of the 3D picture is 810 lines docked, 720 in split screen and 540 handheld, chosen by two mode flags; the port always uses the full height.
- The game narrows the view and moves the camera closer for split screen (view angle 26 instead of 37 degrees, distance 850 instead of
  1015) [confirmed, measured]. The port puts the single-player values back for every player.
- The frame of the slate attack is a screen effect of its own: byte +0x52E of the display body switches it, and the photo in it is taken
  by a function that is told player 1 or 2 and copies that half of the picture drawn next [confirmed].
- The zoomed small map draws a larger picture cut to the same place, and the marks of both players' maps can come in one batch.

### Rows for players 3 and 4, camera height, boss bar

- The table of who plays whom has two rows (0x3C0 bytes, at the party object + 0x2990). Players 3 and 4 have rows of their own outside the game's memory: every
  recompiled load of a row or of the table's address asks which pair of players the running thread works for. Lending rows 1 and 2 for a moment let one
  player's action show up for another.
- The ground-height helper F_fb0690 takes a player number for places without ground data and returns that hero's height. Five of its eleven callers in the
  camera code always pass player 0, so another player's camera could go to player 1's height. The port passes the camera's own player.
- The boss bar (opened by F_d8e0d0 from F_d8b830, once per player's display) is asked for each pair in turn. A pair without a target closed the bar of the other one; each
  pair keeps its own target now. Open: why the outpost's sign stays where one player sees the boss's name.

## 9. Controls

- Motion goes through the game's own six-axis input, as on the console.
  The rest value of each gyro can be measured (Controls > Calibrate Motion Controls) and is taken off every reading.
- The mouse turns the camera directly instead of acting as a stick; when an aiming sight is active it moves the sight.
- A unit's running move is behind the pointer at +0x1B8: +0x40 is the move, +0x42 its kind. Impa's two steered attacks are
  kinds 3 and 0x13 [confirmed].
- Online, a guest's PC sends mouse movement, and the host uses it like a mouse of its own for that player. The host tells each guest
  whether the mouse aims, turns the camera or is a pointer in a menu. The pause menu belongs to the player who opened it.
- The picture behind the pause menu is a copy of the whole 3D picture, taken when the menu opens and drawn over the whole screen as one quad (then blurred through
  480x270). In split screen the port draws the pausing player's views for the moment of the copy and enlarges the quad so that only that player's half shows.
- The small SRGB picture used for that blur (480x270) belongs to the display, not to the scene: it must keep its size when the 3D resolution changes [confirmed].
- The program's icon is made during the build: file 0x21DA4439 of the archive ScreenLayout holds Terrako's drawing in pieces (one BC3 texture of 512x512),
  `tools/game_icon.py` knows their places and puts them together.

## 10. Speed

- The limit is the game's main thread at 1080p with one player, and the drawing thread with three or four.
- Finding changed memory costs the most outside the game's own code. The port asks Windows which pages were written, and a
  helper thread prepares pages that change regularly (8% less time per frame in a standing scene).

## 11. Open questions

- Uneven camera movement at the Sheikah Tower at high frame rates. Once, in a new game at 120 FPS or more, the camera circled the
  tower and rose far above it. [guess] The end of a scene timer or camera path is stepped over.
- A lake drawn black in one battle, after DLSS was switched from Balanced to Performance while playing. Not reproduced. [guess] A picture the
  game draws only once was lost: before 0.1.4 every render target became an empty one when the 3D size changed; now the old picture is
  carried over.
- Whether the game caps how many units and effects show at once. In one crowd 120 of 140 units had a body; the rest were not placed yet. No cap found so far, but not searched thoroughly.
- With three or four players the white flash of the slate attack, used by player 3 or 4, also covers the view above it for about 0.3 s. It is not a display piece and not one
  of the effects made for one view; it is drawn into the 3D picture before trails and sparks.
- Hearts, the character hint and map arrows of an online guest can jump to the wrong place for a moment.
- Correct motion of characters for DLSS (only camera motion is known to it).
- Pictures of other shapes: the HUD and menus are made for 16:9. The port only widens battles (the camera built by the function at 0x13D4F70 takes a view angle and a shape) and moves the HUD pieces itself.
- AMD and Intel graphics cards and PCs with less than 32 GB of memory are untested. Online play worked between two homes
  once (2026-12-28, two players, version 0.1.2).
