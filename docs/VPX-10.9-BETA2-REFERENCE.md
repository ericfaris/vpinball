# VPX 10.9.0 Beta 2: documentation reference

Summary of the upstream docs for release `v10.9.0-7328-01908a0fb` (Beta 2, published 2026-12-12).
Source: https://github.com/vpinball/vpinball/tree/v10.9.0-7328-01908a0fb/docs
(raw files: `https://raw.githubusercontent.com/vpinball/vpinball/v10.9.0-7328-01908a0fb/docs/<file>`; URL-encode spaces).
Cab-specific wiring is in `HANDOFF.md`; this file is the upstream knowledge only.
"Read" = read in full or in substantial part when this was written; "Not read" = only listed, open it when needed.

## Index of the upstream docs

| File | Topic | Status |
|---|---|---|
| README.md | Table of contents for the docs | Read |
| Frontend.md | The mini frontend: wheel, media, capture, settings, themes, jukebox | Read (settings, media, navigation, theme element list) |
| FileLayout.md | Where VPX and plugins look for companion files | Read (search order, `medias` rules) |
| Command Line.md | Command line options, `-CaptureAttract` JSON spec | Read |
| Build Differences.md | BGFX vs DX9 vs OpenGL flavors, download names | Read |
| Latency.md | Input / physics / visual latency, how to measure | Read |
| Upgrading Table 10.9.0.md | What changes for tables: inputs, VR, motion blur, light radius, physics profile | Read (inputs, motion blur, physics profile) |
| LiveUI.md | The live editor and in-game tweak UI | Skimmed |
| Hotkeys.txt | Editor and in-game keys | Skimmed |
| Changelog.txt | Full change list (195 KB) | Searched for frontend/media/sync notes |
| View Setup.md, Lights.md, Stereo.md, VR.md, Mobile.md | Display views, lights, 3D stereo, VR/XR, mobile | Not read |
| Accelerometer / Plunger Velocity Input guides and tech notes, Open Pinball Device User Guide.md | Cab input devices | Not read: open these for plunger/nudge tuning |
| VPZ File Format.md | Table pack format | Not read |
| Script API Reference.md, Scripts.txt, CommandReference.txt, Changelog_Scripts.txt | Scripting | Not read |
| Upgrading Table 10.8.md, PhysicValues.txt, PhysicsPM5.txt, RegistryKeys.txt, JP's physics files, PDFs, the two calibration .vpx tables | Older upgrade notes, physics tuning | Not read |

## Flavors and downloads (Build Differences.md)
- **BGFX** is the 10.9 flavor to use: Vulkan/Metal/DX11/GL backends, VR/AR (OpenXR), HDR on DX11, variable refresh rate, better texture compression, multithreaded engine (render decoupled from gameplay, low stable input latency), extra output windows (DMD, score).
- Cross-platform (unqualified) packages include the frontend and the player. **No Win32 editor** in them.
- `Legacy_BGFX`, `Legacy_GL`, `Legacy_DX9` packages are the Windows editor builds (editor started with `-WinEdit`). GL and DX9 are deprecated; OpenVR was removed (VR is OpenXR on BGFX).
- This cab: standalone BGFX x64, `VPinballX_BGFX64.exe`.

## Command line (Command Line.md)
- No command = frontend. `-v` prints the version (also creates the 10.9 ini from 10.8 on first run).
- `-Play <file>`, `-Edit`, `-WinEdit` (legacy editor build), `-LiveEdit <file>`, `-Pov`, `-PovEdit`, `-Audit`, `-ExtractVBS`, `-Convert <src> <dst>` (.vpx <-> VPZ pack).
- `-PrefPath <dir>` custom preferences folder; `-Ini <file>` custom settings file; `-TableIni <file>` table settings (with a table command); `-c1`..`-c9` custom params for scripts (`GetCustomParam`).
- `-LessCPUthreads` limits parallelism. `-Minimized`/`-ExtMinimized` are deprecated.
- `-CaptureAttract <spec.json>` records attract media (this is what the frontend's "Capture media" uses). Spec keys: `version` (1), `table`, `mode` (`video`|`still`), `startupWaitSeconds` (default 30), `playfieldViewMode` (`default|desktop|cabinet|fullSingleScreen`), `hide`, `skipEmptyAncillaryDisplays`, `progressEvents` (prints `VPXCAPTURE {json}` lines), `workDir`, `video.{fps,maxFrames,trimToLoop,output(f4v|qoi-sequence),crf,preset}`, and `displays[]` (`id` = playfield|backglass|scoreview|topper, optional `width`+`height`, `file` `.f4v`/`.webp`). Unlisted displays are off.

## File search order (FileLayout.md)
Folder-per-table logic, for the table, plugins and VPX itself:
1. beside the table, named like the played table file;
2. beside the table, named like the folder containing the table;
3. a legacy folder (each component defines its own: for this cab, the 10.8 install under `C:\vPinball\VisualPinball`).
Game-driven content (colorization, PUP videos) is keyed by a controller id `namespace::gameId` (e.g. `pinmame::afm_113`) and plugins try `base/namespace/gameId/...` first.
- Settings: global `VPinballX.ini` per minor version in the preferences folder (`%APPDATA%\VPinballX\10.9`), plus an optional per-table override `<table>.ini` (or `<folder>.ini`); a profile name makes `<table><profile>.ini` win.
- Per-table subfolders VPX/plugins read: `altsound/`, `pinmame/` (roms, nvram, cfg), `music/`, `cache/<table>/` (compressed textures, `used_textures.xml`, `last_played`), `autosave/`, and companion files (`.directb2s`, `.pov`, `.vbs`, `.nix`, `.info`).
- **Frontend media** (guideline, not enforced by VPX): `medias/(Type) <name>.<ext>`.

## Mini frontend (Frontend.md)
**Scan and catalog**
- Scans `Frontend.TableFolders` (semicolon list, recursive) for `.vpx`, `.vpz` and VPZ folder packs, plus `.info` files and medias. A cache (`table-catalog.cache`) shows the previous scan instantly, then rescans asynchronously. Folders are watched; "Rescan tables" in the Table menu forces it.
- Per-table texture caches live under the scanned folders (`cache/<table>`); `Frontend.CacheDiscardStale` (default on) removes caches of tables that are gone; `Frontend.TextureCacheLimit` keeps only the N most recent.

**Media**
- Every `(Type) name.ext` in a `medias` folder is a slot, type matched case-insensitively. Stills (png/jpg/webp), animated (apng) or video (mp4/mkv/webm/avi/mov/mpg/m4v/f4v/wmv/flv; FFmpeg libs loaded lazily). Videos play muted and loop. If a type has a still and an animation, the animation wins.
- Types starting with `Audio` hold audio (mp3/ogg/opus/wav/flac). `Frontend.TableAudio` (default **on**) loops the selected table's `(Audio)` after the selection rests; `Frontend.LaunchAudio` (default **on**) plays `(AudioLaunch)` once on launch. `Frontend.TableAudioVolume` is a percent of the backglass volume.
- Conventional types: Playfield, Backglass, ScoreView, Topper, Other, RealDMD, RealColorDMD, Wheel, GameHelp, GameInfo, Loading, Logo.
- Theme fallbacks: a Playfield media falls back to the Backglass when the table has none; a blurred Backglass falls back to the Playfield. Nothing documents falling back to another table's media. (We saw some tables showing the AC/DC video; see HANDOFF open items.)
- "Manage Media" lists a table's discovered media and deletes them (second press confirms; files shared by loose tables are flagged).

**Media capture**
- Table menu "Capture media", or Settings > Media capture > "Capture all missing medias" (every catalog table, for each enabled display lacking a media of that type). Runs the table in attract mode and writes `(Playfield|Backglass|ScoreView|Topper) <table>.f4v` (video) or `.webp` (still) into the table's `medias` folder, replacing a same-named file. Exit cancels the batch.
- Settings: `CaptureMode` (0 video, 1 still), `CaptureStartupWait` (30 s), `CaptureVideoLength` (30 s max; attract-loop detection may shorten), `CaptureVideoFPS` (30), `CaptureVideoCRF` (20), `CaptureVideoPreset` (0 ultrafast .. 8 veryslow, default 5), `CapturePlayfieldViewMode` (0 table default, 1 desktop, 2 cabinet, 3 full single screen), `Capture<Display>Enabled` (playfield on; backglass, score view, topper off), `Capture<Display>Width/Height` (0 = output size).

**Navigation and menus**
- Wheel: flipper buttons, UI navigation actions, arrow keys, touch drag. Confirm (Start, Enter, Space) or the in-game UI toggle opens the chrome on the **Table** page; the launch-ball button plays the selected table directly. Exit steps back out of modals, then quits the app.
- Chrome tabs: Games, Table, Settings, Plugins, About, Quit. Table page: Play, Edit in live editor, Table Info (`.info`: title, description, manufacturer, year, authors, rating, favorite, tags), Manage Media, Rescan tables, Enter/Exit VR (XR builds).
- Filter/sort: `NavFilter` (none/favorites/tag/manufacturer/year), `NavSort` (title/year/manufacturer/last played/play count), `NavSortAscending`. The last selection is kept in `Frontend.LastTable`.
- **Jukebox (attract) mode**: starts after `Frontend.JukeboxIdleDelay` seconds idle (default 120; 0 disables), shows a random table with media every `JukeboxTablePeriod` s (10); tables without playfield/backglass/instruction media are skipped; `JukeboxHideOverlays` hides the theme overlay.
- Layout adapts to the setup: cabinet (media broadcast to the other displays), desktop, full single screen/mobile (touch), XR.

**Themes**
- `Frontend.Theme` (folder name; empty = `base`), `Frontend.ThemeFolders`. A theme is a YAML `layout.yaml` (plus `layout-9x16.yaml` for portrait) drawing, in order, elements: `media` (still/animated/video/sound; `source` = `theme-file:<file>` or `table-type:<Type>`; `rect`, `fit` contain|cover, `blur`, `rotation` (degrees or `auto`), `start-trigger`/`stop-trigger` from show/none/nav-left/nav-right/nav-cat-left/nav-cat-right, `attract: true` for jukebox), markdown text with table placeholders (`{title}`, `{manufacturer}`, `{year}`, `{playcount}` ...), the wheel band, and a scrolling table list. Not read in detail: open Frontend.md "Themes" before authoring one.

## Settings and behaviors that matter on the cab
- Input is rewritten in 10.9: **buttons, keys and joystick must be redefined** (not migrated). Mapping strings, nudge and plunger sensor config are in `HANDOFF.md`.
- Windows keyboard is read as raw input (lower latency); disable "Raw Keyboard Input" if key remappers (AutoHotkey, external frontends) misbehave.
- Sync modes (`Player.SyncMode`): 0 none, 1 vsync, 2 adaptive vsync (late frames shown immediately), 3 frame pacing (what the cab uses). Motion blur is new (replaces the old fake ball trails); `ForceMotionBlurOff` turns it off.
- Latency (Latency.md): input is polled continuously (<1 ms target) and the engine runs at 1 ms steps; **F11 during play shows average/max input latency**. PinMAME and physics stay within 0.5 ms; FastFlips skips the emulated CPU round trip. Ball positions are rendered predicted to display time. Measure visual latency with PresentMon (`PresentMode` should read "Hardware: Independent Flip" in a full-screen window). Use the TV's game mode.
- Output windows: extra windows for DMD/score/backglass are part of BGFX; the `Player.BGSet` setting (e.g. FSS) selects the view set.

## Table-author changes in 10.9 (Upgrading Table 10.9.0.md)
- Tables stay backward compatible. New per-table **Physics Profile**: `10.8` (old behavior incl. bugs; used by tables saved earlier) vs `10.9` (corrected contacts, friction, flippers using real inertia, gates/spinners, trigger/kicker events, ball-ball restitution 0.9). Changing it opens a conversion wizard in the editors; script-set `Gate.TwoWay`, trigger timing and flipper tuning may need a check.
- New light property **Light Radius** (spot size on balls, soft raytraced ball shadows); old tables get a value derived from the previous ball reflections.
- VR/XR needs room and cabinet parts in part groups with a space reference (Inherit/Playfield/Room).
- Ball trails are deprecated in favor of the global motion blur.

## Live editor (LiveUI.md, skimmed)
Tweak mode (while playing; `F7` or the in-game UI) edits a played copy with a Startup and a Live state per property; edit mode (`-LiveEdit`, or `-Edit` where there is no Win32 editor) edits a table directly. Workspaces: Layout, Library, Scripting, Backdrop, Blueprint. The outliner filter takes `t:` (type), `m:` (material), `n:` (name) prefixes. The docs call it "very new and very incomplete".

## Refreshing this file
Pull the raw docs for the tag above (or a newer tag) into a scratch folder, diff against this summary, and update the "Read / Not read" table. The stable release will change this file's version header.
