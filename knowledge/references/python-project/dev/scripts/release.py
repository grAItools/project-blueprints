"""Release validation: artifact policy and release metadata.

``artifacts DIST`` validates built distributions and writes a hash manifest;
it runs on every PR through ``check.py package``. ``tag TAG`` adds the checks
that only apply to a release. Neither subcommand publishes anything.
"""

import argparse
import hashlib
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

# Archive policy: paths that must be present, and the only prefixes allowed.
WHEEL_REQUIRED = {
    f"{NAME}/__init__.py",
    f"{NAME}/py.typed",
    f"{PREFIX}.dist-info/METADATA",
    f"{PREFIX}.dist-info/licenses/LICENSE",
}
WHEEL_ALLOWED = (f"{NAME}/", f"{PREFIX}.dist-info/")
SDIST_REQUIRED = {
    f"{PREFIX}/pyproject.toml",
    f"{PREFIX}/README.md",
    f"{PREFIX}/LICENSE",
    f"{PREFIX}/PKG-INFO",
    f"{PREFIX}/src/{NAME}/py.typed",
}
SDIST_ALLOWED = (
    f"{PREFIX}/src/",
    f"{PREFIX}/pyproject.toml",
    f"{PREFIX}/README.md",
    f"{PREFIX}/LICENSE",
    f"{PREFIX}/PKG-INFO",
    f"{PREFIX}/.gitignore",  # Hatchling always includes it.
)


def check_archive(
    label: str, names: set[str], metadata: str, required: set[str], allowed: tuple[str, ...]
) -> list[str]:
    """Return the policy violations of one archive."""
    expected = TARGETS[label]["core-metadata-version"]
    errors = [f"{label}: missing {path}" for path in sorted(required - names)]
    errors += [
        f"{label}: unexpected {path}" for path in sorted(names) if not path.startswith(allowed)
    ]
    if f"Metadata-Version: {expected}\n" not in metadata:
        errors.append(f"{label}: Metadata-Version is not {expected}")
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
            metadata = archive.read(f"{PREFIX}.dist-info/METADATA").decode()
            errors += check_archive("wheel", names, metadata, WHEEL_REQUIRED, WHEEL_ALLOWED)
        with tarfile.open(sdist) as archive:
            names = {member.name for member in archive.getmembers() if member.isfile()}
            member = archive.extractfile(f"{PREFIX}/PKG-INFO")
            metadata = member.read().decode() if member else ""
            errors += check_archive("sdist", names, metadata, SDIST_REQUIRED, SDIST_ALLOWED)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    manifest = "".join(
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n" for path in (sdist, wheel)
    )
    (dist / "SHA256SUMS").write_text(manifest)
    print(f"Artifacts conform to the archive policy:\n{manifest}", end="")
    return 0


def tag(name: str) -> int:
    """Check that a release tag agrees with the metadata, changelog, and checkout."""
    errors = []
    if name != f"v{VERSION}":
        errors.append(f"tag {name} does not match project.version {VERSION}")
    changelog = ROOT / "CHANGELOG.md"
    if not changelog.is_file() or f"## {VERSION}" not in changelog.read_text():
        errors.append(f"CHANGELOG.md has no '## {VERSION}' entry")
    status = subprocess.run(
        ["git", "status", "--porcelain"],  # noqa: S607
        cwd=ROOT, check=True, capture_output=True, text=True,
    )  # fmt: skip
    if status.stdout:
        errors.append("the checkout has uncommitted changes")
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
