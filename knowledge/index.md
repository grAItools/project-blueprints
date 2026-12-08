---
okf_version: "0.2"
---

# Project Blueprints

Recommended project blueprints for modern software development processes
leveraging coding agents.

* [Harness-Agnostic Project Blueprint](harness-agnostic-project.md) - Standalone foundation for sharing instructions, skills, and tool configuration across supported AI coding harnesses, for both new and existing project repositories.
* [Python Project Repository Blueprint](python-project.md) - Shared Python baseline for solo maintainers and small teams, with strong automated checks and little coordination overhead.
* [Python Project Community Extension](python-project-community.md) - Extends the Python baseline with contributor governance, compatibility commitments, downstream testing, and shared release/access processes, including applicable Scientific Python SPEC guidance.

Use the foundation, then the Python baseline. Add the community extension when
external contributions, shared maintainership, downstream consumers, or ecosystem
commitments need formal coordination. Tool configuration and commands are owned
by the baseline and inherited by the extension, including the `all` typing
profile as the blocking gate.

Blueprints link only to their prerequisites; this index owns profile selection.

## Credits

Harness integration reference: [davidgibsonp's gist](https://gist.github.com/davidgibsonp/337be9b80b3f03eccd188235c287bb05).
