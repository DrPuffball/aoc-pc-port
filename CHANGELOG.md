# Changelog

## 0.1.6 (early test version)

- Every player has exactly one controller, also when you play alone: a second one that is plugged in no longer steers player 1 too. Keyboard and mouse
  are always player 1, and **Controls > Play with Keyboard and Mouse** switches them off (also in AoC Join)
- **Graphics > Render Distance**: grass, bushes and small rocks up to 8 times as far away as on the console, changed while playing
- **Graphics > Shadow Quality**: finer sun shadows, 2 or 4 times
- **Graphics > Battle Picture Shape**: battles can fill a window of any shape, also while you resize it. The map, menus and cutscenes
  stay 16:9. In split screen every player gets the same share of the window. Online games stay 16:9
- **Graphics > Battle Display Position**: hearts, small map and objective move to the window's edges, or stay in their standard 16:9 places
- The FPS counter stays in the window's top right corner
- Divine Beasts with three or four players: everyone fires at their own rate (before, one player could take all the shots), and with Vah Naboris players 3 and 4
  see where they aim: a green and a pink marker on the ground
- Players 3 and 4 have their own aiming sight for Link's bow (before, they had none and saw the one of player 1 or 2).
- Three and four players: the hero list shows all four heroes in every view, Master Kohga, Impa, Urbosa and others have their own gauge or symbols in the lower views too, and
  aiming sights, button prompts and name labels show only where they belong
- With three or four players, the scene after a battle is no longer stretched for its first seconds, and the views no longer stretch while the battle fades out (the same views are used online)
- The presets set the first two as well. The Switch preset is the console's picture
- Graphics settings change in the running game. Only another graphics card needs a restart, and the port asks first
- Mouse and keyboard work fully for players who join online: aiming, attacks that are steered, menus and the map
- With three or four players, the frozen battle picture is back behind the results, and the FPS counter shows the real rate in scenes
- DLSS now also works in Divine Beast battles. Before, the lower resolution was only enlarged there and trembled a little
- Divine Beast battles with DLSS on and two to four players no longer show a black picture under the display
- With three or four players the Sheikah Tower scene after a battle could show two views and never reach the map. It now always ends as it should
- An icon at last: the port gets Terrako, put together on your PC from your own game files while it is built. The builder and AoC Join have simple ones of their own.
- Split screen and online: behind the pause menu is now only the view of the player who paused, not two views on top of each other.
- Split screen and online: during strong attacks one view no longer flashes up with a squeezed copy of the whole picture
- With three or four players, two special attacks at the same time no longer show one player the camera of the other
- The "return the controller to its neutral position" screen names player 1 correctly
- Split screen is drawn at the full resolution you set. The console drew it with about 11% fewer lines, and so did the port until now
- Split screen: no more ghost copies of the texts on the results screen, and with three or four players the views have the right shape from the first moment
- Teba: the mouse aims his charged shots sideways too, not only up and down
- The A button on the special gauge stands in its place in wide windows, however many hearts the hero has
- Every display piece in a split-screen or online view stands where it stands with one player: hearts, hero list, objective, found items, map,
  dialogue, messages, boss bar
- Three and four players: names over heads, enemies and scenery flicker and go missing much less often. The game keeps one set of values for two views, and the
  other two players overwrote it
- Three and four players: no view shows another player's hero any more, and a special attack darkens only the view of the player who does it
- Three and four players: each player zooms their own small map
- Three and four players: story scenes in the middle of a battle play as one picture for everybody, and the views come back afterwards
- "Water and Fire" and "Air and Lightning" with three or four players: everybody is there when a Blight fight starts, and everybody comes out again
- "EX Battle for Kakariko Village": a hero the mission needs on the Divine Beast stays there and can be played there
- Online: the picture behind the pause menu fills the screen with two players as well
- World map: the panel of a mission at the map's left edge no longer opens half outside the picture (a fault of the game itself, it shows while exactly one
  mission is cleared)
- Vah Naboris: the mouse aims left and right the right way round, and also works before the special attack
- Three and four players: a rune or rod wheel no longer shows in another player's view, and the hero list no longer vanishes.
- Three and four players: effects around a hero that only their own player should see now go to the right player.
- Three and four players, online too: no more single wrong pictures (another player's view flashing up for an instant).
- Things between the camera and the hero fade evenly at every resolution. Before, the fade broke into stripes and blocks right of or below pixel 1024
- Special attacks: the scene no longer breaks into dark and light bars of blocks (seen online with two players)
- Divine Beasts with three or four players: a pause menu opened by player 3 or 4 can be used and closed by them, and they can use the results screen and the map
- Three and four players: players 3 and 4 have their own entries in the game's list of who plays whom. Before, they borrowed those of players 1 and 2 for moments,
  so one player's action could show up for another
- Two to four players: a camera no longer leaves its hero for another player's height when they stand far apart in height (a fault of the game itself)
- Three and four players: the health bar at the top appears when you fight a boss. Before, it never did
- The weak-point gauge keeps its shape while its parts break away
- Online: when a player leaves in mid-battle, the others keep their full views

Known faults:

- With three or four players the top of the screen shows an outpost's sign and health bar where one player sees a boss's name
- The sign over an enemy for the bomb rune is sometimes only a spark, and the "Defeated!" box can lose its picture (three and four players)
- Names over heads can still flicker or stand wrong for a moment, and the KO counter can lie over the pause menu
- Online: the portraits of the other players in the hero list can be dark or empty
- Online with three or more players: a player's own attack sounds were missing once, and one player's picture rocked; neither is explained yet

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
