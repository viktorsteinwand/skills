# AGENTS.md

Instructions for AI agents that work in this repository.

## What this repository is

Skills for AI coding agents. Each skill is a folder `skills/<name>/` with a `SKILL.md` file and the files that skill needs. The repository is private for now and is meant to become public.

## Rules

- Write all text in English: skill files, documentation, code comments, and commit messages.
- Keep out everything that comes from an employer or a client: names, ticket ids, project data, internal paths, and examples taken from such work. Use a neutral example instead.
- A skill must work without the author's own setup. Where a skill uses another skill or a command that may be missing, write it as a condition ("where a `review` skill is installed").
- Commit only checked facts. Every statement about a harness, a model, or a tool (a path, a command, a parameter, a version, a number) is checked at its primary source before it goes into a file: the official documentation, the source code, or the installed program. Write no version number and no check date into a skill file: a skill works with every version, and where the installed tool schema differs from a skill file, the schema wins. A statement that could not be checked stays out, or it says that it is unchecked. A report of a subagent and the statement of a person are leads to check, not sources.
- Commit messages and pull request descriptions describe the change only. They carry no line that names an AI tool or model as author or co-author, and no link to an agent session.
