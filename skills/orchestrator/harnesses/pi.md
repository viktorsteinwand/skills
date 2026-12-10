# pi

pi delegates through a subagent extension. Without one, pi cannot delegate: follow the no-delegation rule under "The harness" in `SKILL.md`. With one, build the profile from the extension's tool schema, as "The harness file" in `SKILL.md` describes.

The models come from the providers configured in pi. Bind the rows as "Binding the rows to models" in `SKILL.md` describes. A GitHub Copilot subscription offers both ranked families, GPT and Claude. pi needs no agent files from this skill.

Example: `pi-subagents` (<https://github.com/nicobailon/pi-subagents>).

- Delegation is the `subagent` tool with `agent`, `task`, and `model`. A fresh session may list only the loader `subagents_enable`; call it, and `subagent` is available on the next request.
- `model` is `provider/id:thinking`, for example `github-copilot/gpt-6-luna:medium`. `{ action: "models" }` lists the exact ids. Without `model` and without a configured override for the agent, a builtin agent runs on `subagents.defaultModel` where that is set, otherwise on the model of this session, so every call sets it.
- Builtin agents by work: `scout` for codebase search, `reviewer` for a read-only review, `worker` for anything that edits files or runs commands, `delegate` for general work close to this session, `oracle` for a second opinion before acting.
- Continue a subagent with `{ action: "resume", id: "<run-id>", message: "..." }`. It starts a new child from the stored session of the earlier run.
