# vpinball handoff (Faris Pin cab: tables, ROMs, altsound)

This repo is only a working directory; it holds no code. The real work lives elsewhere (see Where things live).
Last updated 2026-12-31.

## What this is
Day-to-day care of the Faris Pin virtual pinball cab (`eric@100.88.10.29`, Tailscale `vpinball`, cmd.exe shell):
installing tables and their files, ROM and altsound setup, Popper cleanup. Load the `vpin` skill before cab work and
`vpin-tables` for installs.

## Where things live (all committed and pushed unless noted)
- `~/.claude/skills/vpin-tables/`: `SKILL.md`, `tablesync.py` (runs ON the cab), `recorder.py`, `test_tablesync.py`,
  `LESSONS.md`, `TODO.md`. Repo `~/.claude` -> `ericfaris/claude`, main.
- `~/.claude/skills/vpin/`: cab reference skill.
- `apps/vpx109/app.json` (this repo): the launchpin tile for VPX 10.9; tested by `tests/test_app_manifest.py`
  (run with launchpin's venv: `~/projects/launchpin/.venv/bin/python -m pytest -q tests`).
- `~/.claude/skills/spike2-tables/`: SPIKE 2 / VPMU setup, update checker and cab-side installer (load it for any SPIKE 2 work).
- `~/projects/launchpin`: the launcher (kill list for Popper leftovers lives in `launchpin/launcher.py`).
- Uncommitted and not mine: `~/.claude/settings.json` model switch `opus` -> `sonnet`. User said to leave it.

## Install workflow (vpin-tables)
1. Files come from THIS machine's Downloads: `/mnt/c/Users/ericf/Downloads` (not the cab's Downloads).
2. Copy to `C:\temp\tableinbox` on the cab with scp (skip `desktop.ini`, `*.exe`, `*.msi`), run
   `tablesync.py plan --src C:\temp\tableinbox`, decide with the user, then `apply --src ... --select N,N --rom "Title=rom"`.
3. Empty the inbox after a successful apply. `apply` needs launcher mode `menu` and no Popper/VPX running.
4. Rules cards (`*help`, `*rules`, `Quick Rules`, `Table Rules`) are always installed to `POPMedia\Visual Pinball X\GameHelp`.
5. Run tests: `python3 -m unittest discover -s ~/.claude/skills/vpin-tables -p 'test_*.py'` (43 pass).

## State of the cab (2026-11-04)
- Installed this session: Scared Stiff VPW v1.1.1 (GameID 271, ss_15), World Cup Soccer VPW v1.5 (272, wcs_l2),
  Street Fighter II extras (pin2dmd altcolor, 2.1 .ini and .directb2s), rules cards for those three.
- Popper DB backup: `PUPBackup\20261103133304_PUPDatabase.db`.
- Altsound: VPinMAME 3.6.0.1227 supports G-Sound. Per-ROM `sound_mode` (registry
  `HKCU\Software\Freeware\Visual PinMame\<rom>`) must be 1 for altsound; 0 plays the ROM sound.
  Set to 1 for `gldneye` and `sfight2`; `ft_l5` was already 1. All other ROMs are still 0.
  Registry backups: `C:\vPinball\VisualPinball\gldneye-pinmame-backup.reg`, `sfight2-pinmame-backup.reg`.
- `sfight2.zip` ROM was missing on the cab; copied from local Downloads to `VPinMAME\roms` (626 KB, 6 files).
- Launcher deployed with `PinUpDisplay*` + `PinUpDOF.exe` in the Popper-leftover kill list (launchpin `d8bf8f3`).

## VPX 10.9 (beta) as a sibling of 10.8 (2026-12-12)
- Installed at `C:\vPinball\VisualPinball-10.9`: **RC5** (v10.9.0-7546-3c0fa80d6, swapped in 2026-12-29; standalone BGFX x64 zip, no
  Win32 editor; exe `VPinballX_BGFX64.exe`, a name no 10.8 exe shares). 10.8 and Popper are untouched.
  RC3 is kept in `VisualPinball-10.9-rc3`, RC2 in `-rc2`, Beta 2 in `-beta2` (junctions removed from all); ini backup
  `VPinballX.ini.pre-rc5.bak`. Roll back: rmdir the two junctions in `VisualPinball-10.9` (no /s), rename the folders, `mklink /J`
  `Music` and `User` again, restore the ini.
- RC5 fixes that matter here: a keyboard-hook crash during shutdown (RC3 left a `crash.dmp` on a hold-Exit, 2026-12-29 16:42), backglass
  sounds playing twice as loud, faster `core.vbs`.
- RC3 changes that matter here: AltSound and PUP stop when the game pauses or loses focus; scrambled PUP text fixed; the buy-in
  input is now "Extra Ball / Buy-In", default key `2` (was `B`).
- Upgrading: download the `VPinballX-<ver>-windows-x64-Release.zip` asset, check its sha256 against GitHub's digest, extract beside the old
  folder, swap names, recreate the two junctions, run `-v`. The `Plunger0`/`Nudge0` ini keys are unchanged in RC2 (only on-screen numbering is 1-based).
  RC2 removed `[Input] RawKeyboard`.
- The user no longer uses Popper (2026-12-30). Its Pinball item is hidden (`"hide": ["pinball"]` in `C:\launchpin\launcher.json`) and the 10.9 tile is first on the main menu (`"top": true`).
  Delete nothing of Popper's or 10.8's: 10.9 uses the same table, VPinMAME and PUP folders.
- Launched from launchpin, not Popper: program app `C:\launchpin\apps\vpx109\app.json` (source in this repo), tile
  "Visual Pinball 10.9" on the main menu, `lights.doflinx: keep`, no args = 10.9's own mini frontend. Hold-Exit kills it by exe.
- As first noted 2026-12-12 (since launched, tables play): startup wizard (displays, rotated 4K playfield, backglass, input, nudge), `Frontend.TableFolders`
  (set to `C:\vPinball\VisualPinball\Tables` to share the tables), DOF, backglass, DMD. The user must do the wizard at the cab.
- Settings live per version in `%APPDATA%\VPinballX\10.9` (imported from 10.8 on first run). ROMs/NVRAM/altsound: the PinMAME
  plugin falls back to the registered VPinMAME (`VisualPinball\VPinMAME`), so 10.8 and 10.9 share NVRAM and high scores.
- 10.9 bundles PinMAME, B2S and PUP as plugins; the cab's COM-based DOF/B2S/DMD route may need rework.
- Pointed at the 10.8 environment (2026-12-12), in `%APPDATA%\VPinballX\10.9\VPinballX.ini` (backup `VPinballX.ini.pre-edit.bak`;
  the ini was created by running `VPinballX_BGFX64.exe -v`, which imported 10.8's settings and texture caches):
  `[Frontend] TableFolders = C:\vPinball\VisualPinball\Tables`, `[Plugin.AltSound] Folder = ...\VPinMAME\altsound`,
  `[Plugin.PUP] PUPFolder = C:\vPinball\PinUPSystem`. `[Plugin.PinMAME] PinMAMEPath` was unset until 2026-12-29, now set to `...\VisualPinball\VPinMAME` (the SPIKE 2 VPX app requires it; same folder as the registered VPinMAME and its
  `HKCU\Software\Freeware\Visual PinMame\globals` folders, all in `VisualPinball\VPinMame`), so ROMs/NVRAM/cfg/hi are still shared.
  Junctions `VisualPinball-10.9\Music` and `\User` -> the 10.8 folders (10.9's legacy-layout fallback). Delete a junction with
  `rmdir` (no /s), never a recursive delete. Backglasses (`.directb2s`) sit beside the tables, so B2S finds them.
- Input (2026-12-12): 10.9 does NOT migrate 10.8 inputs (its changelog says to redefine them). The cab's Pinscape reports only 3 axes, and 10.9
  applies its Pinscape defaults only to boards with 6+ axes, so plunger/nudge got no mapping. Written by hand into `[Input]`
  (backup `VPinballX.ini.pre-input.bak`): keyboard `Mapping.*` = `Key;<SDL scancode>` (LShift 225, RShift 229, LCtrl 224, RCtrl 228,
  Enter 40, '1' 30, Esc 41 + Q 20 for exit, Credit1/2 = '4'/'5', Z/'/'/Space nudges, KP+/KP- volume), plunger =
  `Mapping.Plunger0.Position` Pinscape axis 514 (axis 3 of 10.8), nudge = `Mapping.Nudge0` type 2 (cabinet sensor), AccX 512, AccY 513, scale 9.80665.
  Pinscape joystick buttons from 10.8 (`joy*key`) are not mapped: the cab's buttons are keyboard keys. Not yet tested by the user.
- Plugins (2026-12-12), `[Plugin.*]` in the 10.9 ini (backup `VPinballX.ini.pre-plugins.bak`): 10.8's external pieces map to 10.9 plugins:
  VPinMAME -> PinMAME (registry fallback, nothing set); DmdDevice.ini pindmd3/COM4 -> `DMDUtil PinDMD3=1, PinDMD3Device=COM4`;
  altcolor (`.pal/.vni` and `.cRZ/.cROMc`) -> `Serum.SerumPath` and `VNI.VniPath` = `VPinMAME\altcolor`; altsound -> `AltSound.Folder`;
  PinUpPlayer -> `PUP.PUPFolder`; B2S server -> B2S plugin (backglass on ZOWIE LCD at 3840,0, set by the wizard); DirectOutput ->
  `DOF.DOFPath = C:\DirectOutput` plus junction `C:\DirectOutput\directoutputconfig` -> `Config` (libdof wants that folder name).
  Not verified: libdof driving the Teensy strips (COM5) and the Pinscape outputs, DOF contention with DOFLinx, the pinDMD3 port shared with launchpin.
  To back out one: set `Enable = 0` in its `[Plugin.X]`, or restore the `.bak`.
- Rotation (2026-12-12): the playfield display is landscape in Windows (launchpin rotates its own pages); tables rotate via their cabinet view
  (`vpinball.log`: "UI rotation 270"), but 10.9's wheel/setup UI ran in its default view ("UI rotation 0"). Tried
  `[TableOverride] ViewCabRotation = 270` (backup `VPinballX.ini.pre-rotation.bak`). If the wheel is still landscape, the frontend's view
  does not use TableOverride: look at `LiveUI::NewFrame` "UI rotation" log lines and FrontendUI's view setup. Do NOT rotate the Windows display (breaks launchpin/Popper).
- Plugin enable (2026-12-12): DMDUtil and DOF are OFF by default in 10.9 ("found but is disabled" in the log), so their settings did nothing
  until `[Plugin.DMDUtil] Enable = 1` and `[Plugin.DOF] Enable = 1` were set (backup `VPinballX.ini.pre-enable.bak`).
- Focus (2026-12-12): the wheel ignored the flippers because 10.9's window never got keyboard focus (no "Playfield window gained focus" in
  `vpinball.log`; launchpin starts programs from a background process). The tile now runs `apps\vpx109\run.cmd`, which starts 10.9 and
  `focus.ps1` (brings the window to the foreground). `lp-shot` also steals focus, so don't judge input right after a screenshot.
- Performance (2026-12-12): the table felt sluggish with a trailing ball (log: input latency fine). Set `[Player] SyncMode = 3` (frame pacing, 10.9's
  recommendation) and `ForceMotionBlurOff = 1` (backup `VPinballX.ini.pre-perf.bak`). If still slow: GTX 1660 Ti at 3840x2160 with FXAA=3,
  DynamicAO=1, SSRefl=1, PFReflection=5; turn off DynamicAO/SSRefl and lower FXAA next. Sound was silent only because the cab was muted (Front Row).
  Step 2 (still sluggish after step 1): `DynamicAO=0`, `SSRefl=0`, `FXAA=1`, `ShowFPS=1` (backup `VPinballX.ini.pre-perf2.bak`); `ShowFPS` turned back off (2026-12-13).
  Step 3: Street Fighter II (654 MB table) was the sluggish one (Batman 66 fine): sampled GPU 97% busy, 5.7 of 6 GB VRAM, CPU 14% (i5-3570, GTX 1660 Ti 6 GB) = GPU/VRAM bound. Set `CompressTextures=1`, `AAFactor=0.75` (backup `VPinballX.ini.pre-perf3.bak`).
  Sampler: scheduled task `lp-sample` (C:\Users\Eric\sample.ps1) writes `C:\temp\vpx-sample.csv` (CPU, GPU, VRAM, 10.9 process) while a table runs.
- Wheel art (2026-12-12): 10.9 reads `(Wheel) <table basename>.<png|apng|webp|jpg>` from a `medias` folder beside the tables. Copied Popper's
  `POPMedia\Visual Pinball X\Wheel\<basename>.*` (same names as the .vpx files) into `Tables\medias\` for 100 of 109 tables (copies, Popper
  untouched). No Popper wheel for: Batman (Data East) x2, JP's physics/elasticity tests, Nudge Test, Screen Size Calibration, Watchmen, World Cup Soccer VPW v1.5.
  Update 2026-12-13: found art in `C:\vPinball\WheelArt` for 3 of the 9 (`batman-data-east_wheel-2026_ByPM.png` for both Batman (Data East) tables, `worldcup-1994_wheel-2026_ByPM.png` for World Cup Soccer), copied to `medias` and Popper's Wheel folder (BW Mod is not in Popper). Still no wheel: Watchmen, JP's three physics tests, Nudge Test and Calibration, Screen Size Calibration. NB `tablesync.py wheel` mis-matches Batman (Data East) to `batman66_wheel` (wrong table): check matches by eye.
  Watchmen wheel (2026-12-13): generated with Ideogram 4.5 (2 candidates, medium, 12 credits; balance 2112 after), option 1 installed in `medias` and Popper's Wheel folder; option 2 not installed. Prompt: chrome-ring wheel, bloodied smiley badge, clock, Rorschach blot, rooftops, text WATCHMEN, transparent background.
  New tables installed via vpin-tables do NOT get a 10.9 wheel automatically (copy it by hand or extend the skill). Other Popper media map the
  same way: PlayField->(Playfield), BackGlass->(Backglass), Topper->(Topper), GameHelp->(GameHelp) (rules cards), GameInfo->(GameInfo), Loading->(Loading), Audio->(Audio), AudioLaunch->(AudioLaunch).
- Medias beyond wheels (2026-12-12): also copied Popper Playfield (86 tables), Backglass (90), GameHelp (77), GameInfo (73), Audio (75), AudioLaunch (21)
  into `Tables\medias\` (531 files, 1.4 GB total). Not mirrored: DMD, Menu, Other1/2 (no 10.9 type); Topper and Loading have nothing usable in Popper.
  The `vpin-tables` skill now mirrors Popper media into `medias` after every `apply`/`wheel`; `tablesync.py medias` re-syncs on demand (never overwrites).
- Upstream docs summary: `docs/VPX-10.9-BETA2-REFERENCE.md` (index, file search order, frontend media/capture/themes, settings).
- 10.9 beta 2 reference: docs at https://github.com/vpinball/vpinball/tree/v10.9.0-7328-01908a0fb/docs (Frontend.md = settings, media, themes, jukebox;
  FileLayout.md = file search order; Command Line.md; Latency.md; Upgrading Table 10.9.0.md). Frontend.TableAudio and LaunchAudio default ON (so copied
  (Audio)/(AudioLaunch) files play without a setting change); jukebox mode starts after Frontend.JukeboxIdleDelay=120 s idle and cycles random tables with media.
- Captured with 10.9's `-CaptureAttract` (2026-12-13, via scheduled task `lp-capture` running `C:\temp\cap.ps1`, ~2 min/table): 23 playfield + 13 backglass `.f4v` into `Tables\medias\` for every table that lacked one (playfield 1080x1920 cabinet view, 600 frames max, veryfast). Every table now has a playfield video. Tables with no backglass render nothing there (physics/calibration tests, Batman BW Mod). A 10-minute kill left 10.7 GB of `.qoi` frames: set `workDir`, give the process a long timeout (>=25 min), and never kill it mid-encode.
- Cabinet window view (2026-12-13, CONFIRMED by user and screenshot: table fills the screen, natural perspective): `[Player] ScreenWidth=94.12 ScreenHeight=52.94 ScreenInclination=11 ScreenPlayerX/Y/Z=0/30.48/83.82 (user gave 12 and 33 in inches; fixed to cm 2026-12-13, backup .pre-eyecm.bak) CabinetAutofitMode=1` (Fit Table) and `[TableOverride] ViewCabMode=2` (window). `ViewCabRotation=270` kept. Values from the user (Acer ET430K visible area, tilt 11 deg, eyes 0/12/33 in); enum values for ViewCabMode (0 legacy, 1 camera, 2 window) and AutofitMode (0 manual, 1 fit table, 2 fit screen) are from memory of 10.8 and the docs' option order, unverified. Backup `VPinballX.ini.pre-window.bak` restores the old view (blank ViewCabMode/AutofitMode, screen 0, Z 70). Tune live with F12 > Cabinet Settings / Point Of View.
- Simulated plumb tilt ON (2026-12-13): `[Player] SimulatedPlumb=1` (threshold raised 4 to 6 deg 2026-12-13 because it tilted too easily, damping default 20%; the cab has no physical plumb). Backup `.pre-plumb.bak`. Nudge/plunger input itself still unverified in 10.9: test with the 'Nudge Test and Calibration' table; tune threshold/damping/nudge strength in game (F12 > Nudge & Tilt).
- Utility tables hidden from the 10.9 wheel (2026-12-13): moved JP's Arcade Physics v3.01, JP's VPX7 Elasticity_Test, JP's VPX7 Rev3 Elasticity_Test, Nudge Test and Calibration, Screen Size Calibration (each .vpx + its captured `(Playfield)` video) from `VisualPinball\Tables` to `VisualPinball\TablesUtility` (outside the scanned folder; same layout, `medias` subfolder). To play one, run `VPinballX_BGFX64.exe -Play <path>` or move it back. None were in Popper's database. The 10.9 tag filter can only SHOW tagged tables, so tags can't hide tables. Watchmen stays (real table, no wheel art yet).
- Open: whether the AC/DC video still shows on tables after the capture (unverified; user to check).
- Unverified until a table is played: altcolor/serum (`VPinMAME\altcolor` has no 10.9 setting), `.info`/medias, DOF, DMD.

## SPIKE 2 tables (2026-12-31): 11 games installed and playing, Deadpool nearly
- **Added 2026-12-31:** The Beatles, Black Knight Sword of Rage LE, Star Wars LE, Dungeons and Dragons LE (all ready-made VPMU tables), each with ROM set, `.ini`, `.nix`, wheel,
  tag `SPIKE 2`, maker/year, Free Play on, and a DOF row from `dof_rows.py`. In play: 100% speed, 58-60 fps, no script errors, 0-2 sound dropouts a minute (more while loading).
  Game sound, LUFS (volume): Beatles -41.6 (18), Black Knight -40.7 (about 18), Star Wars -40.2 (18, unchanged), D&D -40.9 (21).
- **Deadpool Pro: installed, not finished** (ROM set `dpool_116`, tagged, Free Play on; 100% speed, 59 fps, GPU 35%, no errors). The cab went off the network at about 01:19 on 2026-12-31
  during its second sound measurement; cause unknown (Tailscale and LAN both gone). `why.ps1` (in `C:\temp\spike2` if it got there) prints the Windows logs around it. Read them before starting a table.
  Left to do: find the cause; game volume (was 13 = -44.7 LUFS, five steps up sent but maybe not saved; target about -40); preview videos (`cabtest.sh record`);
  `fpsset.ps1 0` (the frame-rate text is ON); delete the Pro card copy in `C:\temp\spike2\cards` (ask).
- Mandalorian's two spinners pulsed the shaker (E124, E136) through `PadDOF`; muted in its `.vbs` 2026-12-31 (old copy in `C:\vPinball\sound-backup-20261230\scripts`). Not played since.
- Downloads also holds original tables for Jaws, Guardians, Metallica, Munsters (Pro), Jurassic Park and Turtles. They need their cards and a conversion; not asked for yet.
- Card copies on the cab were deleted 2026-12-31 (user agreed); the originals are in this PC's Downloads.
- The rest of this section is about the first seven.
- Goal from the user: all SPIKE 2 tables set up and verified running smoothly on the cab. Method, tools and per-game table list: `spike2-tables` skill.
- In `VisualPinball\Tables`, each `... VPMU.vpx` with `.ini` (LCD fullscreen on the backglass, PuP off) and `.nix`: Iron Maiden LE, Batman 66 LE, Elvira House of
  Horrors LE, King Kong Premium, Godzilla LE, Mandalorian LE, Foo Fighters LE. Free Play is on. `.vbs` beside Iron Maiden, Batman and Mandalorian
  (gear/shaker events muted) and Godzilla (its DOF name pointed away from the 1998 Sega game). Originals are kept unchanged.
- Measured on RC5 (2026-12-29): all seven at 100% game speed and 59-60 fps, clean exits, no errors (Mandalorian's log has harmless picture-size warnings).
  King Kong needs its own lighter settings for that: `PFReflection = 3`, `AAFactor = 0.6` (`[Player]`) and `Refraction_Probe_Setting = 1` in its `.ini`.
  Without the `AAFactor` change it drew 53-60 fps (GPU up to 89%); with it 59-60 fps (GPU up to 65%). Reflections and refraction barely mattered.
- **DOF:** rows for `ehoh_113h`, `kkong_103h`, `godzilla_117h`, `ff_106h` added to `C:\DirectOutput\Config\directoutputconfig51.ini` and `30.ini` by the skill's
  `dof_rows.py` (backups `*.pre-spike2.bak`). A DOF Config Tool update removes them: run it again.
- Foo Fighters' plunger pulls back slowly: the plunger button needs about 4 s, or use the action button.
- For the user to judge at the cab: sound, flipper feel, that each knocker matches its side.
- Card copies on the cab were deleted 2026-12-29 (user agreed); the originals stay in this PC's Downloads.
- Installed: SPIKE 2 VPX app 1.0.1, VPMU 1.4.6 (user folder; tools and `patcher` in `C:\vPinball\VPMU`; survives VPX swaps).
- `apps/vpx109/run.cmd` plays the table named in `C:\temp\vpx109-play.txt` once, then deletes it; without that file it opens the wheel as before.
- `lp-keys`, `lp-shotq` and `lp-rec` are tasks on the cab (key presses, quiet screenshots, screen recording). Their scripts are in the skill's `remote/`.
- Checked on RC5 (2026-12-29): all seven show on the 10.9 wheel with wheel, playfield and backglass media; an ordinary table (Batman The Dark Knight) starts from
  the wheel, begins a game and exits cleanly.
- Wheel pictures: all seven have one in `Tables\medias`. Foo Fighters' was made from the table's own art (preview: https://claude.ai/artifact/F579b4N5CwSusL7vsCouds).
- The games to play end in `VPMU`. The original Iron Maiden and Batman 66 tables are on the wheel too. The original Godzilla and Foo Fighters (only the source for the
  conversions; needed again to redo them) were moved to `C:\vPinball\VisualPinball\SPIKE2-originals` on 2026-12-29, as the user asked.

### Sound and performance pass (2026-12-30)
- All seven measured digitally in play. Before: game sound -40.4 to -51.1 LUFS (King Kong and Godzilla quietest), Godzilla's mechanical sounds ~11 dB under the rest.
  After: game sound -40.1 to -42.5. All at 100% speed, ~58-59 fps, no script errors; the only sound dropouts are 2-3 at boot.
- Changed: coin-door volume King Kong 10 -> 21, Godzilla 10 -> 16, Foo Fighters +4, Batman +3, Elvira +2, Mandalorian +1, Iron Maiden as it was;
  Godzilla's and Batman's `.vbs` (details in the skill's Sound balance section). VPX's global settings are unchanged.
- Undo: `C:\vPinball\sound-backup-20261230\scripts` has the old scripts and `.ini` files. Its `.nv` files were copied after King Kong went to 15; the others are original.
- Windows power plan: CPU minimum 100%, USB selective suspend off, PCIe power saving off (old plan: `C:\vPinball\power-plan-before-20261230.txt`).
- VPMU 1.4.6 installed (backup in `%APPDATA%\VPinballX\10.9\vpmu-backup`). SPIKE 2 VPX app 1.1.0 came out 2026-12-30; the cab still has 1.0.1. It only matters for
  launches from the app: side strips for Batman, Iron Maiden and Mandalorian. The upstream guide edits are not reviewed yet.
- Not judged by ear yet: the user should say whether the game or the mechanics should be louder overall.

### Wheel filter (2026-12-30)
- All the SPIKE 2 tables carry the tag `SPIKE 2` (a small `.info` beside each). Filter: menu > Table > Table Navigation > by tag.
- VPX reads maker, year, tags and favorites only from `.info`, and counts plays only where that file exists. All 111 tables have one since 2026-12-30,
  with maker and year from the file name (`vpin-tables` skill, `table_info.py`; run it after installing tables). Fan-made tables have the maker `Original`.

### Preview videos
Filmed live with the skill's `cabtest.sh record "<table>"` into `Tables\medias` (`(Playfield)`/`(Backglass)` `.mp4`, 20 s of attract mode). VPX's own capture can't do
these games (it fast-forwards the table, the game boots in real time). `ShowFPS` is back to 0.

## Open items (priority order)
0a. SPIKE 2, user at the cab: play each game and judge the new sound balance (Godzilla and King Kong changed most), flipper feel and that each knocker matches its side.
0b. Older preview videos (user said yes, 2026-12-29): 15 of the 18 `(Playfield) *.f4v` that VPX's own capture made on 2026-12-13 play small and sideways on the wheel.
    Being filmed again live since 19:16, about 3 min each, from the session that wrote this (it stops if someone plays or the session closes). Each old
    file moves to `C:\vPinball\VisualPinball\old-previews` once its table is filmed. **Whatever `(Playfield) *.f4v` is still in `Tables\medias` is still to do**, except Scared Stiff,
    Street Fighter II and World Cup Soccer, which are fine. To finish, per table, with the launcher in menu mode:
    `WAIT=70 TYPES=Playfield ASIDE='C:\vPinball\VisualPinball\old-previews' ~/.claude/skills/spike2-tables/cabtest.sh record "<table name without .vpx>"`.
    The new videos aren't checked yet: look at a frame of each (loaded table, lights on, no loading screen; raise `WAIT` if not).
0. User's general 10.9 check at the cab: buttons, plunger, nudge, DOF, backglass, DMD, music.
1. User to test: Goldeneye and Street Fighter II should now play altsound; SF2 should now run with the ROM present.
   If altsound still doesn't play, read `Tables\altsound.log` on the cab.
2. User to confirm the Popper-exit fix: after exiting a table, `tasklist` should show no PinUp* except PinVol-unrelated
   items. Any other survivor goes in `POPPER_LEFTOVERS` (never widen to `pin*`, it kills PinVol).
3. Decision pending: replace Knorr 1.4 World Cup Soccer with VPW v1.5? Would mean deleting Popper row 165, its playlist
   entry and the two Knorr files (`.vpx`, `.directb2s`). The installer cannot delete; do it by hand, back up the DB first,
   and only on explicit go-ahead. Both versions are currently in the playlist.
4. One sample missing from Goldeneye's pack: `0xFD8A-unlabeled_xadra_g.ogg` (listed in g-sound.csv).
5. Other ROMs with an altsound pack but `sound_mode = 0`: ask before changing any.
6. Pull cab-side `recordstart.bat` and the DMD settings into the vpin-tables skill folder (not versioned yet).
7. DMD recording still doesn't work (see the skill's DMD section).

## Decisions that may be revisited
- Source of installs is the local Downloads, not the cab's; the cab's own Downloads is no longer read.
- Rules cards are installed automatically; a plain `<table>.png` is not treated as one.

## Gotchas
- Sound wiring (user confirmed with Swarmfall's check screen, 2026-12-30): USB 7.1 card -> three amps. Front jack = backglass speakers, Rear = back of playfield, Side = front of playfield.
- Sound levels (2026-12-30): amps set by the user with Windows at 45%; loudness is the cab's dial. ThumpSSF works again (Equalizer APO on endpoint `05629e09`; `config.txt` includes only `ThumpSSF.txt`).
  If the card gets a new endpoint (other USB port, driver reinstall), rerun EQ APO's `Configurator.exe` and restart. Backup of the settings before this: `C:\vPinball\sound-backup-20261230`.
- 10.9's in-game menu opens with both MagnaSaves together or F12 (2026-12-30: `[Input] Mapping.InGameUI = Key;69|Key;224&Key;228`; `|` = or, `&` = together; backup `VPinballX.ini.pre-menubutton.bak`). Not yet tried by the user.
- Per-table volume in 10.9: in a table, open that menu > Sound Settings, change Backglass/Playfield Volume, Start saves, choose "Save as Table Override" (goes in `<table>.ini`). MagnaSaves move, flippers change; the plunger button resets the page to defaults.
  **That reset also sets `Sound3D` to 0 (stereo: no exciters, no thump).** It happened 2026-12-30 and was saved globally; `Sound3D = 5` put back by hand. Check that line first if the playfield goes quiet.
  Frontend settings can lose `TableFolders` the same way ("No table to display"): it must be `C:\vPinball\VisualPinball\Tables`. Close 10.9 before editing the ini. Backup: `.pre-folderfix.bak`.
  Both volumes are already at 99-100%, so they only go down; a quiet table's "Audio Source Levels" go up to 200%.
- 10.9 sound settings for this cab: `Sound3D = 5`, both devices the USB card, `SoundDeviceHaptic` empty. The haptic output is a second copy of the playfield sounds for a separate card; on this card it played them through the backglass speakers (turned off 2026-12-30).
- Playfield front/back: the user says the exciters are set up correctly (2026-12-30), so leave the plugs alone. Only if flippers are ever felt at the wrong end: VPX's `Sound3D = 5` sends the player's end to
  channels 5/6 (Rear) and the far end to 7/8 (Side) (`src/audio/MixNode.cpp`, RC5), the reverse of the jack note above; Swarmfall has a `swapexciters` switch.
- No sound at all: check that no cable is in the card's Line In jack (the front playfield amp's was, 2026-12-29), then unplug and replug the card's USB. 
- Never edit `tablesync.py` with a scripted slice-replace: use exact `count==1` asserts. The skill folder was untracked
  once; a bad edit deleted 190 lines and was recovered from `~/.claude/file-history/<session>/<hash>@vN`.
- Check mode before any launcher restart (`curl.exe -s http://127.0.0.1:8755/api/state`); a restart drops what the user is doing.
- `taskkill /im` wildcards really match. In cmd over ssh, `;` is not a separator.
- Run the cab's Python by full path; `python` is not on PATH.
- Commit messages for the user's repos: no `Co-Authored-By` lines (a trailer slipped into `1800a58` before this was caught; fixing it needs a force-push, which is not allowed).
