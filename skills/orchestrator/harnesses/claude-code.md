# Claude Code

Delegation is the `Agent` tool with `model` and `effort`. Every call sets both from the table. This skill is the explicit instruction the `effort` parameter asks for. Use a named `subagent_type`, never `"fork"`: a fork runs on the orchestrator's own model and ignores both parameters. Pick `subagent_type` by the work: `Explore` for read-only search, `Plan` for an implementation plan, `general-purpose` for anything that edits files or runs commands. Where the `Agent` tool says that a subagent runs in the background, its result arrives as a notification: do not poll, and do not read its output file. Continue a subagent with `SendMessage` to its agent ID or name; it keeps its context.

| Row | model | effort |
|---|---|---|
| find | `haiku` | `medium` |
| run | `haiku` | `medium` |
| summarize | `haiku` | `high` |
| build | `sonnet` | `high` |
| hard | `opus` | `medium` |
| expert | `opus` | `high` |

Where the price table at https://platform.claude.com/docs/en/about-claude/pricing lists a higher price for prompts over a token limit on the `haiku` model, keep each `haiku` subagent below that limit. Split a large reading task across several subagents.

The top model is `fable` at `high`; it costs much more than the `expert` row. The top model and a subagent at effort `xhigh` or `max` need the user's approval (see "Steps the user approves" in `SKILL.md`).

Where the claude-in-chrome tools are available, manual browser tests run in the user's Chrome session through a `general-purpose` subagent. The brief names the start URL, the logged-in user, and the read-only rule. Where the URL of a page carries a secret key, as an admin backend often does, the brief says to reach the page by clicking through the menu.
