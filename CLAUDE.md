# Jarvis wallpaper: notes for Claude

A Wallpaper Engine web wallpaper that matches the Jarvis console's dial. When the console's look changes, the owner wants this to follow. This repository is public, because the wallpaper loads itself from it: keep anything private out.

- `wallpaper.html` is the source: edit this. Its first two lines must stay `<!DOCTYPE html>` and `<!-- jarvis-wallpaper -->`, and it must end with `</html>`, or the loader refuses it.
- Then run `python update.py`, which puts the same version inside `wallpaper-engine/index.html` for when there is no internet, and push to `main`. The owner's PC picks it up within 15 minutes (GitHub can hold the old copy about 5 minutes).
- The installed copy is `...\steamapps\common\wallpaper_engine\projects\myprojects\jarvis`. It only needs replacing when the loader in `wallpaper-engine/index.html` or `project.json` changes.
- Settings are in `project.json`. The page gets them through `wallpaperPropertyListener`, sound through `wallpaperRegisterAudioListener`, and the song through `wallpaperRegisterMedia...Listener`.
- Timed lyrics come from lrclib.net by title and artist. Never store lyrics here.
- NOT YET CONFIRMED: this version has been tested in a browser with stand-ins, not seen running inside Wallpaper Engine.
