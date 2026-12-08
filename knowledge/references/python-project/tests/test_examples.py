"""Run every example so that documentation promises stay checked."""

import subprocess
import sys
from pathlib import Path

import pytest

EXAMPLES = sorted((Path(__file__).parent.parent / "examples").glob("*.py"))
# Selected output each example must print; exact-output checks are opt-in.
EXPECTED = {"normalize_name.py": "project-name"}


@pytest.mark.parametrize("example", EXAMPLES, ids=lambda path: path.name)
def test_example_runs(example: Path, tmp_path: Path) -> None:
    result = subprocess.run(
        [sys.executable, str(example)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert EXPECTED.get(example.name, "") in result.stdout


def test_every_example_is_discovered() -> None:
    assert EXAMPLES
