# Changelog

## v0.2.1 — CoreChestra

- The skill now lives in `skills/corechestra`. Invoke it with `$corechestra`. Move the old `agent-orchestration` installation out of skill search paths before migrating your instructions.
- **Privacy change** — The context monitor requires `--allow-local-logs` on every invocation. With no flag it exits with status 2 and `consent_required` before opening local records. Only use it with explicit permission for the selected scope.
- Added a project installation ZIP, a SHA-256 checksum and a repeatable build with a fixed file list. The ZIP includes the MIT license and an empty handoff template.
- Added English and Korean installation, upgrade, removal, compatibility and privacy guidance. The team diagrams illustrate a fictional project.

## v0.2.0 — Agent Orchestration

Introduced local context estimates for a thread or its workers and guidance for rotation and handoffs. This tag uses the former name and predates the explicit consent flag.

## v0.1.0 — Agent Orchestration

Initial delegation, review and handoff guidance.
