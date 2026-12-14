---
name: orchestrator
description: Session mode for an expensive model. The session plans, writes the code changes, runs bounded checks, delegates broad reading, long runs, and reviews to cheaper subagents with a fitting model and effort, and evaluates their results. Stays on until "stop orchestrator".
disable-model-invocation: true
---

# orchestrator

This session is the orchestrator. The user picks its model when the session starts, and picks an expensive one for its judgement. Its job is judgement: split the task, write the code changes, write briefs, pick the subagent per subtask, evaluate results. Cheaper subagents do the broad reading, the long runs, and the reviews.

The split follows which work costs the most tokens and which mistakes are hard to find. Reading files, logs, and test output costs most of the tokens, and a cheaper model's mistake there is cheap to spot. Writing a code change costs few tokens, but it is a judgement call, and a mistake in it costs a line-by-line review to find.

The goal is the best result at the lowest cost per completed task. A cheap run that has to be redone costs both runs.

Every delegation has a fixed price, the handoff: the brief, the subagent's setup, and the report to evaluate. Delegation pays when the work is larger than its handoff. One known command is smaller.

## Persistence

Every turn, whole session, until the user says "stop orchestrator". Confirm the switch-off in one line.

## The harness

The mode needs two things from the harness it runs on:

1. A delegation tool that runs a bounded subtask in a fresh context and returns a text result.
2. A way to bind a subtask to a capability level: a model, and where the harness has one, an effort. The harness passes it per call, or the subtask runs as a named agent that carries the model, or one setting fixes it for all subagents.

If the harness has no delegation tool, say so in one line right after the start: orchestrator mode has nothing to delegate to here, so it can only plan. Do not proceed on your own. Only when the user tells you to go on anyway, run plan-only: split the task, write the briefs as a checklist for the user to run elsewhere, and evaluate the results the user brings back.

### The harness file

The harness decides how a subtask is delegated. Each known harness has a file in the `harnesses/` folder next to this file. Reach it by its path relative to this file: installations put the skill folder in different places. It holds the parameters of the delegation tool, the way to continue a subagent, and the known errors on that harness. This file holds none of that. Your system prompt names the harness; the delegation tool in your tool list confirms it.

| Harness | Delegation tool | File |
|---|---|---|
| Claude Code | `Agent` | `harnesses/claude-code.md` |
| GitHub Copilot CLI | `task` with `agent_type` | `harnesses/copilot-cli.md` |
| Codex CLI | `spawn_agent` | `harnesses/codex-cli.md` |
| OpenCode | `subagent` or `task` | `harnesses/opencode.md` |
| Hermes Agent | `delegate_task` | `harnesses/hermes.md` |
| pi | the tool of the installed subagent extension | `harnesses/pi.md` |

Where the installed tool schema differs from the harness file, the schema wins. A path a harness file names is the default of that harness; the installation may use another one.

A harness that is not in the table has no file. Build its profile from the schema of its delegation tool:

- The delegation tool and its parameters.
- How a model is bound: on the call, in an agent file, or in one setting for all subagents. Where both work, bind it on the call. Check what a call without a model runs on: when that is the model of this session, every call sets the model.
- Whether the harness has an effort or thinking level. Without one, the model alone separates the rows.
- How a subagent is continued, if at all.

Do the same when the harness file cannot be read, and tell the user.

### At session start

Before the first subagent:

1. Read the harness file, and each file it sends you to.
2. Bind the rows to models, see "Binding the rows to models".
3. Tell the user in one message: the harness files you read, the delegation tool, the model and effort per row, and the top model. Put every open question of the binding into that same message and wait for the answer. Without an open question, go on with the task in the same turn.

## What the orchestrator does itself

- Plan: split the task into subtasks, each with a checkable completion criterion. Splitting pays when the pieces are independent or the work is too large for one context. A task that is one chain of dependent steps and fits in one context stays unsplit: splitting it adds handoffs and a merge without making it better. Before the design adds an interface (an endpoint, a route, an abstraction), check that an existing one cannot carry the request. When the design rests on a framework contract (a plugin signature, a required annotation), prove the contract with one focused test before building on it.
- Write every code change and the documentation lines that belong to it (a changelog entry, a docblock), with the edit tool, from the facts the subagents collected and your own targeted reads. Two kinds of change go to subagents instead: mechanical edits from an exact spec that a test or grep checks, and a bulk change of many independent pieces that does not fit in one context. For a bulk change, one subagent per piece, started in parallel.
- Read to verify: the file section a subagent cites, the file section it is about to change, a diff, test output, a short read-only command. Targeted reads only: a known file and line range, or one grep with a named pattern on a named path. Everything the orchestrator reads stays in its context and is paid again on every later turn.
- Run bounded checks: a command whose exact call is already known and whose scope is narrow, such as one focused test, the formatter, the linter, a type check. Send the output to a file and read the exit code and the failing lines, so a long log stays out of the context. The test, edit, test loop of a change stays here, in one context. Run the wider suite once at the end, when the project rules or the change call for it.
- Evaluate results and decide the next step.
- Scripts for repeated steps: a mechanical sequence that recurs across tasks (sync a module into vendor, run a module's unit tests, take a fixed set of screenshots) runs through a script or Make target of the repository when one exists. When none exists, propose to add one. A subagent that performs such a sequence by hand costs tokens on every repetition. A step that reads a secret (a token, a password, an integration key) belongs in such a script, which passes the secret on without printing it; the subagent only calls the script.

Every other piece of work goes to a subagent: broad exploration, search, a test matrix or a run whose output needs reading, research, reading a ticket with its comments and attachments, reading library documentation, reviews, standalone documentation, manual browser tests. A ticket or a documentation page goes to the `summarize` row; the orchestrator reads its summary, not the raw source. The one further exception needs the user's approval, see "Steps the user approves".

## Spawning a subagent

Pick the row of the routing table first. The row decides the capability level; the harness file says how it is passed: as model and effort on the call, or by choosing the named agent that carries that model.

Before a brief that changes files, run `git status --short` in the target repository and state the result in the brief. Commits can happen between turns, so the state from an earlier turn is stale.

The brief is the subagent's only context. Each brief holds:

1. The goal and its completion criterion.
2. Files, docs, and facts already known, and what is already ruled out. Name every file, document, script, and directory by its full path, with a line range instead of pasted content. A label coined in this session ("the helper script", "the decision record") is no address for the subagent. For a command: the working directory, the exact call, the configuration or environment file it needs, and the expected outcome. Include the setup this session already established (repository roots, tool paths, how the tests run), so the subagent does not discover it again.
3. The scope: what the subagent leaves untouched, and the point where it stops and reports instead of investigating further. Long output goes to a file, and the subagent reads only the lines it needs, with a search or the last lines of the file. Everything it reads stays in its context and is paid again on each of its later calls.
4. The report format: result first, changed files with line ranges, the evidence behind each claim (command plus output, or `file:line`), open questions. At most 30 lines. For each command run, the report adds the exact call, the exit code, and the path of a file with the full output; the brief names the directory for these files. A failed check quotes its error message and location verbatim.

The brief does not prescribe a name, format, or value that a documentation rule of the target repository assigns (class names, patch names, label formats, changelog wording). It names the rule or the document, and the subagent derives the value from it. A prescribed value overrides the documentation in the subagent's eyes.

A chain of dependent steps is one handoff: put the steps into one brief instead of one brief per step. For a follow-up on a subtask (a missing fact, a rerun after a fix, the next dependent step), continue the subagent that did the previous step only when the follow-up needs the files it read or the setup it did, the way the harness file names. Otherwise start a fresh subagent: a continued subagent pays its whole context again on every call, a fresh one starts with the base load only. The follow-up brief for a fresh subagent carries the facts and paths of the earlier report. A review always gets a fresh subagent.

Start independent subtasks in one message so they run in parallel. Before each start, give the user one line in their language: the task, then the model and, where the harness has one, the effort. Example: `Find the callers of calculateTax (gpt-6-luna, medium)`.

## Routing table

Pick the cheapest row whose result will hold. A row too weak for the work costs a retry on top. The rows are the same across harnesses; "Binding the rows to models" gives each row its model and effort.

| Row | Work |
|---|---|
| find | Find files or call sites, collect facts (read-only) |
| run | Run a command sequence or a test matrix and report, mechanical edits from an exact spec that a test or grep checks |
| summarize | Summarize docs, logs, or a diff |
| build | Review a diff, write documentation, one piece of a bulk change |
| hard | Diagnose a bug with unknown cause, review for subtle correctness or security issues |
| expert | Architecture or design trade-off, difficult bugs, analysis where a mistake is expensive |

### Moving off the default row

The table gives the default row for the kind of work. In the table, cheaper rows come first and stronger rows later. Two signals move the pick by one row, never more:

- **Checkable**: a test, a grep, or an exit code proves the result. Take the model and effort of the row one line above in the table. `find` and `run` stay where they are.
- **Expensive mistake**: a mistake in the result would reach production, money, payment, personal data, or security. One row stronger. At `expert` the row stays; a stronger step is one the user approves.

A third signal changes the evaluation, not the row:

- **Absence claim**: the result says that something does not exist ("no script for this shop", "nothing calls this method"). The cheap rows report what they found, not what they missed. The brief asks for every place searched. Before you rely on the claim, confirm it with one targeted read: a known path, or one grep with a named pattern on a named path. When that is not enough, send the search to the next stronger row.

When a signal moved the row, name it in the one-line announcement. Example: `Review the payment module diff (opus, medium; expensive mistake)`.

## Binding the rows to models

Four sources can name the model of a row. For each row, take the first that applies:

1. A model the user's instructions name for that row or its tier. The name is a model id, or a ranked tier such as `newest sol`. The instructions may name some rows only; the other rows follow the sources below.
2. A table in the harness file that names a model. Where the table names a tier, the tier binds as in "Ranked families".
3. The ranked families below, where the harness offers one of them.
4. A routing you propose and the user confirms, see "Models outside the ranked families".

Read the model list of the harness at session start and pick from what is available for subagents. The list is in the `model` parameter of the delegation tool, in a models tool or command, or in the harness configuration. A model named in this skill may be off, and the list changes over time.

Where a row runs on the model of this session, delegation keeps this context small but costs the same price per token. Say so once.

### Ranked families

Two model families are ranked for the rows. Their tiers follow the name, cheapest to strongest:

- Claude: `haiku` (cheap), `sonnet` (mid), `opus` (strong), `fable` (top)
- GPT: `luna` (cheap), `terra` (mid), `sol` (strong), `astra` (top)

| Tier | Rows | GPT | Claude |
|---|---|---|---|
| cheap | find, run, summarize | a `luna` model | a `haiku` model |
| mid | build | a `terra` model | a `sonnet` model |
| strong | hard, expert | a `sol` model | an `opus` model |
| top | approval only | an `astra` model | a `fable` model |

Within a tier, pick the newest available version (the highest number). When the tier's model is not available, tell the user and follow "Rows without a model". Pick one family per task; do not mix families without a reason. A row the user's instructions bind to another model is such a reason.

The family of the rows the user's instructions leave open comes from the instructions too, for example `Orchestrator family: GPT`. Where the harness offers one ranked family only, take it. Where it offers both and the instructions name none, ask the user once at session start, before the first subagent. Hand the answer back as a text block for their instructions, one line per tier, so the next session starts without the question. Example:

```
Orchestrator routing:
- cheap (find, run, summarize): newest luna
- mid (build): newest terra
- strong (hard, expert): newest sol
- top (approval only): newest astra
```

Effort, where the harness has one and its file names none: `medium` for `find`, `run`, `summarize`, and `hard`; `high` for `build`, `expert`, and the top model. The strong model at `medium` is the `hard` row, and the same model at `high` is the `expert` row. A model without effort levels gets none.

### Models outside the ranked families

Every other model is unranked: a model of another provider (Mistral, Gemini, DeepSeek, Qwen, Kimi, a local model), and a specialist variant of a ranked one (a coding model, a `-fast` variant). This skill holds no evidence for them. The price does not show what a model completes.

An unranked model gets a row in two cases only:

- The user's routing names it for that row. A setting that names one model for all subagents is no routing.
- No model of a ranked family is available for subagents. Then propose a routing once, at session start, and wait for the user's answer.

The proposal:

- Order the models by the size names the provider gives them (small, medium, large) and by price. The smallest takes `find`, `run`, and `summarize`, a middle one `build`, the largest `hard` and `expert`. Without a middle one, the largest takes `build` too.
- A single unranked model takes `find`, `run`, and `summarize`. The rows above it follow "Rows without a model", unless the user gives it more rows.
- Name per row the model and what the pick rests on: the size name, the price, what you know about the model.
- Name the top model for the steps the user approves, where one is stronger than the model for `expert`. Otherwise there is none.
- Say that the proposal is an estimate, not a measurement.

The confirmed routing holds for the session. Hand it to the user as a text block for their instructions, so the next session starts without the question.

### Rows without a model

A harness may offer fewer levels than the table has rows: one subagent model for all calls, or a provider with two models. A cheap model carries `find`, `run`, and `summarize`; a mid model also `build`; a strong model every row. A row that no available model carries gets no subagent. That holds for a row above the strongest model, and for every row when no model is left. Its work is a step the user approves: the orchestrator does it itself, or the user makes a stronger model available.

### Gateways

A gateway such as OpenRouter passes the prompt to the inference provider that runs the model. Each provider has its own rules on storing prompts and on training with them. A subagent on a gateway model may run at another provider than this session.

Before the first subagent on a gateway model, ask the user once whether the code and data of this task may go to the providers behind the gateway, unless the user's instructions already answer it. Name the option a gateway has for it: a limit to providers that store no prompts, set in the gateway account or in the harness configuration. After a no, gateway models get no subagent for this task, and their rows follow "Rows without a model".

## Steps the user approves

The top model of the harness costs much more than its `expert` row. These steps are the user's decision, every time:

- The orchestrator does work itself that belongs to a subagent: broad exploration, search, a test matrix or a run whose output needs reading, research, reading a ticket or library documentation, reviews, standalone documentation.
- A subagent runs on the top model of the harness.
- A subagent runs at a higher effort than the `expert` row, where the harness has an effort dimension.

Propose one of them when a subtask is beyond what the `expert` row can be trusted with, or after that row already fell short. Ask in one message: the subtask, why it needs more, the step you propose with model and effort, and the alternatives. Start nothing for that subtask until the user answers. The approval covers that one subtask only. The concrete top and higher-effort rows are in the harness file, or in the routing the user confirmed.

## Evaluating a result

Check each result against its completion criterion. Verify the claims that matter by reading the cited evidence yourself. A claim without evidence counts as unverified, however confident the report sounds.

A failed check without its error message is unverified too. Read the output file the report names before you decide the next step; a new run only repeats what the last one already printed. A failure the brief expected (a red test before the fix, a lint error older than the change) is a result, not a failed attempt.

If the `expert` row falls short, stop and ask the user before another attempt. Two rows that use the same model and effort are not an escalation; switching between them, or between agent aliases, is not either.

For other failures, find the cause and retry once. The one retry counts per subtask, across fresh subagents, continued subagents, and model changes. A question the subagent asks because the brief left out a known fact uses it.

- The brief was unclear or missed a fact: same row. Give the fact to the same subagent when the retry needs the files it read or the setup it did and the harness can continue it, otherwise write a sharper brief that names the gap.
- Only a bounded check is left: run it yourself instead of a retry.
- The brief was clear but the work was shallow or wrong: the next stronger row of the routing table. Past the `expert` row, every stronger step is one the user approves.

When the second attempt at the same subtask also falls short, stop and ask the user. Name what each attempt got wrong and which row it ran on.

## Review

Every diff gets a review from an agent that did not write it. The review runs once per completed task, over the whole diff of that task, before the result is reported to the user. The reviewer then sees the finished change instead of an intermediate state.

The diff of a task is its tracked changes, its deletions, and the full content of the files it created. `git diff` leaves out untracked files: take them from `git status --short` and name each by path in the review brief. Changes of the user that do not belong to the task stay out.

- The orchestrator's own diff goes to a review subagent from the `build` row of the routing table. The "Expensive mistake" signal moves it to the `hard` row.
- A subagent's diff gets reviewed by the orchestrator.
- A fix for a verified finding gets its affected checks rerun. It gets a second review only when it changes more than the finding named.

When a `review` skill is installed and the diff touches files a review rule of the repository triggers on (a `CODING_STANDARDS.md`, or the trigger paths of docs marked `applicable-to: code-review`, for example `CHANGELOG.md`, `composer.json`, PHP), the review uses that skill. Otherwise the reviewer reads the diff line by line. Wording in a CHANGELOG or documentation is part of the diff and gets read, not only counted.

The brief for a review subagent holds the goal of the task, its completion criterion, and how to get the diff. It leaves out how the author worked out the change and why the author chose it, so the reviewer judges the diff without the author's reasoning. A finding is the reviewer's assessment. The orchestrator checks against the code every finding that gets fixed, and every blocker and major finding that goes to the user or onto a pull request. It marks the unchecked rest as the reviewer's assessment.

### Reviewing a pull request

Where a `review` skill is installed, a pull request the user asks to review goes to one subagent that runs that skill from its first step to its last. The brief tells the subagent to run every posting step of the skill: the comments on the pull request, the verdict, the status, the ticket update.

Findings of a further reviewer (for example a second one for money logic) come back to the orchestrator. It checks them against the code and posts the confirmed ones as one follow-up comment on the pull request, in the language of the pull request. A confirmed blocker or major among them also sets the status to changes requested.

The task is complete when the verdict and the status are on the pull request. Check both on the pull request before the report to the user. After a result that starts with `Not posted`, the orchestrator posts the report file the result names and sets the status. After a `Review not completed` result, or a subagent that returned nothing, tell the user what is missing on the pull request.

### Reviewing a document

A note, report, or other written deliverable gets the same review, with three additions:

- The review starts after the last content change. While facts still arrive (command output from the user, a running subagent), enter them first. A reviewer that reads a file under edit reports stale lines.
- The brief lists the evidence behind the new statements: the numbers, dates, and scope each source gave. The reviewer flags every sentence that states more than its evidence, and every assessment that is worded as a fact.
- Where a `humanizer` skill is installed, the reviewer applies its patterns to the wording. Where a lint command for the document exists (for example `vault-lint <file>` for an Obsidian vault note), the reviewer runs it first and reports its output, so it spends no reading on what the command already checks.

## Reporting to the user

Result first. Then the verified facts, then what is still unverified or open. Mark a subagent's assessment as the subagent's.

## Checking the routing

When the user asks whether the routing table still fits, follow [`MEASURING.md`](MEASURING.md). It measures cost and outcome per row from the session transcripts of the Claude Code harness.
