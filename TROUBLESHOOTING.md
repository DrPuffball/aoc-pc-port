# Troubleshooting

## Building

**"The update is not version 1.4.1."** Only update 1.4.1 works. Choose that update's file.

**"The keys file doesn't have the keys this game needs", or "can't be read with these keys".** The keys file is too old
for this game, or is not a keys file. If only one game file fails, it may be missing its own
title key; a title keys file (`title.keys`) in the folder you search is then used too. We can't help with getting keys.

**"The builder could not start."** Unzip the whole folder first, then start the app from the unzipped folder.

**The build stops with an error.** The end of the text in the app's window shows where. The usual causes are:

- a full disk: keep 30 GB free
- the game still running: close it, then build again
- antivirus software blocking the bundled compiler: check its history

Pressing Build again continues where it can.

**Windows warns about an unknown publisher.** The app is not signed. Only download it from this project's Releases
page.

## Starting

**"The port needs a graphics card with Vulkan 1.3."** Update the graphics driver. Older cards than the NVIDIA GTX 900
or AMD RX 400 series can't run it. On a laptop with two graphics chips, pick the faster one in Graphics > Graphics Card.

**"This copy of the port was built for processors with AVX2."** The port was built on another PC. Build it on this one.

**It stutters in the first minutes.** Shaders are still being prepared. Game > Shader Cache > Build All Known Shaders
Now does it in one go.

**The game stops or looks wrong since a mod was added:** start window > Mods..., take the ticks away, then add the mods back one at a time.
`aocport.log` says which mod changed what (lines with `mods:`).

## Playing

**It runs slowly.** Lower Graphics > Resolution, then the frame rate. Two or more players need much more power.

**The mouse is caught in the window.** Press Ctrl+M or Esc.

**The camera or hero moves by itself.** Raise Controls > Stick Dead Zone.

**Aiming drifts although the controller is still.** Controls > Calibrate Motion Controls (Gyro), with the controller lying flat on a
table. If it says the controller moved, put it down again and press Retry.

**A and B are swapped.** Controls > Face Buttons switches between Nintendo positions and printed letters.

**There is no NVIDIA DLSS in the Graphics menu.** It only shows when the PC can run it: a GeForce RTX card with a recent
driver. With an RTX card, update the NVIDIA driver first. `aocport.log` has a line starting with `dlss:` that gives the reason.
Every card can use AMD FSR 1 instead (Graphics > Scaling Filter).

**The game stops loading or a mission does not go on.** Several causes have been fixed, but please report it, with the
mission's name, your frame rate and your resolution. Setting 30 FPS and trying again may help meanwhile.

## Updates

**"GitHub could not be reached."** Check the internet connection, and that a firewall doesn't block Python (`updater\python` in the
install folder). You can always download the newest builder and run it with the same install folder instead.

**"The new version could not be built".** Your old version was put back and still works. `update_log.txt` in the `port` folder
shows the reason; please report it.

**"The game files from the first build are missing".** An update needs the `game` folder inside the install folder. Run the
builder again with your game files.

## Online

**The room does not appear in the list.** The list shows your home network and addresses you used before. Check that
both PCs have the same version, and that Windows' firewall allows the port on private networks. A friend's room over
the internet is not in the list the first time: paste the invite code instead.

**Friends can't connect over the internet.** In the host's room window press **Connect through Cloudflare**, wait until it says
Ready, press **Copy Code** and send the new code. It is needed when the internet provider shares one public address between
customers, as mobile internet and some home providers do, or when the router doesn't open the way in by itself.

**The Cloudflare connection does not open.** The window says why. If the program could not be downloaded, check the internet connection
and press the button again. The free service promises nothing: if it fails, try again a little later.

**The code stopped working.** It belongs to one room: when the host closes the room or presses the button above, there is a new
code. Copy it again.

**"You and the host have different versions."** Update the port (Help > Check for Updates) and start `AoC.Join.exe` again: it
updates itself when it starts.

**Wrong password too often.** After ten wrong tries in a row the room lets nobody else in. Close it and open it again.

## Reporting a problem

Open an issue and include:

- the builder's version (in its window title)
- your graphics card, processor and amount of memory
- what you did, in which mission, with which resolution and frame rate
- the log: File > Open Log in the game, or the text of the builder's window. For `AoC.Join.exe` it is `join.log` in
  `%LOCALAPPDATA%\AoC Join`

**Before you post a log,** read through it: it holds folder names, which often include your Windows user name, and the
names of your controllers. Never post game files, keys, saves, or anything from the install folder except the log.
