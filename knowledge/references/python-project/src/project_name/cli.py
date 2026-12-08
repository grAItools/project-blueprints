"""Command-line interface."""

import argparse
from collections.abc import Sequence
from importlib.metadata import version

from project_name.api import normalize


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line interface.

    Args:
        argv: Arguments to parse; defaults to ``sys.argv[1:]``.

    Returns:
        The process exit code.
    """
    parser = argparse.ArgumentParser(prog="project-name", description=__doc__)
    parser.add_argument("--version", action="version", version=version("project-name"))
    parser.add_argument("name", help="distribution name to normalize")
    args = parser.parse_args(argv)
    print(normalize(args.name))
    return 0
