# Lessons

## 2026-12-12: VPX 10.9 beta beside 10.8, run from launchpin (not Popper)
- 10.9 is a sibling install (`C:\vPinball\VisualPinball-10.9`, exe `VPinballX_BGFX64.exe`), a launchpin `program` app (`apps/vpx109`). Settings
  live per version in `%APPDATA%\VPinballX\10.9`; running `-v` once creates the ini by importing 10.8's. Edit it only while 10.9 is closed.
- 10.8's externals map to 10.9 plugins, which are OFF by default for DMDUtil and DOF ("found but is disabled" in `vpinball.log`): set `Enable = 1`.
- 10.9 does not migrate inputs; mappings are `Key;<SDL scancode>` and Pinscape axes are only auto-mapped with 6+ axes (the cab reports 3).
- A program started by launchpin (background process) gets no keyboard focus: the taskbar shows and buttons do nothing. `run.cmd` + `focus.ps1` fix it.
  `lp-shot` also steals focus, so don't judge input right after a screenshot.
- Wheel/setup UI rotation follows the view setup; `[TableOverride] ViewCabRotation = 270` rotated it. Don't rotate the Windows display.
- Sluggish = measure first: a sampler (CPU/GPU/VRAM via nvidia-smi) showed GPU 97% and 5.7/6 GB VRAM on the 654 MB Street Fighter II table.
  `CompressTextures=1` + `AAFactor=0.75` fixed it (user confirmed: "feels so much better"). Log "flip latency" lines rule input lag in or out.
  Heavy tables (Street Fighter II, 654 MB) are the canary: on this cab (GTX 1660 Ti 6 GB, 4K) 10.9 needs texture compression and a render
  scale below 1.0; motion blur off and frame pacing (`SyncMode=3`) removed the trailing ball but not the skipping. Order that worked:
  motion blur/sync first, then measure, then VRAM/resolution (AO, reflections and FXAA changes alone did not fix it).
- "No sound" was the cab muted by the Front Row app, not 10.9: ask about the obvious state before reading logs.
- Gotcha: scratch files written with a relative path landed in the repo (shell cwd resets between calls); `git add -A` committed them. Use absolute paths.

## 2026-12-13: 10.9 media capture from SSH
- `-CaptureAttract <spec.json>` works headless from an interactive scheduled task (SSH is session 0). 4K playfield takes >10 min (capture + encode on the i5-3570); 1080x1920, `veryfast`, `maxFrames 600` takes ~2 min. Killing it mid-encode leaves thousands of `.qoi` frames beside the output; set `workDir`, not the medias folder.
- A wildcard like `(Playfield) <name>.*` also matches temp leftovers (`.capturetmp.f4v`, `_00001.qoi`): filter by real media extensions when asking "does this table have a video".
- I misreported a table as pending because I read the monitor events instead of the log; check the log before correcting the user.

## 2026-12-29: SPIKE 2 / VPMU groundwork
- VPMU goes in `%APPDATA%\VPinballX\10.9`, not the program folder: our RC upgrades swap that folder. Confirmed loading in RC3's log.
- Setting `PinMAMEPath` to the registered VPinMAME folder is safe: read the plugin source, it only skips the registry lookup.
- launchpin program tiles: start with `/api/game?i=N`; `/api/open` is top-level items only and `/api/app/exit` doesn't stop them.
- VPUniverse returns 403 to fetches; use search results for discovery and have the user download.
- Check the emulator's issues for this CPU class before promising performance (VPMU issue 35).
- Test through the launcher's tile, not by starting VPX directly: the chooser's Edge pages cost ~1.4 cores and only the tile closes them (95% vs 100% speed).
- WSL couldn't reach the cab's LAN address: the `study` app's Docker network covers 192.168.64.0/20. ssh through a Windows `node.exe` relay gives 11 MB/s vs 2 over Tailscale.
- A converted table still fires its original DOF events, gear motor and shaker included, and loads its old PuP pack: mute and disable them per table.
- Stale screenshots fooled two checks (a 24 MB PNG takes over 8 s to save under load): delete the marker first and wait for a new one.
- Game speed is not picture smoothness: King Kong ran its code at 100% while drawing 55-60 fps. Measure both (F11 text; VPX keeps the F11 state in `ShowFPS`).
- A DOF row is found by name, not by game: marty02's Godzilla uses `godzilla`, which is the 1998 Sega row. Look the name up before the first start.
- A VPURemix `.dif` is a JojoDiff patch; applied without the Windows tool, checked against the author's SHA-256 of the original.
- A test ball that "does nothing" may just be a weak plunge: look at the lane before suspecting the conversion.
- King Kong's frame drops: `AAFactor` 0.75 to 0.6 fixed them; reflections and refraction did almost nothing. Try the drawing resolution first.
- VPX 10.9's media capture fast-forwards the table, so an emulated SPIKE 2 game hasn't booted when it films. Record the real screen (ffmpeg `ddagrab` + nvenc) instead.

## 2026-12-29: "no sound from the tables"
- **Fixed at the cab: the front playfield amp's cable was in the USB 7.1 card's Line In jack, and the card was unplugged and replugged.** Every software check passed.
  The one cable doesn't explain why the other two amps were silent too (the beep went to all 8 channels): a locked-up card reset by the replug, other plugs, or amp levels are all possible, not confirmed.
  For "no sound at all": check the plugs, then replug the card's USB.
- Windows' output meter only proves sound reached the card, not that it left on the right jack. It moved the whole time.
- What narrowed it down: a different number of beeps per output, looped while the user listened (both monitors played, the USB card didn't). A one-shot beep is over before the user is ready.
- Ask whether the user is changing the volume before blaming software. The master volume kept dropping to 4-7%; it was the user turning it down because the amp was up high, not PinVol. A script that kept raising it was fighting them, with the amp up high, until they had to power the cab off. Never write the volume or loop sounds from a script; ask before each sound test.
- Core Audio from SSH (session 0) fails with "Value does not fall within the expected range": run the script as an interactive scheduled task.
- 10.9 logs "Table sound device was not found (1), using default": `SoundDevice = 1` is a 10.8 index. Harmless while the default is the USB 7.1 card.
- ThumpSSF had done nothing since 2026-10-30: Equalizer APO is attached per Windows endpoint, and the card had got a new one (`05629e09`). Reattached 2026-12-30 with `Configurator.exe` plus a restart;
  the user feels the thump. Check: `tasklist /m MHThumpSSF.dll` lists `audiodg.exe` while something plays. `{62dc1a93...}`/`{637c490d...}` in FxProperties are Microsoft's effects; EQ APO's are `{EACD2258...}`/`{EC1CC9CE...}`.
- EQ APO's old `peace.txt` moved everything under 150 Hz from the backglass speakers to the sub jack, which has no amp. Left out of `config.txt`.
- Amps too high forced Windows down to 4-7%. Now the amps are set with Windows at 45%, and the dial has a useful range.
- PinVol doesn't recognize 10.9 tables: they all share its `System` level. Per-table volume belongs in 10.9 itself (Sound Settings, saved as a table override).
- 10.9's in-game menu is easy to break from cab buttons: the plunger button resets the whole page, and "Save Globally" applies it to every table. One pass cost surround sound and the table folder. Diff `VPinballX.ini` against the last `.bak` to find what changed.

## 2026-12-30: matching the sound of the seven SPIKE 2 tables
- Measure loudness with WASAPI loopback on the 7.1 card: channels 1-2 are the game, 5-8 the table's mechanics, so one recording gives both, with the amps off if need be.
- Godzilla's weak mechanics: I blamed its unplaced `PlaySound` calls, fixed 46 of them and gained 1 dB. The cause was the table file's own volume, saved at 20%. Re-measure after each fix.
- A coin door left open makes a SPIKE 2 test worthless: the game cuts 48V and serves no ball, but the music still plays.
- `pip --target` over SSH (an admin session) leaves folders the desktop user can't read; Python then reports "module has no attribute". `icacls /reset /T` fixes it.
- Never name a script `types.py` in a folder other Python scripts run from: it hides the standard module and breaks them all.
- The earlier session stopped before writing its handoff; its transcript in `~/.claude/projects/...` showed what it had changed.

## 2026-12-31: four more SPIKE 2 tables
- Check a table's `cGameName` before the card is downloaded: JP's Deadpool runs the Pro game, and the user already had the LE card.
- The cab's LAN address moved (.50 to .54); `cabtest.sh send` now asks the cab for it.
- `scp` needs no extra quotes around a remote path with spaces (it uses SFTP): `'host:"C:/x y/"'` fails.
- `mute_toys.py` missed events sent through `PadDOF` (the converters' wrapper) and could stop at a short label line with the row's name; both fixed with tests.
  Grep a converted table for every way it sends DOF, not only `DOF n,`.
