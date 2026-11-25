# GitHub Copilot CLI

The facts below come from GitHub Copilot CLI 1.0.82, its changelog, and the GitHub documentation, as of 2026-11-17. The `model` field of the agent files was checked in the GitHub documentation on 2026-11-25.

The models come from the GitHub Copilot subscription. It offers both ranked families, GPT and Claude. Which models are enabled changes over time. Read the current model list at session start and pick from what is enabled; do not treat a model as permanently off. pi and OpenCode with a GitHub Copilot subscription draw from the same models and use the tables below.

The tables name a tier, not a model. Bind each row as "Binding the rows to models" in `SKILL.md` describes: a model the user's instructions name for the row, otherwise the newest enabled model of that tier in the family the instructions name. When the instructions leave a row open and name no family, do not pick one: ask the user once, before the first subagent, which family or which models to use, as "Ranked families" in `SKILL.md` describes. Name the bound model in the one-line announcement.

Delegation is the `task` tool with `agent_type`, `model`, and `reasoning_effort`. Every call sets all three explicitly: `agent_type` and `reasoning_effort` from the table, `model` from the binding. This skill explicitly instructs and authorizes passing both `model` and `reasoning_effort`. Use only the named agents. When the `task` tool does not offer them, install them before the first subagent. Show the user the `model` each file in this skill's `copilot-agents/` folder sets, and ask once whether to keep these defaults or which model each agent gets. Then copy the files into the agents directory of the Copilot CLI, by default `~/.copilot/agents/`, with the `model` lines the user chose. The agent file supplies its role, its tool access, and a default model. The default applies only when a call names no model, so the call still names the bound model. Do not rely on a `reasoningEffort` frontmatter field to select effort. Leave personal `settings.json`, `config.json`, and `/subagents` preferences unchanged.

Continuing a subagent: Copilot CLI 1.0.82 lists the tools `write_agent` and `read_agent`, and its changelog says a follow-up message reaches a running subagent. Confirm in the installed tool schema how a subagent is kept running. Without these tools, put the dependent steps into one brief.

| Row | tier | reasoning_effort | agent_type |
|---|---|---|---|
| find | cheap | `medium` | `luna-read` |
| run | cheap | `medium` | `luna-mechanical` |
| summarize | cheap | `medium` | `luna-summary` |
| build | mid | `high` | `terra-general` |
| hard | strong | `medium` | `sol-complex` |
| expert | strong | `high` | `sol-complex` |

The `hard` and `expert` rows use the same tier and agent. The effort separates them.

The tiers are those of "Ranked families" in `SKILL.md`: cheap is `luna` or `haiku`, mid `terra` or `sonnet`, strong `sol` or `opus`, top `astra` or `fable`. The agent names come from the GPT tiers and hold for every family and for a model the user's instructions name. Keep the effort and the `agent_type` of the row; only `summarize` on a `haiku` model runs at `high`.

Top model and higher effort need the user's approval (see "Steps the user approves" in `SKILL.md`):

| Escalation | tier | reasoning_effort | agent_type |
|---|---|---|---|
| Higher effort | strong | `xhigh` | `sol-complex` |
| Top model | top | `high` | `astra-high` |

Propose the higher effort first; it is the cheaper step. The Copilot CLI documentation names the level `max` for Anthropic models only: on the Claude family the higher effort is `xhigh` or `max`.
