# Additional permission for NVIDIA DLSS

This project's own code is licensed under the GNU General Public License, version 3 or later (see `LICENSE`), with this additional
permission under section 7 of that licence:

> If you modify this program, or any covered work, by linking or combining it with the NVIDIA DLSS / NGX SDK (or a modified
> version of that SDK), containing parts covered by the terms of the NVIDIA RTX SDKs License, the copyright holders of this
> program grant you additional permission to convey the resulting work. Corresponding Source for a non-source form of such a
> combination does not have to include the source code of the parts of the NVIDIA SDK used.

What this means:

- NVIDIA's files stay under **NVIDIA's licence**, not the GPL: `nvngx_dlss.dll`, and the NVIDIA library code inside
  `aoc_dlss.dll`. The terms are in `licenses/NVIDIA-RTX-SDKs-LICENSE.txt`. Don't pass NVIDIA's files on by themselves, and
  don't take them apart.
- The permission covers this project's own code only. `shadertool.exe` contains GPL code written by others; it is a separate
  program and does not use DLSS.
- You may remove this permission from your own copies, as the GPL allows.
