"""Release validation: artifact policy and release metadata.

``artifacts DIST`` validates built distributions and writes a hash manifest;
it runs on every PR through ``check.py package``. ``tag TAG`` adds the checks
that only apply to a release. Neither subcommand publishes anything.
"""

import argparse
import email.parser
import hashlib
import re
import subprocess
import sys
import tarfile
import tomllib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PYPROJECT = tomllib.loads((ROOT / "pyproject.toml").read_text())
NAME = "project_name"
VERSION: str = PYPROJECT["project"]["version"]
PREFIX = f"{NAME}-{VERSION}"
TARGETS = PYPROJECT["tool"]["hatch"]["build"]["targets"]

# Archive policy: required paths, the exact files allowed beside the package,
# and the only file kinds allowed inside it. Anything else fails validation.
PACKAGE_FILE = re.compile(r"(?:[A-Za-z_][A-Za-z0-9_]*/)*(?:[A-Za-z_][A-Za-z0-9_]*\.py|py\.typed)")
DIST_INFO = f"{PREFIX}.dist-info"
WHEEL_EXACT = {
    f"{DIST_INFO}/{name}"
    for name in ("METADATA", "WHEEL", "RECORD", "entry_points.txt", "licenses/LICENSE")
}
WHEEL_REQUIRED = WHEEL_EXACT | {f"{NAME}/__init__.py", f"{NAME}/py.typed"}
SDIST_EXACT = {
    f"{PREFIX}/{name}"
    for name in ("pyproject.toml", "README.md", "LICENSE", "PKG-INFO", ".gitignore")
}  # Hatchling always includes .gitignore.
SDIST_REQUIRED = SDIST_EXACT | {f"{PREFIX}/src/{NAME}/__init__.py", f"{PREFIX}/src/{NAME}/py.typed"}


def check_archive(
    label: str, names: set[str], metadata: str, required: set[str], exact: set[str], package: str
) -> list[str]:
    """Return the policy violations of one archive."""
    expected = TARGETS[label]["core-metadata-version"]
    errors = [f"{label}: missing {path}" for path in sorted(required - names)]
    errors += [
        f"{label}: unexpected {path}"
        for path in sorted(names - exact)
        if not (path.startswith(package) and PACKAGE_FILE.fullmatch(path.removeprefix(package)))
    ]
    # Parse the headers: the description body may quote any text.
    actual = email.parser.Parser().parsestr(metadata, headersonly=True)["Metadata-Version"]
    if actual != expected:
        errors.append(f"{label}: Metadata-Version is {actual}, expected {expected}")
    return errors


def artifacts(dist: Path) -> int:
    """Validate exactly one wheel and one sdist and write ``SHA256SUMS``."""
    wheel = dist / f"{PREFIX}-py3-none-any.whl"
    sdist = dist / f"{PREFIX}.tar.gz"
    found = {path.name for path in dist.iterdir()} - {".gitignore", "SHA256SUMS"}
    errors = []
    if found != {wheel.name, sdist.name}:
        errors.append(f"expected exactly {wheel.name} and {sdist.name}, found {sorted(found)}")
    else:
        with zipfile.ZipFile(wheel) as archive:
            names = {name for name in archive.namelist() if not name.endswith("/")}
            path = f"{DIST_INFO}/METADATA"
            metadata = archive.read(path).decode() if path in names else ""
            errors += check_archive(
                "wheel", names, metadata, WHEEL_REQUIRED, WHEEL_EXACT, f"{NAME}/"
            )
        with tarfile.open(sdist) as archive:
            names = {member.name for member in archive.getmembers() if member.isfile()}
            path = f"{PREFIX}/PKG-INFO"
            member = archive.extractfile(path) if path in names else None
            metadata = member.read().decode() if member else ""
            errors += check_archive(
                "sdist", names, metadata, SDIST_REQUIRED, SDIST_EXACT, f"{PREFIX}/src/{NAME}/"
            )
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    manifest = "".join(
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n" for path in (sdist, wheel)
    )
    (dist / "SHA256SUMS").write_text(manifest)
    print(f"Artifacts conform to the archive policy:\n{manifest}", end="")
    return 0


def git(*arguments: str) -> str:
    """Return the output of a Git command run in the project, or exit on failure."""
    result = subprocess.run(
        ["git", *arguments],  # noqa: S607
        cwd=ROOT, check=False, capture_output=True, text=True,
    )  # fmt: skip
    if result.returncode:
        sys.exit(result.stderr.strip() or f"git {arguments[0]} failed")
    return result.stdout.strip()


def tag(name: str) -> int:
    """Check that a release tag agrees with the metadata, changelog, lock, and checkout."""
    errors = []
    if name != f"v{VERSION}":
        errors.append(f"tag {name} does not match project.version {VERSION}")
    exists = subprocess.run(
        ["git", "show-ref", "--verify", "--quiet", f"refs/tags/{name}"],  # noqa: S607
        cwd=ROOT, check=False,
    )  # fmt: skip
    if exists.returncode:
        errors.append(f"tag {name} does not exist")
    elif git("rev-parse", f"{name}^{{commit}}") != git("rev-parse", "HEAD"):
        errors.append(f"HEAD is not the commit tagged {name}")
    changelog = ROOT / "CHANGELOG.md"
    heading = re.compile(rf"^## \[{re.escape(VERSION)}\](?:\s|$)", re.MULTILINE)
    if not changelog.is_file() or not heading.search(changelog.read_text()):
        errors.append(f"CHANGELOG.md has no '## [{VERSION}]' entry")
    if git("status", "--porcelain", "--", "."):
        errors.append("the project has uncommitted changes")
    if subprocess.run(["uv", "lock", "--check"], cwd=ROOT, check=False).returncode:  # noqa: S607
        errors.append("uv.lock is stale")
    print("\n".join(errors) or f"Release metadata agrees with {name}", file=sys.stderr)
    return 1 if errors else 0


def main() -> int:
    """Parse the subcommand and run it."""
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("artifacts", help="validate built distributions").add_argument(
        "dist", type=Path
    )
    subparsers.add_parser("tag", help="validate a release tag").add_argument("tag")
    args = parser.parse_args()
    return artifacts(args.dist) if args.command == "artifacts" else tag(args.tag)


if __name__ == "__main__":
    sys.exit(main())
