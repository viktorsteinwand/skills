# Viktor Steinwand Skills

Skills for AI coding agents such as Claude Code, GitHub Copilot CLI, Codex CLI, pi, OpenCode, and Hermes Agent. A skill is a folder with a `SKILL.md` file. The agent loads it when the user invokes the skill.

## Skills

| Skill | What it does |
| --- | --- |
| [`orchestrator`](skills/orchestrator/SKILL.md) | Session mode for an expensive model. The session plans, writes the code changes, and runs short checks itself. It hands broad reading, long runs, and reviews to cheaper subagents and evaluates their results. |

## Install

Copy the whole skill folder, for example `skills/orchestrator`, into the skills directory of your harness. A harness is the agent software that runs the model, such as Claude Code or Codex CLI. `SKILL.md` reads further files of the folder by relative path, so the folder must stay complete.

| Harness | Skills directory for one user | Skills directory in a project |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| GitHub Copilot CLI | `~/.copilot/skills/` or `~/.agents/skills/` | `.github/skills/`, `.claude/skills/`, or `.agents/skills/` |
| Codex CLI | `~/.agents/skills/` | `.agents/skills/` |
| pi | `~/.pi/agent/skills/` or `~/.agents/skills/` | `.pi/skills/` or `.agents/skills/` |
| OpenCode | `~/.config/opencode/skills/`, `~/.claude/skills/`, or `~/.agents/skills/` | `.opencode/skills/`, `.claude/skills/`, or `.agents/skills/` |
| Hermes Agent | `~/.hermes/skills/` | `.hermes/skills/` or `.agents/skills/`, after `hermes skills trust` |

These are the default paths from the documentation of each harness. An installation can move them, for example with `COPILOT_HOME`, `PI_CODING_AGENT_DIR`, or `HERMES_HOME`. On Windows a harness can use another default, as Hermes Agent does.

Two harnesses need more than the skill folder:

- GitHub Copilot CLI needs the agent files. Copy `skills/orchestrator/copilot-agents/*.agent.md` to `~/.copilot/agents/` for one user, or to `.github/agents/` in a project. Each file sets a GPT model as its default in the `model` field. The default applies only when the orchestrator names no model in a call. Check it before copying. When the agents are missing, the orchestrator asks about the defaults and copies the files itself.
- pi needs an extension that adds subagents, for example [pi-subagents](https://github.com/nicobailon/pi-subagents). Without one, the skill can only plan.

## Use

Start the mode by the name of the skill. It stays on until you say "stop orchestrator".

| Harness | Start |
| --- | --- |
| Claude Code, GitHub Copilot CLI, Hermes Agent | `/orchestrator` |
| Codex CLI | `$orchestrator`, or pick the skill under `/skills` |
| pi | `/skill:orchestrator` |
| OpenCode | `/skills`, then pick `orchestrator` |

The skill sets `disable-model-invocation: true`, so the model does not start the mode on its own. The mode assumes that you picked an expensive model when the session started, and the model cannot check that choice. The mode also changes how the whole session works until "stop orchestrator", so you decide when it starts. A side effect in Claude Code: the description of such a skill stays out of the context until you invoke it, so sessions that do not use the mode spend no tokens on it. Claude Code, GitHub Copilot CLI, pi, and OpenCode read this field. The Codex CLI documentation names another setting for it: `allow_implicit_invocation: false` in `agents/openai.yaml`, a file the skill folder carries. The documentation of Hermes Agent names no such field: there the model may load the skill when a task matches its description.

## Choosing models

The skill assigns a model and a reasoning effort to each kind of subtask. It has fixed tables for the Claude and GPT model families. Where no model of these families is available, it proposes a routing at session start, and you confirm or correct it.

To compare models before you write your own routing, see [Artificial Analysis](https://artificialanalysis.ai/models). It publishes quality scores, token prices, and the cost of a benchmark run per model and per reasoning effort.

## Skills from other authors

I also use skills that other people maintain:

| Repository | What it does |
| --- | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Skills by Matt Pocock for engineering work, such as test-driven development, bug diagnosis, and domain modeling. |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | The `caveman` skill makes the agent answer in short sentences without filler. It keeps every technical fact and uses fewer output tokens. |

## Contributing

Bugs and change requests go to an issue. Questions and ideas for new skills go to Discussions. [CONTRIBUTING.md](CONTRIBUTING.md) says what each one must contain. Pull requests are open to collaborators only.

## License

[MIT](LICENSE)
