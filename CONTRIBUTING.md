# Contributing

## Commit messages

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/).
Start the subject with one of these types, an optional scope in parentheses,
and an optional `!` for a breaking change:

| Type | Use for |
| --- | --- |
| `docs` | Blueprint, index, log, and README changes |
| `feat` | New reference material, such as a reference project or script |
| `fix` | Corrections to reference code or scripts |
| `refactor` | Restructuring reference code without changing behavior |
| `test` | Tests of reference code |
| `ci` | Workflows under `.github/` |
| `build`, `chore`, `perf`, `revert`, `style` | As defined by the convention |

For example: `docs: link Keep a Changelog where the changelog is discussed`.

The `Commit messages` workflow checks the title of every pull request and the
subject of each of its commits, except merge commits. Earlier history is not
rewritten.
