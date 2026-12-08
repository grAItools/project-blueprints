# Reference project

A minimal, working project that follows the
[Python Project Repository Blueprint](../../python-project.md). Copy it, rename
`project-name` / `project_name`, and adapt it; do not transcribe settings from
the blueprint's prose.

| File | Blueprint section |
| --- | --- |
| `pyproject.toml` | §4 metadata, dependency groups, and uv settings; §6 tool configuration, typing profiles, coverage |
| `uv.lock`, `.python-version` | §4 environments and compatibility |
| `src/project_name/`, `examples/` | §3 layout; §4 public exports and CLI entry points |
| `tests/` | §6 tests; `test_examples.py` keeps the examples running |
| `dev/scripts/check.py` | §5 the command owner and its subcommands |
| `dev/scripts/test_minimum.py` | §4 runtime dependency floors |
| `dev/scripts/release.py`, `dev/scripts/package_smoke.py` | §7 release and artifact validation |
| `dev/scripts/_project.py` | Project facts the scripts share |
| `.pre-commit-config.yaml` | §5 hooks |
| `.github/workflows/ci.yml` | §7 continuous integration |
| `dev/CONTRIBUTING.md`, `.github/` | §3 and §7 contributor and security policy |
| `zensical.toml`, `docs/` | §7 user documentation, published |
| `dev/docs/` | §3 and §7 development documentation, not published |

Not included yet: documentation deployment and the release/publishing
workflows, the remaining repository checks (file hygiene, Markdown formatting,
`check-jsonschema`, ShellCheck, source headers), the dependency-update
configuration, and the foundation blueprint's harness files.

The blueprint repository's CI runs this project's completion gate, package
validation, and dependency-floor tests, so the reference cannot drift silently.
