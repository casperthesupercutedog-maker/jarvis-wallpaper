# Jarvis wallpaper

A 3D ring dial for Wallpaper Engine that shows the time, moves with your music, and shows the song and its lyrics.

- `wallpaper.html` is the wallpaper itself. The copy in Wallpaper Engine loads this file when it starts and looks for a newer one every 15 minutes, so a change pushed here shows up on its own.
- `wallpaper-engine/` is what goes in Wallpaper Engine. It also holds a full copy for when there is no internet.

Timed lyrics come from lrclib.net. The font is Saira (see `font-license.txt`).
