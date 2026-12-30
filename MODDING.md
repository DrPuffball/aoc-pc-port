# Mods for the Age of Calamity PC port

Everything needed to make a mod that works on **anyone's** port, without changing the port itself. It is written so that a person, or an AI
assistant pointed at this page, can start from here alone. The files named below are in the folder [`modding/`](modding/).

**Assistants, start like this:** 1. Ask where the port is installed and check that it is 0.1.4 or newer (start window or Help menu > check for updates). 2. Get `modding/aoc_modtool.py` and run its `characters`
command: it lists every character with its files. 3. Make the smallest possible mod first (one changed texture or model), switch it on and look at the game. 4. Only then go on to the real thing.
Work in a folder of your own and leave the installed `game` and `port` folders as they are, apart from `port\mods`.

- [For players](#for-players)
- [What a mod looks like](#what-a-mod-looks-like)
- [Replacing game files](#replacing-game-files)
- [Changing game tables](#changing-game-tables)
- [Program part: plugin.dll](#program-part-plugindll)
- [Mods made for the Switch game](#mods-made-for-the-switch-game)
- [New or replaced characters](#new-or-replaced-characters)
- [Moving changes out of a changed port](#moving-changes-out-of-a-changed-port)
- [Testing](#testing) and [sharing](#sharing)

Needs version 0.1.4 of the port or newer. All places in the game are given for the game's version 1.4.1, the only one the port runs, so they are the
same for everybody.

## For players

Start window > **Mods...** (in the running game: File > Mods..., changes then count from the next start).

- **Add...** takes a mod's .zip (on Windows 11 also .7z and .rar), **Add Folder...** an unpacked one. Mods for the Switch game work too, see below.
- The tick turns a mod on or off. Mods that change different things in the same file are combined; where two
  change the very same thing, the higher one in the list wins (Move Up / Move Down).
- The text below the list says what a mod changes, and which other mod changes the same files.
- **Remove** moves the mod to the folder `mods\.removed`; nothing is deleted.
- Some mods bring **their own program** (`plugin.dll`). It runs with the same rights as any program you start, so the port asks first and runs only
  the exact file you allowed. Say yes only if you trust its maker.
- Online, the host's mods count: the game runs on the host's PC, friends see its picture and need no mods.
- A mod that adds things to the game may write them into the save. Use a save of its own for it (New, in the start window).

When the game stops because of an error, a message names the mods that were on. If the game does not start any more: start window > Mods..., take the ticks away, add mods back one at a time.

## What a mod looks like

```
My mod/
  mod.ini            name = , author = , version = , description =      (UTF-8, one line each)
  romfs/             files in the game's own layout; each one takes the place of the game's file
  plugin.dll         optional: a program part for the port
  exefs/             optional: program patches of a Switch mod (.ips, .pchtxt)
```

Any one of `romfs`, `plugin.dll` and `exefs` is enough. An installed mod is that folder inside `<port>\mods`; while making a mod, put it there
directly and restart the game after a change.

The port was built by the builder app into an install folder with this in it:

| Folder | What |
|---|---|
| `port` | the program, `aocport.log`, `mods` |
| `game\romfs` | the game's files, unpacked: read from here |
| `game\exefs\main` | the game's program (Switch format NSO, packed with LZ4) |
| `port\gen\rc_*.c` | the game's program as readable C, one function `F_<offset>` for each of the game's (about 50,000) |
| `updater\app\native_port\toolchain\bin` | a C and C++ compiler (`gcc.exe`), good for making a `plugin.dll` |
| `updater\app\native_port\runtime` | the port's own source |

## Replacing game files

The game has few files of its own; nearly everything is inside archives:

- `asset/<NAME>.rdb` lists the files of the archives `<NAME>.rdb.bin`, `.bin1`, ... Every file has a number (id) and a type, no name.
  Archives: CharacterEditor, EventMaker3, FieldEditor4, KIDSSystemResource, MaterialEditor, RRPreview, ScreenLayout, system.
- `asset/data/0x<id>.file` are files outside of the archives.
- `movie/*.webm` are the films, replaced as they are.
- `data/LinkData2.bin` holds the tables and texts (next section).

**Any file inside an archive can be replaced by a loose file** `romfs/asset/data/0x<id>.file` (eight small hexadecimal digits). The port notices it and
changes the list by itself, so the mod needs no archive and no list. The loose file is the file's 48-byte `IDRK` header, its parameters, and the
content unpacked. [`modding/aoc_modtool.py`](modding/aoc_modtool.py) does all of this:

```
python aoc_modtool.py list "<install>\game\romfs" ScreenLayout 0xafbec60c      textures of the menus: id, type, size
python aoc_modtool.py get  "<install>\game\romfs" 0x0109ec66 out.bin           one file, unpacked
python aoc_modtool.py put  "<install>\game\romfs" "My mod\romfs" 0x0109ec66 changed.bin
python aoc_modtool.py new  "<install>\game\romfs" "My mod\romfs" 0x7a000001 added.bin 0x0109ec66     a new file, listed like that one
python aoc_modtool.py check "<install>\game\romfs" "My mod"
```

A mod with **new** ids brings its own `asset/<NAME>.rdb` (the `new` command writes it). When several mods bring the same list, the port joins them: only
entries that differ from the game's count, so mods do not undo each other.

They are Koei Tecmo's usual formats; tools for its other games read many of them:

| Type | What | Type | What |
|---|---|---|---|
| `0x563bdef1` | model, G1M (version 7300) | `0x6fa91671` | motion, G1A / G2A |
| `0xafbec60c` | textures, G1T (version 0600) | `0xb097d41f` | effect, G1E |
| `0x56efe45c` | mesh groups of a model (`mesh_groups`) | `0x5c3e543c` | hair and cloth that swing, SWG (`cloth`) |
| `0xb340861a` | material groups (`material_groups`) | `0x27bc54b7` | rig, RIGB (`rig`) |
| `0x8e39aa37` | texture list: pairs of u32 place, object of the texture | `0xe6a3c3bb` | further data of a model (`model_extra`) |
| `0x20a6a0bb` | object lists: which model, texture, motion belong together | `0x7bcd279f`, `0xbbd39f2d`, `0x0d34474d` | sounds |

 Textures: "GT1G0600", u32 size, u32 table offset, u32 count; for each texture byte 0 = mips << 4, byte 1 = format
(0x59 BC1, 0x5B BC3), byte 2 = log2 height << 4 | log2 width. The texture data is linear, not swizzled.
**Most files hold several textures**: the table has one offset for each (counted from the table), and a header stands before each one's data. Writing over such
a header ends the game with a black screen, so change image data only, or write a whole new file.

**Finding a file:** put a line `log_files = 1` into `port\aocport.ini`. The port then writes `port\files_loaded.txt`: every file at the moment the game reads
it, with time, id, type and size. Open the screen or start the battle with the hero in question, compare with a run with another hero, and the ids left over are that
hero's model, textures, motions and sounds. For characters the `characters` command below is quicker. The ids inside a file name the files it uses. To be sure, replace a candidate by a striped picture and look.

List format, for your own tools: header `_DRK0000`, u32 header size, u32, u32 number of entries, ...; then entries at multiples of 4: `IDRK0000`, u64 entry size,
u64 size of the text at the end, u64 unpacked size, u32 kind, u32 id, u32 type, u32 flags, parameters, text `offset@size` (hexadecimal; `#n` = archive n,
`#n&0` = that archive of a DLC). Flags: 0x10000 loose file (no text), 0x20000 inside an archive, 0x100000 zlib in parts (u32 size + stream).

## Changing game tables

`data/LinkInfo2.bin` lists the 7857 tables of `data/LinkData2.bin`: texts, missions, units, weapons, heroes' levels. Put a changed table into the mod,
unpacked, as `romfs/data/LinkData2/<number>.bin`; the port packs it. Two mods that change different tables work together.

```
python aoc_modtool.py tables   "<install>\game\romfs"
python aoc_modtool.py table    "<install>\game\romfs" 7364 t.bin
python aoc_modtool.py settable "<install>\game\romfs" "My mod\romfs" 7364 t.bin
```

Most tables begin with u32 number of rows, 12 bytes of zero, then rows of one size. In text tables the second number is the size of the
texts; u32 offsets follow, then the texts (UTF-8, ending in a zero byte). Some known ones: 7364 title menu texts, 7352 world map notices, 4052 names of heroes,
enemies and other characters, 7510 their values (HP and more), 5066 names and descriptions of the missions, 3998 of the quests, `689 + 8 * n` the units of a mission,
4192 the Royal Ancient Lab.
To make a whole `LinkData2.bin` yourself: the tables must stand in it in the order of the list, or the game reads for ever. With single tables the port sees to it. 
Many more, with their columns, are in the
[Archipelago project's notes](https://github.com/DrPuffball/aoc-archipelago/blob/main/REVERSE_ENGINEERING.md).

## Program part: plugin.dll

For everything files can't do: other behaviour, longer lists, new rules. A plug-in is a small Windows DLL that puts its own functions in the place of the
game's. No rebuild of the port, neither for you nor for players.

- [`modding/aoc_mod.h`](modding/aoc_mod.h): the whole interface, with comments.
- [`modding/plugin.c`](modding/plugin.c): a working example.

In a command window, with the compiler that came with the port (any other 64-bit one works too):

```
set PATH=<install>\updater\app\native_port\toolchain\bin;%PATH%
gcc -O2 -shared -static-libgcc -o plugin.dll plugin.c
```

How the game runs in the port: its ARM program was turned into C, function by function. A game function has one argument, the processor's registers: arguments are in
`c->x[0]`, `c->x[1]`, ... (floating point numbers in `c->q[0].f[0]`, ...), the result in `c->x[0]`. Game memory is at `port->mem + address`; pointers inside the
game are such addresses. The game's program begins at address `port->base` (0x80000000), so a global at offset 0x2780A50 is at `port->base + 0x2780A50`.

```c
static AocFn original;
static void mine(AocCpu *c) {
    uint32_t hero = (uint32_t)c->x[1];      /* second argument */
    if (hero == 5) c->x[1] = 7;
    original(c);                            /* or leave this out */
}
/* in aoc_mod_start: */  original = port->hook(0x1E6A80, mine);
```

To find a function, read `port\gen\rc_*.c`: `F_1e6a80` is the one at offset 0x1E6A80; `LD32(X(0) + 0x20ull)` reads memory. What is known about functions
and structures is in [REVERSE_ENGINEERING.md](REVERSE_ENGINEERING.md) and in the Archipelago project's notes.

Good to know:

- Hooks are set in `aoc_mod_start` only. Several mods may hook the same function; the higher one in the list runs first and its `original` is the next one.
- The game has several threads. A hook runs on whichever thread calls; protect your own data.
- A hook replaces whole functions. To change something in the middle, write the function anew (its C is in `port\gen`) or change what it reads or calls.
- **Writing into the game's program in memory does nothing**, since the translated code runs. Its data (offsets from 0x1B56000) can be written, in `aoc_mod_start` or
  later.
- `every_frame` runs your function once for each picture, also in menus. The number of pictures a second is the player's choice: use real time, not a count of
  pictures.
- Keep your files in `port->mod_folder`. Don't use the internet or touch files elsewhere: players are asked to trust you.
- The offsets stay valid in newer versions of the port, and so does the interface; new versions only add to it.

## Mods made for the Switch game

Add them as they were made. The port finds the game's folders in any of the usual layouts (`romfs` and `exefs` folders, also inside folders named by title id).

| Part of the Switch mod | In the port |
|---|---|
| `romfs`: replaced files, changed `.rdb` lists, own archives, LinkData | replaced files are used as they are; lists, tables and mods' own archives are joined (see "Several mods together") |
| `exefs/*.ips`, `*.pchtxt`: patches of the program | **translated** on the player's PC at the next start (once, up to a minute) |
| `exefs/main`: a whole changed program | compared with the original; the differences are translated |
| `exefs/subsdk*`: a program of its own for the Switch | can't be used; needs to be made again as a `plugin.dll` |
| Cheat files, patches for another version than 1.4.1 | not used |

### Several mods together (from 0.1.5)

The port compares every mod with the player's own game files and joins what each one really changed:

| Two mods change | Result |
|---|---|
| different files, also both with an archive of their own (even both `.bin9`) | both count: files are taken out of the mods' archives, archive numbers can't clash |
| the same texture file (G1T, same number of textures) | combined texture by texture |
| the same object list (`_DOK`) | combined object by object; added objects of both are kept |
| the same LinkData table | combined value by value or text by text; rows added at the end by one of them are kept |
| the same screen layout, same size | combined value by value |
| the same model, sound, animation, or any file whose shape does not match | the higher mod's file counts as a whole |
| the same value, texture, text or object | the higher mod wins |

- A list (`.rdb`) made for an older game version is safe: entries that only point back to an older copy of a file are left out.
- Two mods that both add rows to the same table, or both take the same new file number, can't be told apart: the higher one counts. Pick unusual
  file numbers for new files.
- `port\aocport.log` says for each file what was combined, left out or could not be combined (lines beginning with `mods:`).
- Prefer loose files and `LinkData2/<n>.bin` over whole archives and lists: smaller, and always joined.

Patches at places the port changes itself (above all frame rate patches: the port has its own) are left out; the Mods window tells how many. Translating needs the
`updater` folder the builder leaves next to the port. The details are in `aocport.log` (lines with `mods:`).

## New or replaced characters

### Which files belong to a character

```
python aoc_modtool.py characters "<install>\game\romfs" characters.txt "<install>\port\files_loaded.txt"
```

writes all 1100 characters and 990 models with their files (half a minute; the last file is optional: with `log_files = 1` you get it, and what your last run loaded has a `*`). An entry:

```
model 1163 *   character 7 Urbosa (piece 1), character 71 (piece 1)
  model           0xce5560e3
  textures        ...
  mesh_groups     0xd544f261
  material_groups 0xce907921
  texture_list    0x49e149f8
  rig, cloth, model_extra ...
```

How the game gets there, for your own tools: character table 7510 (row = character number, Link 1; u16 at +18 = its look) -> look table 3556 (30 u16: the first ten are models **drawn
together**, the others are more models it uses) -> model table 2905 (u32 = number of an object) -> object lists -> files.

- **Characters are made of pieces.** Urbosa is 1163 (body), 1164 (hair) and 944. Impa is 17, 18 and 19. Revali, Mipha and Daruk are one model each. Replace all pieces, or empty the ones
  you don't need (a model without polygons).
- **Link** in battle wears clothes: his pieces are in the tables 2889, 2900 and 2901 (one row for each piece of clothing; u16 at +0 = model number). Look at `*` to see which.
- Models without a character are clothes, weapons and objects.
- Heroes from a DLC are in the DLC's own archives; the tool names them but can't read them.

### Replacing a character's look

Put your model and **everything listed with it** in the place of the hero's files:

```
python aoc_modtool.py put "<install>\game\romfs" "My mod\romfs" 0xce5560e3 my_model.g1m
... the same for mesh_groups, material_groups, texture_list, model_extra, rig, cloth
```

This was tried with version 0.1.4: the seven files of Zelda (model 2) in the place of Urbosa's body (model 1163). Urbosa fights with Zelda's body, moving properly, and keeps her own hair, since that
is a piece of its own. So:

- These files describe one model and must fit each other. A new model with the old `mesh_groups` or `texture_list` shows wrong or missing parts.
- The bones need the numbers the game's motions move. Start from a game model of similar build and keep its skeleton (the bone list in the G1M), or bring your own motions too.
- Models from other Koei Tecmo games (Fire Emblem Warriors: also G1M, but another version) need converting: the version, the skeleton's bone numbers, and the shaders (materials) differ. Take the game's own
  model as the pattern for section versions and material parameters, and bring over the shape, weights and textures.
- Textures: replace the `textures` files in place, or add new ones with `new` and list them in the texture list. A list names objects, not files, so replacing in place is much easier.
- Names are in table 4052 (offsets count from the place of each offset), pictures for menus in the ScreenLayout archive, sounds in `system` and RRPreview.

### A hero in addition to the game's

This needs a program part as well, since the hero lists have fixed places. What is known, for a plug-in
(game addresses are `base +` these offsets; "[...]" = the pointer stored there):

- Hero numbers count from 0: Link 0, Zelda 1, King Rhoam 2, Mipha 3, Daruk 4, Revali 5, Urbosa 6, Impa 7, Sidon 8, Yunobo 9, Teba 10, Riju 11, Hestu 12, Great Fairies 13, Master Kohga 14, Monk Maz Koshia 15,
  Terrako 16, Calamity Ganon 17, Battle-Tested Guardian 18, Purah & Robbie 19, Sooga 20. In party lists and character numbers it is that number **plus one**, 0 = nobody.
- Character table: entry 0x10 of the table register [0x2780A50]. Row +0x30 = the hero's companion.
- Mission table: table 4350 on disk, in memory [[0x2780A38] + 0x10], entry 0xB9; rows of 0x68 bytes: +0x3A chapter, +0x3B place in it, +0x40 level, +0x46 = how many heroes (1 to 4), +0x47..+0x4A heroes a mission demands.
- Party of the next battle, in the flow state: +0x30 players, +0x34 how many heroes, +0x38 four hero numbers plus one.
- 0x6E2BF0 makes the party when a battle begins.
- 0x1E6A80 (manager [0x2780A68] + 0x1141E0, character, squad) loads a character's files. A hero nobody called this for stays invisible.
- Unlocked heroes: [0x2780A48] + 0x580; +0x224 + 0x20 * number, then +0x16.
- Free places: characters 22 to 29 of table 7510 have no look (u16 at +18 is 0), and about 60 rows of the look table 3556 are empty. Model table 2905 has no empty rows; the number of a model you don't need can be given
  to yours. Table 7510, byte +60 = the hero whose weapons the character uses, number plus one (0 = not a hero).
- XP and hearts of each level are in the tables, weapons too.

Nobody has added a hero through a plug-in yet, so expect to find out more. Two ways that need less: put the new character in the place of a hero, or in the place of
one of a hero's costumes. If something can't be done with the interface, open an issue and say what is missing.

## Moving changes out of a changed port

If you already changed the port's own source to get your mod working, this is how to turn it into a mod that runs on everybody's port:

1. List what you changed against the released source of the same version (`updater\app\native_port` is a copy of it).
2. Changed or added **game files**: into the mod's `romfs` (`put`, `new`, `settable`). Don't change `game\romfs` itself.
3. Changes in `recomp/` or `port\gen` (the game's functions): each changed function becomes a `hook` in the plug-in. If only something before or after it was
   added, do that and call `original`; otherwise copy the function's C from `port\gen` into the plug-in with `modding`'s `AocCpu` in the place of `Cpu`.
4. Changes in `runtime/`: usually `every_frame`, a hook on the game function concerned, or a file that `romfs` can replace.
5. Restore the released port, add the mod in the Mods window, and test there.

## Testing

- `aocport.log` in the `port` folder: lines with `mods:` say which files, lists, patches and hooks were used; `mod:` lines are your plug-in's own.
- Try the title screen, the world map, a battle, a cutscene, and saving and loading, at 30 and at 120 FPS.
- Test on an unchanged released port, with a new save.

## Sharing

- `python aoc_modtool.py pack "My mod" "My mod.zip"` makes the file players pick with **Add...**
- Share your own work and only the files you changed: no whole archives (`.rdb.bin`, `LinkData2.bin`), nothing from `game` or `port\gen`. Art, models and sounds from other
  games belong to their makers; sharing them is your responsibility.
- Say what your plug-in does and share its source, so people can decide whether to trust it.
