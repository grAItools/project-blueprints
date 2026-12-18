# Directory Update Log

## 2026-12-18
* **Update**: Linked the [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) conventions where the [Python baseline](python-project.md) and [community extension](python-project-community.md) discuss changelogs and commit messages; the [reference project](references/python-project/README.md) changelog and its release check now use Keep a Changelog headings.

## 2026-12-08
* **Update**: Separated the documentation folders of the [Python baseline](python-project.md): `docs/` holds published user documentation only and `dev/docs/` holds development documentation for people and agents, including internal architecture; aligned the [community extension](python-project-community.md) and the [reference project](references/python-project/README.md).
* **Creation**: Added a working [reference project](references/python-project/README.md) for the [Python baseline](python-project.md), checked by this repository's CI; the baseline gained a `test` dependency group, a dependency-floor recipe, a minimum uv version, a dependency audit, enforced examples, actionlint, and a `quick` command.
* **Update**: Revised the [Python baseline](python-project.md) after a multi-agent review: explicit core metadata 2.5 with a constrained build backend, three typing profiles (`compatible`, `exhaustive`, `all`) adding ty, coverage tables and exclusion policy, hermetic-test defaults, named GitHub permission/cache/concurrency mechanisms, completed sources, and a section-linked checklist; aligned the [index](index.md) and [community extension](python-project-community.md).
* **Update**: Grouped development documentation and tooling of the [Python baseline](python-project.md) under `dev/` (`dev/CONTRIBUTING.md`, `dev/scripts/`), moved `SECURITY.md` to `.github/`, and replaced the separate `AI_POLICY.md` with a section of the contributor instructions; aligned the [community extension](python-project-community.md).

## 2026-11-09
* **Update**: Converted the repository into an OKF v0.2 knowledge bundle; established [knowledge/](.) as the bundle root with [index](index.md) and [log](log.md). Addressed independent PR review findings in 92e1f94 (sources completion, log completeness, verbatim descriptions). Extracted the embedded sync script to [references/sync-skills.sh](references/sync-skills.sh) in 2461753 and restored the original prose around the link in e49256c.

## 2026-10-31
* **Update**: Finalized Python project profiles and release safeguards; merged PR #1 (audit-scientific-python-guide-blueprint).
* **Creation**: Split Python blueprint into baseline and [community extension](python-project-community.md).
* **Creation**: Established the [harness-agnostic project foundation](harness-agnostic-project.md).
* **Creation**: Added the initial [Python project development stack blueprint](python-project.md).

## 2026-10-30
* **Update**: Revised the agent-agnostic guide after review and simplified it.
* **Creation**: Added the agent-agnostic repository guide and README.
