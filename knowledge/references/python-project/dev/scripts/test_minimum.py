"""Run the tests against the declared runtime dependency floors.

Builds a disposable environment on the minimum supported Python in which every
direct runtime dependency is installed at its declared lower bound, the direct
test tools keep their versions from ``uv.lock``, and transitive dependencies
are resolved freely. Only the direct tools are pinned: pinning their locked
transitive dependencies too would conflict with any runtime floor they share.

The normal lock is never modified: do not implement this with
``uv sync --resolution``, which re-locks the project.

This checks direct dependency floors, not every combination of transitive
dependencies. Each published extra is tested in its own environment.

Requirements are resolved for the platform this script runs on: a requirement
with an environment marker that excludes it is not tested here. Run the script
on every platform that such markers select. Members of the ``test`` group must
be plain requirement strings.
"""

import re
import shlex
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]


def run(*command: str) -> None:
    """Print and run one command from the repository root; exit on failure."""
    print(f"$ {shlex.join(command)}", flush=True)
    result = subprocess.run(command, cwd=ROOT, check=False)
    if result.returncode:
        sys.exit(result.returncode)


def minimum_python() -> str:
    """Return the lowest Python version that ``requires-python`` allows."""
    requires = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["requires-python"]
    match = re.fullmatch(r">=\s*(\d+\.\d+)", requires.strip())
    if match is None:
        sys.exit(f"expected requires-python of the form '>=X.Y', found {requires!r}")
    return match.group(1)


def normalized(name: str) -> str:
    """Return the normalized form of a distribution name."""
    return re.sub(r"[-_.]+", "-", name).lower()


def locked_test_tools() -> list[str]:
    """Return ``name==version`` pins for the direct members of the ``test`` group."""
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text())
    lock = tomllib.loads((ROOT / "uv.lock").read_text())
    versions = {normalized(package["name"]): package["version"] for package in lock["package"]}
    pins = []
    for requirement in pyproject["dependency-groups"]["test"]:
        match = (
            re.match(r"[A-Za-z0-9][A-Za-z0-9._-]*", requirement)
            if isinstance(requirement, str)
            else None
        )
        if match is None:
            sys.exit(f"cannot read the name of test requirement {requirement!r}")
        pins.append(f"{match.group()}=={versions[normalized(match.group())]}")
    return pins


def test_floor(extra: str | None, minimum: str, project: dict[str, Any]) -> None:
    """Create one floor environment and run the tests in it."""
    dependencies: list[str] = list(project.get("dependencies", []))
    if extra is not None:
        dependencies += project["optional-dependencies"][extra]
    with tempfile.TemporaryDirectory() as tmp:
        direct = Path(tmp) / "direct.in"
        minima = Path(tmp) / "direct-min.txt"
        tools = Path(tmp) / "tools.txt"
        venv = Path(tmp) / "venv"
        python = venv / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
        direct.write_text("".join(f"{dependency}\n" for dependency in dependencies))

        # Lowest versions of the direct runtime requirements only.
        run(
            "uv", "pip", "compile", str(direct), "--no-deps", "--resolution", "lowest-direct",
            "--python-version", minimum, "--no-annotate", "--no-header",
            "--output-file", str(minima), "--quiet",
        )  # fmt: skip
        print(f"Direct minima ({extra or 'no extra'}):\n{minima.read_text()}", flush=True)
        # Direct test tools at exactly the versions of the normal lock.
        tools.write_text("".join(f"{tool}\n" for tool in locked_test_tools()))
        print(f"Locked test tools:\n{tools.read_text()}", flush=True)
        run("uv", "venv", "--python", minimum, str(venv), "--quiet")
        # One resolution: tools pinned, direct dependencies at their minima,
        # transitive dependencies free. A conflict between the two fails here.
        run(
            "uv", "pip", "install", "--python", str(python),
            "--requirement", str(tools), "--requirement", str(direct),
            "--constraints", str(minima),
        )  # fmt: skip
        run("uv", "pip", "install", "--python", str(python), "--no-deps", ".")
        run(str(python), "-m", "pytest")


def main() -> int:
    """Test the base requirements, then each extra separately."""
    project: dict[str, Any] = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    extras: dict[str, list[str]] = project.get("optional-dependencies", {})
    for extra in (None, *extras):
        test_floor(extra, minimum_python(), project)
    return 0


if __name__ == "__main__":
    sys.exit(main())
