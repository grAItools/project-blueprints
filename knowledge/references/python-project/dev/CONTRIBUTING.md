# Contributing

## Prerequisites

- [uv](https://docs.astral.sh/uv/) 0.13 or newer. It provisions Python and
  every tool from the committed `uv.lock`.

## Workflow

```bash
uv sync --locked --group docs
uv run --locked prek install
uv run --locked --group docs python dev/scripts/check.py check
```

`python dev/scripts/check.py --help` lists every command. `quick` is the inner
loop; `check` is the completion gate and must pass before a change is merged.
Commit hooks run `lint` and the `compatible` typing profile; the gate runs the
`all` profile. CI additionally runs `package`, `test-minimum`, and the
Python/platform matrix.

## Development documentation

Longer development pages live in `dev/docs/`, starting with
[`dev/docs/architecture.md`](docs/architecture.md). User documentation lives
in the top-level `docs/` folder and is the only documentation published with
the site.

## Support matrix and profile

Python 3.13 to 3.15, tested on Linux for every version and on Windows for
the oldest and newest. This project adopts the blueprint's
default profile without deviations.

## AI-assisted contributions

Disclose substantial AI assistance in the pull request. The person submitting
a change is responsible for it and answers review comments themselves.

## Releases

Update `project.version` and move the `Unreleased` entries of `CHANGELOG.md`
into a dated version section, following
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Then tag `v<version>`
once the full CI set has passed on that commit.
