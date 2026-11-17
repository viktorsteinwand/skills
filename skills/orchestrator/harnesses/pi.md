# pi

pi delegates through an extension, and which one is installed is the user's choice. Without a subagent extension pi cannot delegate: follow the no-delegation rule under "The harness" in `SKILL.md`.

Build the profile from the tool schema of the installed extension, with the four points for a harness without a file under "The harness file" in `SKILL.md`.

The models come from the providers the user configured in pi:

- With a GitHub Copilot subscription, the rows bind to the tables in `harnesses/copilot-cli.md`, including the two escalations, and to the same effort where the extension has one. The `agent_type` column there belongs to Copilot CLI and does not apply. Confirm the exact model string pi's Copilot provider expects before use.
- With another provider or a gateway, follow "Binding the rows to models" in `SKILL.md`.

Example: `pi-subagents` (<https://github.com/nicobailon/pi-subagents>), from the documentation of its version 0.89.0, as of 2026-11-17.

- Delegation is the `subagent` tool with `agent`, `task`, and `model`. A fresh session may list only the loader `subagents_enable`; call it, and `subagent` is available on the next request.
- `model` is `provider/id:thinking`, for example `github-copilot/gpt-6-luna:medium`. Without `model`, the builtin agents run on the pi default model or the model of this session. `{ action: "models" }` lists the exact model ids.
- Builtin agents by work: `scout` for codebase search, `reviewer` for a read-only review, `worker` for anything that edits files or runs commands, `delegate` for general work that should run close to this session, `oracle` for a second opinion before acting.
- Continue a subagent with `{ action: "resume", id: "<run-id>", message: "..." }`. It starts a new child from the stored session of the earlier run.
