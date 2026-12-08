"""Project facts shared by the developer scripts."""

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def minimum_python() -> str:
    """Return the lowest Python version that ``requires-python`` allows."""
    requires = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["requires-python"]
    match = re.fullmatch(r">=\s*(\d+\.\d+)", requires.strip())
    if match is None:
        sys.exit(f"expected requires-python of the form '>=X.Y', found {requires!r}")
    return match.group(1)
