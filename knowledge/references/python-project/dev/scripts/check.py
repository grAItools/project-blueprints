"""Shared validation and formatting commands.

This runner is the single owner of the project's check commands. Hooks, CI,
and optional Make targets call its subcommands instead of keeping their own
command lists. Invoke it through the locked environment::

    uv run --locked python dev/scripts/check.py <subcommand>

Add ``--group docs`` before ``python`` for ``docs`` and ``check``.
"""

import argparse
import functools
import shlex
import subprocess
import sys
import tempfile
from collections.abc import Callable, Sequence
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = Path(__file__).resolve().parent
PYTHON = sys.executable

# Typing profiles: `compatible` runs in commit hooks, `all` is the blocking gate.
COMPATIBLE: tuple[tuple[str, ...], ...] = (("mypy",), ("pyright",))
EXHAUSTIVE: tuple[tuple[str, ...], ...] = (
    ("zuban", "check"),
    ("pyrefly", "check"),
    ("ty", "check"),
)
PROFILES = {"compatible": COMPATIBLE, "exhaustive": EXHAUSTIVE, "all": COMPATIBLE + EXHAUSTIVE}


def run(*command: str) -> int:
    """Print and run one command from the repository root, returning its exit code."""
    print(f"$ {shlex.join(command)}", flush=True)
    return subprocess.run(command, cwd=ROOT, check=False).returncode


def tool(*command: str) -> int:
    """Run a command-line tool installed in the active environment."""
    return run(str(Path(PYTHON).parent / command[0]), *command[1:])


def first_failure(steps: Sequence[Callable[[], int]]) -> int:
    """Run every step so all diagnostics are shown; return the first failing code."""
    codes = [step() for step in steps]
    return next((code for code in codes if code), 0)


def lint() -> int:
    """Ruff, configuration, spelling, and workflow checks; modifies nothing.

    Extend this list with the remaining repository checks the project adopts:
    file hygiene, Markdown formatting, ShellCheck, and source headers.
    """
    workflows = sorted(str(path) for path in (ROOT / ".github" / "workflows").glob("*.y*ml"))
    return first_failure(
        [
            lambda: tool("ruff", "check", "."),
            lambda: tool("ruff", "format", "--check", "."),
            lambda: tool("validate-pyproject", "pyproject.toml"),
            lambda: tool("codespell"),
            lambda: tool("actionlint", *workflows) if workflows else 0,
            lambda: tool("zizmor", "--offline", *workflows) if workflows else 0,
        ]
    )


def type_check(profile: str = "all") -> int:
    """Run every checker of the selected typing profile."""
    return first_failure([functools.partial(tool, *command) for command in PROFILES[profile]])


def test() -> int:
    """Pytest without coverage."""
    return tool("pytest")


def test_minimum() -> int:
    """Tests against the declared runtime dependency floors, in a disposable environment."""
    return run(PYTHON, str(SCRIPTS / "test_minimum.py"))


def coverage() -> int:
    """Pytest under coverage.py; reports are produced even when tests or the gate fail."""
    tests = tool("coverage", "run", "-m", "pytest")
    tool("coverage", "xml")
    tool("coverage", "html")
    gate = tool("coverage", "report")
    return tests or gate


def docs() -> int:
    """Strict documentation build; needs the docs dependency group."""
    return tool("zensical", "build", "--strict")


def check() -> int:
    """The local completion gate: lint, the `all` typing profile, coverage, and docs."""
    return first_failure([lint, type_check, coverage, docs])


def quick() -> int:
    """Inner-loop composition of existing subcommands; not a separate check list."""
    return first_failure([lint, lambda: type_check("compatible"), test])


def package() -> int:
    """Build, validate, and smoke-test the distributions; publishes nothing."""
    with tempfile.TemporaryDirectory() as tmp:
        dist = Path(tmp) / "dist"
        code = run("uv", "build", "--no-sources", "--out-dir", str(dist))
        if code:
            return code
        artifacts = sorted(str(path) for path in dist.iterdir() if path.name != ".gitignore")
        steps: list[Callable[[], int]] = [
            lambda: run(PYTHON, str(SCRIPTS / "release.py"), "artifacts", str(dist)),
            lambda: tool("twine", "check", "--strict", *artifacts),
        ]
        smoke = str(SCRIPTS / "package_smoke.py")
        steps += [functools.partial(run, PYTHON, smoke, artifact) for artifact in artifacts]
        return first_failure(steps)


def audit() -> int:
    """Audit the locked dependencies for known vulnerabilities; needs network access.

    Every advisory fails the audit unless it is listed, with a reason, as an
    ``--ignore-vuln`` argument below.
    """
    with tempfile.TemporaryDirectory() as tmp:
        requirements = str(Path(tmp) / "requirements.txt")
        code = run(
            "uv", "export", "--locked", "--all-groups", "--no-emit-project",
            "--format", "requirements-txt", "--output-file", requirements, "--quiet",
        )  # fmt: skip
        return code or tool(
            "pip-audit", "--require-hashes", "--disable-pip", "--requirement", requirements
        )


def fmt() -> int:
    """Apply the supported fixes and formatting."""
    return first_failure(
        [lambda: tool("ruff", "check", "--fix", "."), lambda: tool("ruff", "format", ".")]
    )


def main(argv: Sequence[str] | None = None) -> int:
    """Parse the subcommand and run it."""
    commands: dict[str, Callable[[], int]] = {
        "lint": lint,
        "type": type_check,
        "test": test,
        "test-minimum": test_minimum,
        "coverage": coverage,
        "docs": docs,
        "check": check,
        "quick": quick,
        "package": package,
        "audit": audit,
        "fmt": fmt,
    }
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    subparsers = parser.add_subparsers(dest="command", required=True)
    for name, function in commands.items():
        subparser = subparsers.add_parser(name, help=(function.__doc__ or "").splitlines()[0])
        if name == "type":
            subparser.add_argument("--profile", choices=sorted(PROFILES), default="all")
    args = parser.parse_args(argv)
    if args.command == "type":
        return type_check(args.profile)
    return commands[args.command]()


if __name__ == "__main__":
    sys.exit(main())
