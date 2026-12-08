"""Public API."""

from packaging.utils import canonicalize_name


def normalize(name: str) -> str:
    """Return the canonical form of a distribution name.

    Args:
        name: A distribution name such as ``Project_Name``.

    Returns:
        The normalized name, such as ``project-name``.
    """
    return str(canonicalize_name(name))
