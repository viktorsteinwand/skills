# Codex CLI

Delegation is the `spawn_agent` tool with the task message, `agent_type`, `model`, and `reasoning_effort`. Every call sets `model` and `reasoning_effort`. The tool's own description says to set them only when the user or a skill asks for it: this skill is that request. Take the exact model id from the overrides that `spawn_agent` lists.

Start the subagent without the history of this session. Where the schema has `fork_context`, leave it out or set it to `false`. Where it has `fork_turns`, set it to `"none"`: an omitted `fork_turns` forks the full history, and such a fork runs on the model and effort of this session and ignores the override.

Pick `agent_type` by the work: `explorer` for search and other read-heavy work, `worker` for anything that edits files or runs commands, `default` for the rest. A custom agent file that sets its own model overrides the model of the call. Such files are by default under `~/.codex/agents/`.

Codex runs OpenAI models by default: the rows bind to the GPT column of "Ranked families" in `SKILL.md` and to the efforts named there. With another model provider configured, follow "Binding the rows to models" in `SKILL.md`.

Two steps need the user's approval (see "Steps the user approves" in `SKILL.md`): the `sol` model at `xhigh` or `max`, and the `astra` model at `high`. Propose them in the order of their cost: `sol` at `xhigh`, then `sol` at `max`, then `astra`. On the Artificial Analysis Intelligence Index, `sol` at `max` scored about the same as `astra` at `high`, and its benchmark run cost about a third. Use `max` only where the schema offers it for that model.

Collect a result with `wait_agent`. Continue a subagent with `send_input` to its id, or with `followup_task` where the schema has that tool instead; `resume_agent` reopens a closed one. Close a subagent with `close_agent` when its subtask is done.
