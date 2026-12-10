# GitHub Copilot CLI

Delegation is the `task` tool with `agent_type`, `model`, and `reasoning_effort`. Every call sets all three: `agent_type` and `reasoning_effort` from the table, `model` from the binding. This skill is the explicit instruction to pass `model` and `reasoning_effort`. Leave `settings.json`, `config.json`, and `/subagents` preferences unchanged.

Copilot offers GPT and Claude models. The table names a tier; bind it as "Binding the rows to models" in `SKILL.md` describes, and name the bound model in the announcement. Where the user's instructions leave a row open and name no family, do not pick one: ask the user once, before the first subagent.

| Row | Tier | reasoning_effort | agent_type |
|---|---|---|---|
| find | cheap | `medium` | `luna-read` |
| run | cheap | `medium` | `luna-mechanical` |
| summarize | cheap | `medium` | `luna-summary` |
| build | mid | `high` | `terra-general` |
| hard | strong | `medium` | `sol-complex` |
| expert | strong | `high` | `sol-complex` |

Cheap is `luna` or `haiku`, mid `terra` or `sonnet`, strong `sol` or `opus`, top `astra` or `fable`. The agent names hold for every model: the agent file sets the instructions and the tools, and the `model` of the call decides what runs. On a `haiku` model, `summarize` runs at `high`.

Two steps need the user's approval (see "Steps the user approves" in `SKILL.md`). Propose them in this order:

| Step | Tier | reasoning_effort | agent_type |
|---|---|---|---|
| Higher effort | strong | `xhigh`, or `max` where the tool offers it | `sol-complex` |
| Top model | top | `high` | `astra-high` |

Where the `task` tool has a `sync` and a `background` mode, a follow-up needs a subagent that was started in `background` mode: `write_agent` reaches it, and `read_agent` reads its result. A subagent started in `sync` mode takes no message. Without `write_agent` and `read_agent`, put the dependent steps into one brief.

## Agent files

The `agent_type` values are the agent files in this skill's `copilot-agents/` folder. Each file sets a description and a default model; `luna-read` also limits the tools to reading and searching. The default applies only when a call names no model.

When the `task` tool does not list these agents, ask the user once, before the first subagent. The built-in agents are no substitute and no answer option. The question:

- lists each agent file with the `model` line it sets,
- names the target directory, the output of `echo "${COPILOT_HOME:-$HOME/.copilot}/agents"`,
- offers exactly two answers: install with these defaults, or install with other models the user names.

Copy the files into that directory with the chosen `model` lines. The running session does not load them: tell the user to start a new session and give the task again, then end the task.
