# Architecture

Development documentation: this page is for contributors, human and agent,
and is not part of the published site. User documentation lives in `docs/`.

- `project_name.api` holds the behavior. It has no dependency on the CLI.
- `project_name.__init__` re-exports the public names. Users import from
  `project_name`; `api` is its implementation, and `cli` is internal.
- `project_name.cli` parses arguments and calls the API. `__main__` only
  delegates to it, so `python -m project_name` and the `project-name` script
  behave the same.
