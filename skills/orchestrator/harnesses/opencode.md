# OpenCode

Delegation is the `subagent` tool with `agent`, `description`, `prompt`, and `model`. Where the schema shows a `task` tool instead, the agent parameter is `subagent_type` and the continuation parameter is `task_id`.

Every call sets `model` as `providerID/modelID`, or as `providerID/modelID#variant`. The tool's own description says to set `model` only when the user asks for it: this skill is that request. A variant is a named option of one model and often carries the effort, for example `#high`. Variant names differ per model, and an unknown variant fails, so a model without a variant for the effort of a row gets none. The `models` tool lists the exact ids.

Pick `agent` from the subagents the tool lists: a read-only one for search and reviews, a general one for anything that edits files or runs commands.

The models come from the providers configured in OpenCode. When OpenRouter is available, use the table below unless the user's instructions name a model for a row. The table also applies when other providers are configured. Tell the user to start the orchestrator session with `openrouter/minimax/minimax-m4#max`, selected with `/models`.

| Row | Model |
|---|---|
| find, run | `openrouter/deepseek/deepseek-v4.1-flash-1017#low` |
| summarize | `openrouter/deepseek/deepseek-v4.1-flash-1017#high` |
| build | `openrouter/minimax/minimax-m4#high` |
| hard, expert | `openrouter/minimax/minimax-m4#max` |
| top | none; ask the user before choosing a model outside this table |

The `hard` and `expert` rows deliberately share the session model and effort. Say once that these subagents cost the same price per token as the session. There is no stronger configured row. If either row falls short, stop and ask the user.

Check every ID and variant in the `models` tool at session start. If one is unavailable, follow "Rows without a model" and ask the user for a replacement. Without OpenRouter, bind the rows as "Binding the rows to models" in `SKILL.md` describes. A GitHub Copilot subscription offers both ranked families, GPT and Claude. OpenCode needs no agent files from this skill.

Continue a subagent by passing the `sessionID` from its result on the next call. That reaches a running subagent and a finished one.
