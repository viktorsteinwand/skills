# Claude Code

The facts below come from the tool schema of Claude Code 2.1.326 and the Claude Code documentation, as of 2026-11-17.

Delegation is the `Agent` tool with `model` and `effort`. Every call sets both explicitly from the table. This skill is the explicit instruction the `effort` parameter asks for. Use a named `subagent_type`, never `"fork"`: a fork runs on the orchestrator's own model and ignores both parameters. Pick `subagent_type` by the work: `Explore` for read-only search, `Plan` for an implementation plan, `general-purpose` for anything that edits files or runs commands. Continue a subagent with `SendMessage` to its agent ID or name; it keeps its context.

| Row | model | effort |
|---|---|---|
| find | `haiku` | `medium` |
| run | `haiku` | `medium` |
| summarize | `haiku` | `high` |
| build | `sonnet` | `high` |
| hard | `opus` | `medium` |
| expert | `opus` | `high` |

Top model is `fable` at `high`; it costs much more than the `expert` row. The top model and a subagent at effort `xhigh` or `max` need the user's approval (see "Steps the user approves" in `SKILL.md`).

Where the claude-in-chrome tools are available, manual browser tests run in the user's Chrome session through a `general-purpose` subagent. The brief names the start URL, the logged-in user, and the read-only rule. Where the URL of a page carries a secret key, as an admin backend often does, the brief says to reach the page by clicking through the menu.
