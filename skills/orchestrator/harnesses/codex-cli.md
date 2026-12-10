# Codex CLI

Delegation is the `spawn_agent` tool with the task message, `model`, and `reasoning_effort`. Where the schema has `task_name`, it is required: lowercase letters, digits, and underscores. Every call sets `model` and `reasoning_effort`. The tool's own description says to set them only when the user or a skill asks for it: this skill is that request. Take the exact model id from the overrides that `spawn_agent` lists.

Start the subagent without the history of this session. Where the schema has `fork_context`, leave it out or set it to `false`. Where it has `fork_turns`, set it to `"none"`: an omitted `fork_turns` forks the full history, and such a fork runs on the model and effort of this session and ignores the override.

Where the schema has `agent_type`, pick it by the work: `explorer` for search and other read-heavy work, `worker` for anything that edits files or runs commands, `default` for the rest. Where it has none, the row decides `model` and `reasoning_effort` only. Where the description of `spawn_agent` says that a subagent can spawn its own subagents, the brief tells it not to: this session decides every delegation and its row. A custom agent file that sets its own model overrides the model of the call. Such files are by default under `~/.codex/agents/`.

Codex runs OpenAI models by default: the rows bind to the GPT column of "Ranked families" in `SKILL.md` and to the efforts named there. With another model provider configured, follow "Binding the rows to models" in `SKILL.md`.

Two steps need the user's approval (see "Steps the user approves" in `SKILL.md`): the `sol` model at `xhigh` or `max`, and the `astra` model at `high`. Propose them in the order of their cost: `sol` at `xhigh`, then `sol` at `max`, then `astra`. Use `max` only where the schema offers it for that model.

`wait_agent` waits for an update from the subagents. Where its description says that it does not return the content, it only reports which agents have updates, and the final answer of a subagent is delivered to this session when the subagent finishes. Continue a subagent with `send_input` to its id, or with `followup_task` to its task name where the schema has that tool instead of `send_input`. Where the schema has `resume_agent`, it reopens a closed subagent. Where the schema has `close_agent`, close a subagent when its subtask is done.
