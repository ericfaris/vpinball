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
    assert Path(m["command"][0].replace("\\", "/")).name == m["exe"]
    assert "VisualPinball-10.9" in m["cwd"]              # the sibling folder, never the 10.8 one


def test_manifest_validates_against_launchpin():
    if not (LAUNCHPIN / "launchpin" / "apps.py").exists():
        pytest.skip("launchpin checkout not found")
    sys.path.insert(0, str(LAUNCHPIN))
    from launchpin.apps import validate
    folder = ROOT / "apps" / "vpx109"
    app = validate(json.loads(MANIFEST.read_text()), folder)
    assert app.kind == "program" and app.doflinx == "keep" and not app.top
