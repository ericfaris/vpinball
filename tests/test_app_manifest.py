"""The vpx109 launchpin app manifest must validate against launchpin's own contract and must never be able to
kill 10.8 (Popper's VPX) when Hold-Exit stops it by exe name."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
LAUNCHPIN = Path.home() / "projects" / "launchpin"
MANIFEST = ROOT / "apps" / "vpx109" / "app.json"
LEGACY_EXES = {"vpinballx.exe", "vpinballx64.exe", "vpinballx_gl64.exe", "vpinballx32b.exe", "vpinballxpov.exe"}


def test_manifest_is_a_program_with_its_own_exe():
    m = json.loads(MANIFEST.read_text())
    assert m["kind"] == "program" and m["id"] == "vpx109"
    assert m["exe"].lower() not in LEGACY_EXES          # taskkill /im must not hit Popper's 10.8
    assert m["command"][-1].replace("\\", "/").endswith("apps/vpx109/run.cmd")
    run = (ROOT / "apps" / "vpx109" / "run.cmd").read_text()
    assert m["exe"] in run and "VisualPinball-10.9" in run and "focus.ps1" in run
    assert "VisualPinball\\" not in run.replace("VisualPinball-10.9", "")   # never starts the 10.8 folder
    assert (ROOT / "apps" / "vpx109" / "focus.ps1").read_text().count("VPinballX_BGFX64") >= 1
    assert "VisualPinball-10.9" in m["cwd"]              # the sibling folder, never the 10.8 one


def test_manifest_validates_against_launchpin():
    if not (LAUNCHPIN / "launchpin" / "apps.py").exists():
        pytest.skip("launchpin checkout not found")
    sys.path.insert(0, str(LAUNCHPIN))
    from launchpin.apps import validate
    folder = ROOT / "apps" / "vpx109"
    app = validate(json.loads(MANIFEST.read_text()), folder)
    assert app.kind == "program" and app.doflinx == "keep" and app.top and app.order == 0   # the main menu, where Popper's Pinball was


def test_run_cmd_opens_the_wheel_unless_a_table_is_requested_once():
    lines = [ln.strip() for ln in (ROOT / "apps" / "vpx109" / "run.cmd").read_text().splitlines()]
    delete = lines.index(r"if exist C:\temp\vpx109-play.txt del C:\temp\vpx109-play.txt")
    wheel = lines.index("VPinballX_BGFX64.exe")
    play = lines.index('VPinballX_BGFX64.exe -play "%PLAY%"')
    assert delete < lines.index("if defined PLAY goto play") < wheel < play   # the request never outlives one start
    assert lines[wheel + 1] == "exit /b"
