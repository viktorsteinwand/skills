# GitHub Copilot CLI

The facts below come from GitHub Copilot CLI 1.0.82, its changelog, and the GitHub documentation, as of 2026-11-17.

The models come from the GitHub Copilot subscription. Which models are enabled changes over time. Read the current model list at session start and pick from what is enabled; do not assume a model named here is on, and do not treat one as permanently off. When the model of a row is not enabled, take the newest enabled model of the same tier from "Ranked families" in `SKILL.md`. pi and OpenCode with a GitHub Copilot subscription draw from the same models and use the tables below.

Delegation is the `task` tool with `agent_type`, `model`, and `reasoning_effort`. Every call sets all three explicitly from the table. This skill explicitly instructs and authorizes passing both `model` and `reasoning_effort`. Use only the named agents. When the `task` tool does not offer them, tell the user to copy the files from this skill's `copilot-agents/` folder into the agents directory of their Copilot CLI, by default `~/.copilot/agents/`. The agent file supplies its role, tool access, and default model; the call supplies the selected model and effort. Do not rely on a `reasoningEffort` frontmatter field to select effort. Leave personal `settings.json`, `config.json`, and `/subagents` preferences unchanged.

Continuing a subagent: Copilot CLI 1.0.82 lists the tools `write_agent` and `read_agent`, and its changelog says a follow-up message reaches a running subagent. Confirm in the installed tool schema how a subagent is kept running. Without these tools, put the dependent steps into one brief.

| Row | model | reasoning_effort | agent_type |
|---|---|---|---|
| find | `gpt-6-luna` | `medium` | `luna-read` |
| run | `gpt-6-luna` | `medium` | `luna-mechanical` |
| summarize | `gpt-6-luna` | `medium` | `luna-summary` |
| build | `gpt-6.1-terra` | `high` | `terra-general` |
| hard | `gpt-6.1-sol` | `medium` | `sol-complex` |
| expert | `gpt-6.1-sol` | `high` | `sol-complex` |

The `hard` and `expert` rows use the same model and agent. The effort separates them.

The tables bind the GPT family. For a task on the Claude family, take the model of the same tier: `haiku` for `luna`, `sonnet` for `terra`, `opus` for `sol`, `fable` for `astra`. Keep the effort and the `agent_type` of the row; only `summarize` on `haiku` runs at `high`. The agent file sets only the default model; the model of the call replaces it.

Top model and higher effort need the user's approval (see "Steps the user approves" in `SKILL.md`):

| Escalation | model | reasoning_effort | agent_type |
|---|---|---|---|
| Higher effort | `gpt-6.1-sol` | `xhigh` | `sol-complex` |
| Top model | `gpt-6-astra` | `high` | `astra-high` |

Propose the higher effort first; it is the cheaper step. On the Artificial Analysis Intelligence Index of 2026-11-17, `gpt-6.1-sol` at `xhigh` scored 52.5 and `gpt-6-astra` at `high` 54.8, and the benchmark run of the first cost less than a quarter of the second. The Copilot CLI documentation names the level `max` for Anthropic models only: on the Claude family the higher effort is `xhigh` or `max`.
