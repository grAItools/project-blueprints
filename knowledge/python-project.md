---
type: Project Blueprint
title: Python Project Repository Blueprint
description: Shared Python baseline for solo maintainers and small teams, with strong automated checks and little coordination overhead.
tags: [blueprint, python, baseline]
status: stable
generated: { by: human:enriqueg, at: 2026-10-31T14:12:51+01:00 }
sources:
  - id: uv-sync
    resource: https://docs.astral.sh/uv/concepts/projects/sync/
    title: uv locking and syncing
  - id: uv-build
    resource: https://docs.astral.sh/uv/concepts/projects/build/
    title: uv distribution builds
  - id: uv-cli-reference
    resource: https://docs.astral.sh/uv/reference/cli/#uv-build
    title: uv CLI reference
  - id: uv-resolution-strategies
    resource: https://docs.astral.sh/uv/concepts/resolution/#resolution-strategy
    title: uv resolution strategies
  - id: hatchling-history
    resource: https://hatch.pypa.io/latest/history/hatchling/
    title: Hatchling release history
  - id: hatch-file-selection
    resource: https://hatch.pypa.io/latest/config/build/#file-selection
    title: Hatch file selection
  - id: hatch-sdist-defaults
    resource: https://hatch.pypa.io/latest/plugins/builder/sdist/#default-file-selection
    title: Hatch sdist defaults
  - id: scipy-dev-guide-style
    resource: https://learn.scientific-python.org/development/guides/style/
    title: Scientific Python style guide
  - id: scipy-dev-guide-pytest
    resource: https://learn.scientific-python.org/development/guides/pytest/
    title: Scientific Python pytest guide
  - id: scipy-dev-guide-docs
    resource: https://learn.scientific-python.org/development/guides/docs/
    title: Scientific Python docs guide
  - id: scipy-dev-guide-security
    resource: https://learn.scientific-python.org/development/guides/security/
    title: Scientific Python CI security recommendations
  - id: coverage-data-paths
    resource: https://coverage.readthedocs.io/en/latest/config.html#run-relative-files
    title: Coverage data paths
  - id: diataxis
    resource: https://diataxis.fr/
    title: Diátaxis framework
  - id: mdformat-mkdocs-plugin
    resource: https://github.com/KyleKing/mdformat-mkdocs
    title: mdformat-mkdocs
  - id: pyright-python-wrapper
    resource: https://github.com/RobertCraigie/pyright-python
    title: pyright wrapper
  - id: pyright-config
    resource: https://github.com/microsoft/pyright/blob/main/docs/configuration.md
    title: Pyright configuration
  - id: github-rulesets
    resource: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
    title: GitHub rulesets
  - id: github-workflow-dispatch-refs
    resource: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch
    title: GitHub workflow dispatch refs
  - id: pypi-trusted-publishers
    resource: https://docs.pypi.org/trusted-publishers/adding-a-publisher/
    title: PyPI trusted-publisher documentation
  - id: github-community-health-files
    resource: https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file
    title: GitHub community health file locations
  - id: hatch-wheel-builder
    resource: https://hatch.pypa.io/latest/plugins/builder/wheel/
    title: Hatch wheel builder options
  - id: core-metadata-spec
    resource: https://packaging.python.org/en/latest/specifications/core-metadata/
    title: Core metadata specification
  - id: packaging-changelog
    resource: https://packaging.pypa.io/en/stable/changelog.html
    title: packaging changelog
  - id: uv-settings
    resource: https://docs.astral.sh/uv/reference/settings/
    title: uv settings reference
  - id: ruff
    resource: https://docs.astral.sh/ruff/
    title: Ruff documentation
  - id: mypy
    resource: https://mypy.readthedocs.io/en/stable/
    title: mypy documentation
  - id: zuban-usage
    resource: https://docs.zubanls.com/en/latest/usage.html
    title: Zuban usage and modes
  - id: pyrefly-configuration
    resource: https://pyrefly.org/en/docs/configuration/
    title: Pyrefly configuration
  - id: ty-suppression
    resource: https://docs.astral.sh/ty/suppression/
    title: ty suppression comments
  - id: ty-configuration
    resource: https://docs.astral.sh/ty/reference/configuration/
    title: ty configuration reference
  - id: pytest-configuration
    resource: https://docs.pytest.org/en/stable/reference/customize.html
    title: pytest configuration
  - id: coverage-excluding
    resource: https://coverage.readthedocs.io/en/latest/excluding.html
    title: Coverage exclusions
  - id: prek
    resource: https://github.com/j178/prek
    title: prek
  - id: zensical
    resource: https://zensical.org/docs/
    title: Zensical documentation
  - id: validate-pyproject
    resource: https://validate-pyproject.readthedocs.io/
    title: validate-pyproject
  - id: check-jsonschema
    resource: https://github.com/python-jsonschema/check-jsonschema
    title: check-jsonschema
  - id: zizmor
    resource: https://github.com/zizmorcore/zizmor
    title: Zizmor
  - id: shellcheck
    resource: https://www.shellcheck.net/
    title: ShellCheck
  - id: codespell
    resource: https://github.com/codespell-project/codespell
    title: codespell
  - id: setup-uv
    resource: https://github.com/astral-sh/setup-uv
    title: setup-uv action
  - id: github-token-permissions
    resource: https://docs.github.com/en/actions/tutorials/authenticate-with-github_token
    title: GitHub token permissions
  - id: github-concurrency
    resource: https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency
    title: GitHub Actions concurrency
  - id: uv-export
    resource: https://docs.astral.sh/uv/concepts/projects/export/
    title: uv lockfile export
  - id: pip-audit
    resource: https://github.com/pypa/pip-audit
    title: pip-audit
  - id: actionlint
    resource: https://github.com/rhysd/actionlint
    title: actionlint
  - id: twine-changelog
    resource: https://twine.readthedocs.io/en/stable/changelog.html
    title: Twine changelog
  - id: keep-a-changelog
    resource: https://keepachangelog.com/en/1.1.0/
    title: Keep a Changelog
  - id: conventional-commits
    resource: https://www.conventionalcommits.org/en/v1.0.0/
    title: Conventional Commits
---
# Python Project Repository Blueprint

This blueprint defines a development stack for installable Python libraries
and command-line applications: package layout, dependencies, code quality,
testing, documentation, CI, and releases.

This blueprint builds on the [Harness-Agnostic Project Blueprint](harness-agnostic-project.md),
which defines shared instructions, skills, and harness configuration. It adds
the Python stack and workflow.

Use this baseline for solo maintainers and small teams that want strong
automated checks with little coordination overhead. The `all` typing profile
and coverage gate remain deliberate technical commitments.

## 1. Design principles

1. **Separate deliverables from development infrastructure.** Consumers install
   the package under `src/`; repository tooling, tests, and documentation have
   their own locations and distribution policies.
2. **Give each decision one owner.** Metadata and tool scope belong in
   `pyproject.toml`; executable checks belong in shared scripts. Hooks and CI
   reuse those definitions instead of maintaining separate command lists.
3. **Validate promises at their boundaries.** Test public behavior, supported
   platforms, package contents, and installation independently of editable
   development imports. Measure coverage as supporting evidence.
4. **Keep portability explicit.** Development commands work on supported
   platforms. Declare interpreter, shell, system-package, and network
   requirements rather than relying on one developer's environment.
5. **Make checks reproducible and inspectable.** Commit dependency resolution,
   reuse commands locally and in CI, reject stale dependency locks, and publish
   the artifacts that were actually verified.

## 2. Default profile and project decisions

The following is an opinionated default profile. Record deliberate variations
in `dev/CONTRIBUTING.md` and keep commands, CI, and documentation consistent with
them.

| Concern | Default |
| --- | --- |
| Packaging | Hatchling; one typed import package under `src/` |
| Environment | uv; committed `uv.lock`; explicit `dev`, `test`, and `docs` groups |
| Python | Start within two minor releases of the latest stable Python ([rule](#environments-and-compatibility)); declare and test the actual supported range |
| Style | Ruff for lint, import ordering, and formatting; 100 columns; Google-style docstrings |
| Typing | The `all` profile as the blocking gate: `compatible` (mypy, Pyright) plus `exhaustive` (Zuban, Pyrefly, ty) |
| Tests | pytest and coverage.py; branch measurement; 95% combined coverage gate |
| Hooks | prek using the pre-commit configuration format |
| Docs | Markdown and Zensical; strict builds |
| CI | GitHub Actions; Linux and Windows correctness tests |
| History | Maintained changelog following Keep a Changelog; Conventional Commits optional |
| License | BSD-3-Clause when appropriate for the project's ownership and distribution policy |

A working [reference project](references/python-project/README.md) implements
this profile: configuration, shared commands, hooks, and CI. Start from it
rather than transcribing settings from this document; this repository's CI
runs its checks.

Five type checkers and a 95% threshold are policy choices, not prerequisites
for Python packaging. Adopt this profile deliberately; document a different
typing profile or coverage target when justified. A recorded deviation states
the adopted typing profile or checker set, the coverage target, the rationale,
and a review date. Never quietly weaken an adopted gate to accommodate a
failing change. Select macOS and other platform jobs
when they are part of the support promise. Compiled extensions require an
additional platform-wheel and native-toolchain design beyond this pure-Python
baseline.

Choose a published versioning policy and summarize user-visible changes in
`CHANGELOG.md`, following the [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
conventions. [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
can drive generated release notes, but
are optional for this baseline. A project adopting them must enforce its
chosen convention consistently. A solo maintainer can review and release
their own work.

## 3. Repository layout

Use a distribution name such as `project-name` and a valid import name such as
`project_name`. Keep the distinction in metadata, imports, commands, and tests.

```text
project-name/
├── pyproject.toml
├── uv.lock
├── .python-version                 # Development interpreter pin
├── README.md
├── CHANGELOG.md
├── LICENSE
├── .license-header.txt              # If canonical source notices are adopted
├── .gitignore
├── .gitattributes
├── .pre-commit-config.yaml
├── Makefile                         # Optional thin command aliases
├── src/project_name/
│   ├── __init__.py                  # Deliberate public exports
│   ├── py.typed
│   ├── api.py                       # Optional public facade
│   ├── cli.py                       # Optional CLI implementation
│   ├── __main__.py                  # Optional python -m entry point
│   └── ...                          # Domain modules and subpackages
├── tests/
│   ├── conftest.py
│   ├── test_*.py
│   └── fixtures/                    # Optional input data
├── docs/                            # User documentation; source of the published site
│   ├── index.md
│   ├── quickstart.md
│   ├── api.md
│   └── ...                          # Configuration, concepts, limitations, assets as needed
├── zensical.toml
├── examples/                        # Optional runnable examples
├── dev/                             # Development documentation and tooling
│   ├── CONTRIBUTING.md              # Contributor workflow; authoritative copy
│   ├── docs/                        # Development documentation, for people and agents
│   │   ├── architecture.md          # Internal design
│   │   └── ...                      # Decision records, procedures, notes as needed
│   └── scripts/
│       ├── check.py                 # Shared validation and formatting commands
│       ├── release.py               # Metadata, Git-state, artifact validation
│       ├── package_smoke.py         # Isolated installed-artifact checks
│       └── license_headers.py       # If source notices are adopted
└── .github/
    ├── CONTRIBUTING.md              # Short pointer to dev/CONTRIBUTING.md
    ├── SECURITY.md                  # Vulnerability reporting policy
    ├── dependabot.yml               # Or equivalent Renovate configuration
    ├── workflows/
    │   ├── ci.yml
    │   ├── docs.yml
    │   └── release.yml
    └── release-notes/               # Optional curated per-version summaries
```

The tree shows the Python development stack. `docs/` is the user
documentation and the source of the published site. Group development
documentation and tooling under `dev/`: the contributor instructions in
`dev/CONTRIBUTING.md`, development documentation in `dev/docs/`, and
developer utilities in `dev/scripts/`. The
[documentation policy](#documentation-and-contributor-policy) decides which
folder a page belongs in. Keep workflow-specific orchestration in
`.github/workflows/`. The repository root holds only what consumers and tools
expect there. GitHub surfaces contributing guidelines and security policies
only from the root, `.github/`, or `docs/`: keep the full `SECURITY.md` in
`.github/`, because vulnerability reporters need it where the host displays
it, and give `.github/CONTRIBUTING.md` a short pointer with a relative link,
`../dev/CONTRIBUTING.md`. Do not put these files in `docs/`, which would
publish them with the user documentation. See
[community health file locations](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file).
Git does not retain empty directories: use placeholders only where a directory
must survive cloning.

## 4. Package and dependency contracts

### Metadata and distribution contents

Define the Hatchling backend in `[build-system]`. Put the distribution name,
version, description, README, Python requirement, license, classifiers, URLs,
and runtime dependencies in `[project]` and its subtables. Set
`[tool.hatch.build.targets.wheel].packages = ["src/project_name"]`.
Target core metadata 2.5, the version current Hatchling emits by default and
which adds the import-name fields, and state it explicitly rather than relying
on a backend default, which has changed between Hatchling releases. A project
whose consumers use tooling that rejects 2.5 records 2.4 as a profile
deviation.
Configure it as follows: set
`core-metadata-version = "2.5"` under both
`[tool.hatch.build.targets.wheel]` and `[tool.hatch.build.targets.sdist]`.
Require `hatchling>=1.32` in `build-system.requires`. An isolated build
resolves the backend independently of `uv.lock`: constrain it to the tested
release with `[tool.uv].build-constraint-dependencies`, keeping the constraint
compatible with that floor and updating it through reviewed changes. See the
[Hatchling release history](https://hatch.pypa.io/latest/history/hatchling/),
the [wheel builder options](https://hatch.pypa.io/latest/plugins/builder/wheel/),
and the [uv settings reference](https://docs.astral.sh/uv/reference/settings/).
Use an SPDX license expression, such as `license = "BSD-3-Clause"`, and
`license-files = ["LICENSE"]`; omit deprecated `License ::` classifiers.

Declare wheel and source-distribution contents deliberately. The wheel must
contain `py.typed`, runtime resources, and required license metadata. The sdist
must contain everything needed to build the wheel without the original Git
checkout. Exclude private settings, scratch trees, environments, and
repository-only configuration from published distributions unless a documented
use requires them. Git ignore rules alone are not a complete distribution
policy. Define an explicit sdist allow-list, for example:

```toml
[tool.hatch.build.targets.sdist]
only-include = ["src", "pyproject.toml", "README.md", "LICENSE"]
```

This default omits repository tests and developer tooling. Include additional
build inputs when needed. If tests are shipped for downstream use, include
their fixtures and helpers and verify they run from the unpacked sdist.
Release validation must assert required and unexpected archive paths, accounting
for generated metadata and files Hatchling always includes. See
[Hatch file selection](https://hatch.pypa.io/latest/config/build/#file-selection)
and the [sdist defaults](https://hatch.pypa.io/latest/plugins/builder/sdist/#default-file-selection).

Keep `__init__.py` small and make public exports deliberate. Use `__all__` when
the package presents a facade. Organize implementation into domain modules,
introducing subpackages when there are meaningful boundaries. For a CLI,
declare `[project.scripts]` and have `__main__.py` call the same function in
`cli.py`, propagating its exit code.

Use `project.version` as the version authority and read the installed version
with `importlib.metadata` when runtime access is needed. If a different version
source is chosen, define it explicitly and validate every derived copy. Do not
silently return a plausible release version from an uninstalled source tree.

### Environments and compatibility

Put runtime requirements in `project.dependencies`, consumer-installable
features in `[project.optional-dependencies]`, and checkout tooling in
`[dependency-groups]`. Put the test runner and test-only plugins in a `test`
group that `dev` includes with `{ include-group = "test" }`, so the tests can
be installed without linters and type checkers. Keep heavy optional test
integrations in separate groups. Set `[tool.uv].default-groups = ["dev"]`
explicitly, and declare the minimum supported uv as a lower bound in
`[tool.uv].required-version` so an older uv fails instead of misreading the
project; the version pinned in CI remains the tested one.

Maintain three separate declarations: `requires-python` for consumers,
`.python-version` for the default development interpreter, and the CI matrix
for verified Python/platform combinations. Override the interpreter explicitly
in matrix jobs. Default `.python-version` to the minimum supported Python so
local coverage and the canonical CI coverage job use the same baseline. A
local run on another interpreter supplements that baseline rather than replacing
it. Confirm that development-tool Python requirements do not
accidentally exclude a supported test interpreter; split tool and test groups
or environments if necessary.

Express `requires-python` as a lower bound without an upper cap. The CI matrix
and classifiers record verified versions. When starting a project, identify
the latest officially released stable Python minor version, excluding alpha,
beta, and release-candidate versions. Set the minimum no more than two minor
releases behind it. For example, if Python 3.15 is the latest stable release,
start with `requires-python = ">=3.13"` or a newer minimum. User and dependency
needs may require a newer floor, but must not lower this starting bound.
This rule applies at project inception; review subsequent support changes
under the project's published compatibility policy rather than automatically
changing existing requirements whenever Python releases a new minor version.

Commit `uv.lock`. After editing dependencies, regenerate it and review the
change. CI starts with `uv sync --locked`; `--frozen` uses the lock without
checking freshness, so it cannot replace that validation. The lock controls
the selected development environment; consumers resolve declared package
requirements independently. See [uv locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/).

Give every direct runtime dependency, including dependencies of published
extras, a verified lower bound where the requirement format permits one.
For conditional requirements, verify each bound in an applicable environment.
Use a disposable minimum-Python environment and `lowest-direct` resolution
over the package's runtime requirements, without applying that strategy to
the development groups or modifying the normal lock. Take the direct test-tool
versions from `uv.lock`, constraining the tested direct runtime
dependencies to the selected minima so the tools cannot silently upgrade them.
If these requirements conflict, adjust the test harness or the declared floor.
Pin only the direct test tools: pinning their locked transitive dependencies
as well conflicts with every runtime floor they share. Do not build this
environment with `uv sync --resolution`, which re-locks the project. The
reference [`test_minimum.py`](references/python-project/dev/scripts/test_minimum.py)
compiles the direct runtime requirements with `uv pip compile --no-deps
--resolution lowest-direct`, then installs them, constrained to those minima,
together with the pinned test tools in one resolution inside a temporary
environment.
This checks direct dependency floors, not every possible combination of
transitive dependencies. Test published extras and meaningful optional
integrations separately. See [uv resolution strategies](https://docs.astral.sh/uv/concepts/resolution/#resolution-strategy).

## 5. One executable workflow

Use `dev/scripts/check.py` as the command owner. It invokes tools with argument
lists and the active Python environment, resolves paths relative to the
repository, and propagates failures. Keep its subcommand definitions in one
place; hooks, CI, and optional Make targets call those definitions.
Use portable Python for orchestration rather than requiring Make on Windows.
Provide `--help` with the available subcommands and print invoked checks so
contributors can inspect failures. uv owns environments; this runner owns
commands. Add an environment runner such as Nox only when its isolation or
matrix management is needed, preserving one authoritative command definition.

Implement the following interfaces:

| Subcommand of `dev/scripts/check.py` | Responsibility |
| --- | --- |
| `lint` | Ruff and repository/configuration checks below; adopted source-header check |
| `type` | The selected typing profile over each checker's configured scope: `--profile compatible`, `exhaustive`, or `all` (default) |
| `test` | pytest without coverage |
| `test-minimum` | Disposable runtime-dependency-floor environment and tests described in the compatibility contract |
| `coverage` | pytest under coverage.py; reports and the configured threshold |
| `docs` | Zensical strict build using the docs dependency group |
| `check` | `lint`, `type`, `coverage`, and `docs`; no autofixing |
| `package` | Shared build, archive, metadata, and installed-artifact checks; no publishing or release-tag requirement |
| `audit` | Known-vulnerability audit of the locked dependencies; needs network access |
| `fmt` | Explicitly requested source and prose fixes and formatting |
| `quick` | Inner-loop composition of `lint`, `type --profile compatible`, and `test`; defines no checks of its own |

The local completion gate is `dev/scripts/check.py check`: all four validation
subcommands above must pass. The full required CI set also includes `package`,
the declared Python/platform correctness matrix, and `test-minimum` for
applicable runtime requirements and extras. Every applicable check must pass
on the exact commit before merging or releasing; skipped checks are not passes.
Invoke subcommands with
`uv run --locked python dev/scripts/check.py <subcommand>`, adding `--group docs`
before `python` for `docs` and `check`. Dependencies are resolved before the
Python runner starts. Run the local completion gate with:

```bash
uv sync --locked --group docs
uv run --locked prek install
uv run --locked --group docs python dev/scripts/check.py check
```

Configure both `pre-commit` and `commit-msg` installation when using a
[Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) hook; keep ordinary file hooks out of the `commit-msg`
stage. Every clone installs its own hooks. Pin uv in CI and document the
required local version. Run Ruff and Python checkers from the locked project
environment; pin any separately downloaded hook environments too. Use local
`language: system` hooks whose entries call these shared commands through
`uv run --locked`. The default commit-time checks are `lint` and
`type --profile compatible`; the `all` profile, tests, coverage, and
documentation builds belong to the completion gate.

Keep tool scope and exclusions in `pyproject.toml`, including `dev/scripts/`,
the Markdown under `docs/` and `dev/`, and maintained utilities under hidden
directories. Whole-project hooks use
`pass_filenames: false`; changing a configuration file must trigger the checks
it affects. Use `always_run: true` for checks that must notice deletions or
configuration-only changes. Merge this stack's hooks with the foundation
blueprint's hooks in one configuration and preserve each
blueprint's ownership of its checks. Use the locked prek runner wherever that
blueprint says `pre-commit`; install one hook manager per clone. Shell-based hooks
retain the foundation blueprint's platform prerequisites. Windows contributors
using those hooks must satisfy those prerequisites; Python correctness tests
do not depend on running the entire hook suite.

`prek run --all-files` selects Git-known files for filename-based hooks; it may
miss untracked new files. The completion gate must discover maintained source
directly as well. Run the configured hook suite once in a Linux CI job so local
installation is not the only enforcement point. CI can distribute completion
subcommands across jobs: when the hook job already runs the full `lint`
scope, separate jobs run `type`, `coverage`, and `docs` without repeating it.
All those required jobs together satisfy the completion gate.
The all-files run does not exercise `commit-msg` hooks. When Conventional
Commits are adopted, enforce them separately in CI against PR commit messages,
or the PR title when squash merging is the required merge policy.

Local hooks reuse the locked environment to avoid separate tool versions and
command lists. The GitHub Actions hook job is the default enforcement service;
pre-commit.ci is optional only after verifying that its environment and network
restrictions support the selected hooks.

## 6. Code quality and tests

### Repository checks

Include file hygiene in `lint`: conflict markers, case-conflicting paths,
broken symlinks, oversized additions, YAML syntax, trailing whitespace, final
newlines, and line endings. Reuse maintained checks such as pre-commit-hooks
through the shared runner, with their Python dependencies in the locked dev
group. Check configuration schemas with `validate-pyproject` and
`check-jsonschema` for GitHub workflows and the selected dependency updater.
Run ShellCheck over maintained shell scripts, including the foundation's
hidden scripts, and Zizmor and actionlint over workflows: schema validation
does not catch invalid expressions or references to undefined jobs and matrix
values. Lock their Python-distributed
runners in the dev group where supported, otherwise pin the executable
separately and document how contributors obtain it.

Build filename lists from tracked and non-ignored untracked maintained files,
including hidden paths, rather than relying on staged changes. Pass explicit
paths to filename-based checks and use `--enforce-all` for
`check-added-large-files` when checking the whole project. Apply documented
exclusions to generated files and fixtures whose contents must be preserved.

Use codespell for spelling and mdformat with locked dialect plugins for
Markdown. Preserve YAML skill frontmatter, GFM tables, and documentation
extensions: explicitly include `mdformat-mkdocs`, `mdformat-gfm`, and
`mdformat-front-matters` in the locked dev group for compatible Zensical
syntax, and enable those extensions when using its Python
API. Verify representative skills and documentation by formatting round-trip
and rendered output; exclude any unsupported dialect rather than rewriting
its meaning. Never run plain CommonMark formatting over those files.
See the [plugin's syntax and dependency documentation](https://github.com/KyleKing/mdformat-mkdocs).
Format Python examples with a verified integration using the selected Ruff
version; preserve intentionally incomplete examples. Include maintained
documentation and utilities under hidden directories.
`lint` checks without modifying files; `fmt` applies the supported fixes.
Hooks call these same commands rather than implementing a second check list.
See the guide's [style checks](https://learn.scientific-python.org/development/guides/style/).

### Python linting and typing

Use Ruff for formatting and the adopted lint rules. Enable the `D` rule family
with `[tool.ruff.lint.pydocstyle].convention = "google"`, relaxing missing
docstring rules where appropriate. Pick the remaining rule families explicitly
or use `ALL` with explained exclusions, and avoid redundant formatters. Adopt
module imports, absolute imports, and import-alias conventions where they help
the public design; allow intentional facade re-exports. Do not assume Ruff
proves that every imported symbol is a module.

Group the type checkers into three profiles, selected with
`type --profile`:

| Profile | Checkers | Scope | Runs |
| --- | --- | --- | --- |
| `compatible` | mypy (strict), Pyright (standard) | Package source and maintained utilities | Commit hook |
| `exhaustive` | Zuban, Pyrefly, ty | The `compatible` scope plus maintained tests | On request |
| `all` | Both sets | Each checker's own scope | Completion gate and CI; blocking |

`compatible` holds the checkers that consumers of a typed package run against
it; `exhaustive` widens the net with independent implementations and covers
the tests, relaxing test signature requirements where appropriate while
checking their bodies, without requiring annotations on every fixture-driven
function. The blocking gate is `all`. Commit hooks run `compatible` only, so
test bodies are type-checked at the completion gate rather than at commit; a
project may run `all` in its hook instead. A project that adopts a narrower
gate records it as a profile deviation.

Configure every checker explicitly; a successful run under an implicit
configuration can differ between the command line, an editor, and CI. Set
Zuban's `mode` in `[tool.zuban]`: under its language server or automatic mode
selection, the presence of that table otherwise selects the default mode, and
that of `[tool.mypy]` the mypy-compatible one. A `[tool.pyrefly]` table
replaces Pyrefly's in-memory migration of mypy or Pyright settings, so state
its `project-includes` and other settings in full. See [Zuban modes](https://docs.zubanls.com/en/latest/usage.html)
and [Pyrefly configuration](https://pyrefly.org/en/docs/configuration/).
Resolve each checker's interpreter from
the active environment and explicitly set each checker's target Python version
to the package minimum, including when its own execution interpreter is newer.
Avoid hard-coded `.venv/bin/python` paths.

Pyright's Python wrapper targets a checker version but may provision Node
and npm assets outside the Python environment. Use `pyright[nodejs]` in the
locked dev group or provision a pinned Node runtime separately, and document
first-run network/cache requirements. Avoid environment overrides that select
an unpinned checker version. See the [wrapper documentation](https://github.com/RobertCraigie/pyright-python).

Keep deliberate invalid input and generated snapshots separate from maintained
test harness code. Exclude data only where checking or formatting it would
destroy the test's purpose. Verify hidden-path discovery and project-mode
exclusions for each checker; a successful exit must not conceal an empty scope.
Use accurate annotations and narrowing, with narrow documented suppressions
only at unavoidable boundaries. Standard `# type: ignore[code]` comments can
affect multiple checkers; do not treat them as private to the checker that
motivated them. Set Pyright's `enableTypeIgnoreComments = false` and use
`# pyright: ignore[rule]` for Pyright-specific exceptions. Likewise set ty's
`respect-type-ignore-comments = false` under `[tool.ty.analysis]` and use
`# ty: ignore[rule]`: ty otherwise treats a `# type: ignore` comment as
suppressing every rule on the line, whatever foreign code it names. Enable
unused-ignore reporting where available, including
`reportUnnecessaryTypeIgnoreComment` for Pyright and `unused-ignore-comment`
for ty. See [ty suppression](https://docs.astral.sh/ty/suppression/) and its
[configuration reference](https://docs.astral.sh/ty/reference/configuration/).
Inspect the unsuppressed diagnostics before adding a shared ignore, then rerun
all adopted checkers for regressions; a passing rerun cannot prove that the
comment has hidden no other diagnostic. See
[Pyright configuration](https://github.com/microsoft/pyright/blob/main/docs/configuration.md).

### Tests and coverage

Require pytest 9 or newer in the development environment and configure its
native TOML section in `pyproject.toml`:

```toml
[tool.pytest]
minversion = "9.0"
testpaths = ["tests"]
strict = true
addopts = ["-ra", "-m", "not network"]
filterwarnings = ["error"]
log_level = "INFO"
markers = ["network: needs network access; deselected by default"]
```

Strict configuration, markers, and expected failures catch mistakes that
coverage cannot. Register custom markers and add narrow, explained warning
exceptions rather than hiding all dependency warnings. Enable `--showlocals`
locally when useful, considering whether traceback values contain secrets.
Keep `tests/` non-importable unless its design requires otherwise. See the
guide's [pytest configuration](https://learn.scientific-python.org/development/guides/pytest/).

Start with focused `tests/test_*.py` files. Add layers such as `unit/`,
`integration/`, `behavior/`, `golden/`, and `perf/` when the suite benefits.
Test supported public behavior, error behavior, and compatibility boundaries.
Use property, differential, corpus, and performance checks when the product's
claims need them; keep expensive external checks scheduled or manually
triggered and document when a change requires them before merging.

Keep tests hermetic by default. Tests do not use the network unless a
registered marker selects them, and the default run deselects that marker.
Write files only under `tmp_path` and change process state through
`monkeypatch`, never in the checkout or the user's home directory. Tests pass
in any order; randomized ordering is an optional way to verify it.

Configure coverage.py with the whole package as `source`, `branch = true`, and
`fail_under = 95` for the default profile, each in its correct table: a threshold
placed under `run` is ignored and the gate never fires.

```toml
[tool.coverage.run]
source = ["project_name"]
branch = true
relative_files = true

[tool.coverage.report]
fail_under = 95
show_missing = true
exclude_also = [
    "^\\s*@(typing\\.)?overload\\s*$",
    "^\\s*raise NotImplementedError\\b",
    "^\\s*class .*\\bProtocol\\b.*\\):",
]
```

This threshold combines statements
and branches; it does not require 95% branch coverage independently.
Extend coverage.py's default exclusions with `exclude_also`; `exclude_lines`
replaces them. List only documented categories of code that cannot
meaningfully execute, each anchored to the start of its statement so that it
cannot match longer names, comments, or strings. Require coverage.py 7.10 or
newer, whose defaults already exclude `if TYPE_CHECKING:` blocks and lines
holding only `...`; state that floor in the dependency group. Treat `# pragma: no cover` like a type suppression: narrow,
explained, never file-wide, and reviewed together with the exclusion list
whenever the gate is reviewed. Verify once that the gate fails on a
deliberately uncovered line. See [coverage exclusions](https://coverage.readthedocs.io/en/latest/excluding.html). Produce
terminal, XML, and HTML reports even when tests or the threshold fail, while
preserving the failing final result. Subprocess execution needs separate
measurement configuration; do not count it implicitly.

By default, the Linux job on the minimum supported Python enforces this
threshold; other matrix jobs run correctness tests without a coverage gate.
If substantial platform-specific code requires combined measurement, collect
compatible branch data in the relevant jobs, configure relative paths and
path mappings, and apply the threshold after combining. Do not silently
exclude platform code to preserve a single-platform score. See
[coverage data paths](https://coverage.readthedocs.io/en/latest/config.html#run-relative-files).

Test architecture or documentation contracts where drift would matter. Ensure
examples run: a test executed by `test` runs every file under `examples/` in a
temporary directory with a timeout and asserts its exit code and selected
output. An editable checkout test run does not establish that a wheel
contains required files or declares every runtime dependency; release
verification must exercise installed artifacts separately.

## 7. Documentation, CI, and release

### Documentation and contributor policy

Keep the README focused on purpose, installation, one working example, and
links. The two documentation folders are separated by reader:

- `docs/` is for people who use the package: usage, public API,
  configuration, limitations, and the concepts needed to use it well.
  Everything in it is published with the site.
- `dev/docs/` is for people and agents who change the package: internal
  architecture, decision records, and maintenance procedures. It is not part
  of the published site.

A page that serves someone who never opens the source goes in `docs/`;
anything else goes in `dev/docs/`. Give each topic one home and link across
rather than copying. `dev/CONTRIBUTING.md` is the entry point for
contributors: it owns the contributor workflow, tool prerequisites, support
matrix, completion gate, and release procedure, and it links to `dev/docs/`
for anything that outgrows a short section. Build Zensical with strict
warning handling.

Consider the [Diátaxis framework](https://diataxis.fr/) for organizing user
documentation: tutorials guide learning, how-to guides address specific tasks,
reference describes APIs and configuration, and explanation develops the
concepts users need. Rationale for the internal design belongs in `dev/docs/`.
Use these distinctions to shape pages and navigation as the documentation
grows, without requiring a fixed directory structure within `docs/`.

The API page may be handwritten; update it alongside public behavior and
cross-check its names and examples against the package. Automated extraction
is optional and requires a separately verified documentation integration.
Zensical is supported by the Scientific Python guide; Sphinx or another engine
is a project choice when cross-references, output formats, or API tooling
justify it. See the guide's [documentation options](https://learn.scientific-python.org/development/guides/docs/).
Keep the foundation blueprint's project instructions concise
and link to `dev/CONTRIBUTING.md`, the pages in `dev/docs/`, and the shared
commands for authoritative details rather than maintaining a second command
reference. Do not keep a separate set of development notes for agents:
`AGENTS.md` stays at the root, where harnesses discover it, and people and
agents read the same pages in `dev/docs/`.

Keep `.github/SECURITY.md` brief: supported release lines and a private vulnerability
reporting channel monitored by the maintainer. Use two-factor authentication
on project services and keep account recovery instructions and recovery codes
in a secure location outside the repository. State the policy for AI-assisted
contributions in a short section of `dev/CONTRIBUTING.md`, headed
`## AI-assisted contributions`, rather than a separate file: disclosure, human responsibility for submitted work, and
expectations for review responses. Link the security policy from contributor
instructions and link that section from `AGENTS.md`; the harness adapters do
not replace contributor policy.

### Continuous integration and maintenance

CI validates PRs and pushes to the integration branch. Sync with `--locked`,
selecting the `docs` group in the documentation job. Run the Linux hook job
and the completion subcommands as described above; test every declared Python
minor version on Linux. Cover at least the minimum and newest supported Python
on Windows using `dev/scripts/check.py test`, without the merged shell-hook suite.
Linux versions other than the coverage baseline also use `dev/scripts/check.py test`.
Add platforms when promised. Static checks run once on their declared
interpreter. Configure `.gitattributes` for LF, use explicit UTF-8 and newline
handling in test writers, and make path and interpreter discovery portable.

Run `dev/scripts/check.py package` in an unprivileged job on PRs and integration
pushes. It delegates to `dev/scripts/release.py` and `dev/scripts/package_smoke.py`
for the artifact validation described below, without requiring a release tag
or a changelog entry for an unreleased version. The same implementation runs
for a release, alongside its additional version and Git-state checks.

Require the full CI set through branch rulesets or equivalent protection on
integration and maintained release branches; the baseline needs no independent
review requirement. Restrict creation of `v*` tags to designated release
maintainers. Use separate tag rulesets for creation and for preventing updates
and deletion, so creation privileges do not also permit rewriting release tags.
Enable immutable releases where available. If the host or plan cannot enforce
these protections, disable automatic tag-triggered publication and require a
trusted release operator to verify branch eligibility and the full required CI
set outside workflow code from the tagged commit before publishing the retained
artifacts. A green local completion gate is insufficient. See [GitHub rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets).

Configure Dependabot or Renovate for reviewed updates to Actions, Python
dependencies and `uv.lock`, and external hooks when present. Group related
updates and require the normal CI checks. Choose a regular schedule and record
how the lock is refreshed; local hooks use the versions from that lock.

Updates do not report vulnerabilities in the versions already locked. Run
`dev/scripts/check.py audit` on a schedule and on integration-branch pushes:
it exports the lock with `uv export` and audits the result with pip-audit,
which does not read `uv.lock` itself. Any advisory fails the audit unless it
is listed as a reviewed, explained ignore; pip-audit has no severity filter.
Keep the audit out of the required PR checks, since new advisories are
unrelated to the change under review, but require a passing audit of the
release commit. uv's own `uv audit` is an alternative once it leaves preview.
See [pip-audit](https://github.com/pypa/pip-audit) and [uv export](https://docs.astral.sh/uv/concepts/projects/export/).

Only trusted integration-branch runs deploy documentation. If deployment
follows another workflow, use the exact verified commit or artifact, not the
branch's newer tip. Give validation read-only permissions and grant deployment
or publishing permissions only to the relevant jobs: declare
`permissions: contents: read` at the top of every workflow and elevate, for
example with `id-token: write`, per job. Cache uv downloads in validation jobs
only, for example with the cache option of `astral-sh/setup-uv`; release
builds and publishing jobs restore no caches. Disable that option explicitly
in those jobs rather than relying on its event-dependent default. See
[token permissions](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token).
Pin external actions to
verified full commit SHAs with readable version comments, and pin tools.
Maintain those pins through reviewed updates. Never run untrusted PR code
with publishing credentials or a privileged `pull_request_target` checkout.
Use workflow schema checks and Zizmor to enforce this policy. See the guide's
[CI security recommendations](https://learn.scientific-python.org/development/guides/security/).

### Release and artifact validation

The default release starts from a `v<version>` tag. A solo maintainer can
initiate it after the required checks pass; no second approver is required.

An automated release follows this contract:

1. Resolve a `v<version>` tag to an immutable commit on the integration branch
   or a protected maintained release branch.
   Require agreement with package metadata, changelog, and any
   other version copies; do not infer review or passing CI from ancestry alone.
2. Verify the full required CI set on that commit, including compatibility
   and applicable dependency-floor jobs, by running it or checking its exact
   commit results. Reject unexplained checkout changes, a stale lockfile,
   inconsistent release metadata, or incomplete required checks.
3. Build into an empty output directory with `uv build --no-sources`. This
   disables uv source overrides during build dependency resolution; it neither
   tests runtime dependency availability nor substitutes for installation
   checks. A development lockfile alone does not pin every isolated build
   requirement. The required backend constraint covers Hatchling only; pin
   or constrain any further build requirements as well. See
   [uv distribution builds](https://docs.astral.sh/uv/concepts/projects/build/)
   and its [CLI reference](https://docs.astral.sh/uv/reference/cli/#uv-build).
4. Validate the wheel and sdist against the archive policy. Install
   each independently into a fresh environment outside the checkout, with only
   declared runtime dependencies, at least on the minimum supported Python.
   Verify every promised extra from the built artifacts in separate environments
   or documented compatible combinations. Import the public API, check installed
   version and `py.typed`, run representative behavior, and exercise CLI entry
   points when present. Do not let `PYTHONPATH`, an editable install, or a
   cached project wheel substitute for building the sdist.
   Keep the smoke assertions standard-library-only apart from imports of the
   installed package and its declared dependencies; test tools must not mask
   missing runtime requirements. Validate distribution metadata and README
   rendering with `twine check --strict`. Assert that the `Metadata-Version`
   of every archive equals the declared core metadata version. Lock
   metadata-compatible tools in the dev group: at least `twine>=7`, the first release that
   uploads Metadata 2.5, and `packaging>=26.0`, and confirm that the pinned publishing
   action bundles a compatible Twine. See the [Twine changelog](https://twine.readthedocs.io/en/stable/changelog.html),
   the [packaging changelog](https://packaging.pypa.io/en/stable/changelog.html),
   and the [core metadata specification](https://packaging.python.org/en/latest/specifications/core-metadata/).
5. Retain those exact verified artifacts with a hash manifest. A separate
   publishing job creates the public GitHub release and, only if enabled,
   publishes to PyPI using those files. Use OIDC trusted publishing, binding
   each PyPI/TestPyPI publisher to the exact repository, workflow filename,
   and publishing environment name; restrict that environment to release refs.
   Document any service limitation requiring another authentication method.
   The job retrieves the verified artifacts and does not build, install, or
   import project code. Retain publisher-provided attestations when supported.
   Release builds and publishing jobs must not restore caches. Serialize all
   publication triggers per version without cancelling an in-progress publish:
   give the publishing job a `concurrency` group keyed on the release ref with
   `cancel-in-progress: false`. Scope the group to that job so validation
   reruns are not queued behind it. The group prevents concurrent publishes,
   not duplicate ones: a newer pending run replaces an older pending one, so
   the hash checks remain the safeguard. See
   [concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency).
   Recover partial publication using the retained artifacts and only the failed
   steps, verifying already published files against their hashes; never rebuild,
   overwrite an existing tag, or replace an occupied version on retry.

Configure publisher identity according to [PyPI's trusted-publisher documentation](https://docs.pypi.org/trusted-publishers/adding-a-publisher/).

Manual release dispatch is optional. If implemented, resolve its input to the
immutable tag/commit before validation, apply the same checks, and document
input handling. Dispatch the workflow on the release tag ref allowed by the
publishing environment; a tag supplied only as an input to a run on another
ref is insufficient. Require any tag input to match that execution ref. See
[workflow dispatch refs](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch).
It uses the same publication serialization and recovery rules
as tag-triggered releases. Keep this orchestration outside ordinary check commands.

Installation from a repository, publication of release artifacts, and
publication to a package index are distinct capabilities. State which are
supported and document any repository/environment setup required for release.

## 8. Acceptance checklist

- [ ] Declare distribution/import names, Python/platform support, dependency floors, license, and profile deviations; verify the starting Python minimum against the [starting rule](#environments-and-compatibility). ([§2](#2-default-profile-and-project-decisions))
- [ ] Create the `src/` package, public API, typed marker, and any CLI entry points. ([§3](#3-repository-layout))
- [ ] Define metadata with an explicit core metadata version, explicit wheel/sdist contents, a backend build constraint, dependency groups, interpreter pin, and committed lock. ([§4](#4-package-and-dependency-contracts))
- [ ] Implement shared check commands; configure Ruff, the typing profiles, pytest, coverage, and strict docs. ([§5](#5-one-executable-workflow), [§6](#6-code-quality-and-tests))
- [ ] Configure every type checker explicitly, including its mode, scope, and target Python; enable unused-suppression reporting and checker-specific ignore comments. ([typing](#python-linting-and-typing))
- [ ] Write README, contributor instructions, changelog, security policy, user docs in `docs/`, and development docs such as architecture in `dev/docs/`, including the AI-assisted contribution section. ([documentation](#documentation-and-contributor-policy))
- [ ] Configure ignore rules, LF checkout, and any adopted source-header policy. ([§3](#3-repository-layout), [CI](#continuous-integration-and-maintenance))
- [ ] Install one locked prek hook setup per clone, including commit-message validation when adopted; validate hooks on Linux CI. ([§5](#5-one-executable-workflow))
- [ ] Verify the completion gate and compatibility tests on the declared interpreters and platforms. ([CI](#continuous-integration-and-maintenance))
- [ ] Require the full CI set through branch protection; restrict release-tag creation and prevent updates/deletion, documenting any host limitations and trusted publishing fallback. ([CI](#continuous-integration-and-maintenance))
- [ ] Run shared package validation on PRs; configure repository/schema/shell/workflow checks and reviewed dependency updates. ([repository checks](#repository-checks), [CI](#continuous-integration-and-maintenance))
- [ ] Test runtime dependency floors separately from development-tool resolution; define the coverage-gating job. ([compatibility](#environments-and-compatibility), [coverage](#tests-and-coverage))
- [ ] Place coverage settings in their correct tables, review the exclusion list and pragmas, confirm the gate fails on a deliberately uncovered line, and produce reports when tests or the threshold fail. ([coverage](#tests-and-coverage))
- [ ] Keep tests hermetic: no network by default, files under `tmp_path`, order-independent. ([tests](#tests-and-coverage))
- [ ] Declare read-only default workflow permissions; cache only in validation jobs; serialize the publishing job. ([CI](#continuous-integration-and-maintenance), [release](#release-and-artifact-validation))
- [ ] Schedule the dependency audit and require it for releases; keep its ignore list reviewed. ([CI](#continuous-integration-and-maintenance))
- [ ] Run every example from the test suite. ([tests](#tests-and-coverage))
- [ ] Configure documentation deployment and release verification/publication. ([release](#release-and-artifact-validation))
- [ ] Assert archive contents and `Metadata-Version`, and install both wheel and sdist, including promised extras, independently outside the checkout before release. ([release](#release-and-artifact-validation))
- [ ] Separate artifact validation from privileged publishing; configure SHA pins, environment-bound trusted publishers, and secure account recovery. ([release](#release-and-artifact-validation))
