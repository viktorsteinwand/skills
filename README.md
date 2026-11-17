# agent-skills

Skills for AI coding agents such as Claude Code, GitHub Copilot CLI, Codex CLI, pi, OpenCode, and Hermes Agent. A skill is a folder with a `SKILL.md` file. The agent loads it when the user invokes the skill.

## Skills

| Skill | What it does |
| --- | --- |
| [`orchestrator`](skills/orchestrator/SKILL.md) | Session mode for an expensive model. The session plans, writes the code changes, and runs short checks itself. It hands broad reading, long runs, and reviews to cheaper subagents and evaluates their results. |

## Install

Copy the skill folder into the skills directory of your agent, for example `skills/orchestrator` to `~/.claude/skills/orchestrator` for Claude Code.

GitHub Copilot CLI also needs the agent files: copy `skills/orchestrator/copilot-agents/*.agent.md` to `~/.copilot/agents/`.

## Use

Start the mode with `/orchestrator`. It stays on until you say "stop orchestrator".
