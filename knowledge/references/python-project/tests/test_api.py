import runpy
import sys

import pytest

from project_name import normalize
from project_name.cli import main


def test_normalize() -> None:
    assert normalize("Project_Name") == "project-name"


def test_cli(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["Project.Name"]) == 0
    assert capsys.readouterr().out == "project-name\n"


def test_module_entry_point(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(sys, "argv", ["project_name", "A_B"])
    with pytest.raises(SystemExit) as exit_info:
        runpy.run_module("project_name", run_name="__main__")
    assert exit_info.value.code == 0
    assert capsys.readouterr().out == "a-b\n"
