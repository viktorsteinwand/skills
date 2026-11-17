# OpenCode

The facts below come from the OpenCode documentation and source for version 2, as of 2026-11-17. Version 1 names the tool `task`, with `subagent_type` and `task_id`.

Delegation is the `subagent` tool with `agent`, `description`, `prompt`, and `model`. Every call sets `model` explicitly as `providerID/modelID`, or as `providerID/modelID#variant`. A variant is a named option of one model and often carries the reasoning effort, for example `#high`. The variant names differ per model, and an unknown variant fails with a model-resolution error. A model without a variant for the effort of a row gets none. The tool's own description says to set `model` only when the user asks for it: this skill is that request. Look the exact ids up with the `models` tool. Pick `agent` from the subagents the tool lists: a read-only one for search and reviews, a general one for anything that edits files or runs commands.

OpenCode has no fixed set of models; the providers the user configured decide:

- With a GitHub Copilot subscription as provider, the rows bind to the tables in `harnesses/copilot-cli.md`, including the two escalations. The effort of a row is the variant of that name. The `agent_type` column there belongs to Copilot CLI and does not apply.
- With another provider or a gateway, follow "Binding the rows to models" in `SKILL.md`.

Continue a subagent by passing the `sessionID` from its result on the next call. That reaches a running subagent and a finished one.
