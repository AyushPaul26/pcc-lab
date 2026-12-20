from __future__ import annotations

import re

from conftest import EXAMPLES, INVALID, ROOT

from pcc.cli import main

ACTION = ROOT / "action.yml"
SELFTEST = ROOT / ".github" / "workflows" / "action-selftest.yml"


def test_manifest_declares_the_interface():
    text = ACTION.read_text()
    assert "using: composite" in text
    for name in ("paths", "version", "python-version", "extra-args"):
        assert f"  {name}:" in text, name
    assert "outputs:" in text
    assert "claims:" in text


def test_default_version_matches_the_package():
    match = re.search(r'^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(), re.M)
    assert match
    assert f"default: {match.group(1)}" in ACTION.read_text()


def test_manifest_fails_when_nothing_matches():
    text = ACTION.read_text()
    assert "no files matched" in text
    assert 'if [ "$matched" -eq 0 ]' in text


def test_summary_line_the_action_parses(tmp_path, capsys):
    cert = tmp_path / "walkthrough.cert.json"
    code = main(["verify", str(EXAMPLES / "walkthrough.pcc"), "-o", str(cert)])
    assert code == 0
    out = capsys.readouterr().out
    match = re.search(r"^verified (\d+) claims", out, re.M)
    assert match, out
    assert int(match.group(1)) == 14


def test_broken_program_exits_non_zero(tmp_path, capsys):
    cert = tmp_path / "broken.cert.json"
    code = main(["verify", str(INVALID / "out_of_bounds.pcc"), "-o", str(cert)])
    assert code != 0
    assert not cert.exists()


def test_selftest_workflow_covers_both_cases():
    text = SELFTEST.read_text()
    assert "examples/walkthrough.pcc" in text
    assert "examples/invalid/out_of_bounds.pcc" in text
    assert "continue-on-error: true" in text
    assert "steps.verify.outcome" in text
