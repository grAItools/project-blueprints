"""Install one built distribution into a fresh environment and exercise it.

The environment lives outside the checkout and receives only the artifact and
its declared runtime dependencies. The assertions use the standard library
only, so that test tools cannot mask a missing runtime requirement.
"""

import re
import shlex
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

ASSERTIONS = """
import importlib.metadata, importlib.resources, pathlib, sys
import project_name
location = pathlib.Path(project_name.__file__).resolve()
assert not location.is_relative_to(pathlib.Path(sys.argv[1])), f"imported from checkout: {location}"
assert importlib.metadata.version("project-name") == sys.argv[2]
assert importlib.resources.files("project_name").joinpath("py.typed").is_file()
assert project_name.normalize("Project_Name") == "project-name"
"""


def minimum_python() -> str:
    """Return the lowest Python version that ``requires-python`` allows."""
    requires = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["requires-python"]
    match = re.fullmatch(r">=\s*(\d+\.\d+)", requires.strip())
    if match is None:
        sys.exit(f"expected requires-python of the form '>=X.Y', found {requires!r}")
    return match.group(1)


def run(*command: str, cwd: Path) -> str:
    """Print and run one command; exit on failure; return its standard output."""
    print(f"$ {shlex.join(command)}", flush=True)
    result = subprocess.run(command, cwd=cwd, check=False, stdout=subprocess.PIPE, text=True)
    if result.returncode:
        sys.exit(result.returncode)
    return result.stdout


def main() -> int:
    """Smoke-test the artifact given as the only argument."""
    artifact = Path(sys.argv[1]).resolve()
    expected_version = artifact.name.removeprefix("project_name-").split("-")[0]
    expected_version = expected_version.removesuffix(".tar.gz")
    with tempfile.TemporaryDirectory() as tmp:
        outside = Path(tmp)
        venv = outside / "venv"
        scripts = venv / ("Scripts" if sys.platform == "win32" else "bin")
        python = str(scripts / ("python.exe" if sys.platform == "win32" else "python"))
        run("uv", "venv", "--python", minimum_python(), str(venv), "--quiet", cwd=outside)
        run("uv", "pip", "install", "--python", python, "--no-cache", str(artifact), cwd=outside)
        run(python, "-c", ASSERTIONS, str(ROOT), expected_version, cwd=outside)
        for command in ([str(scripts / "project-name")], [python, "-m", "project_name"]):
            output = run(*command, "Project_Name", cwd=outside)
            assert output == "project-name\n", output  # noqa: S101
    print(f"Smoke test passed: {artifact.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
