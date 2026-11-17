# Hermes Agent

The facts below come from the source of Hermes Agent 0.21.3.

Delegation is the `delegate_task` tool with `tasks`, each a `goal` and a `context`. A call carries no model and no effort. Every subagent runs on the one model and effort that `delegation.model`, `delegation.provider`, and `delegation.reasoning_effort` set in the Hermes configuration file, by default `~/.hermes/config.yaml`, on Windows `config.yaml` below `%LOCALAPPDATA%\hermes`. Where they are empty, the subagents inherit the model of this session.

At session start, read the `delegation` block of that file and state the subagent model to the user. Hermes then has one model for all subagents, so the routing table shrinks to one question: is that model strong enough for the row? "Rows without a model" in `SKILL.md` answers it for a model of a ranked family. An unranked model is the single unranked model of "Models outside the ranked families" in `SKILL.md`. The `delegation` block is the model list of this harness. The effort is the one `delegation.reasoning_effort` for all rows; the efforts per row in `SKILL.md` do not apply.

A stronger or a cheaper subagent model is a change to `delegation.model`. Propose it; the user changes the file.

Hermes cannot continue a finished subagent: put the dependent steps into one task. `action: "steer"` with `subagent_id` and `message` reaches a subagent that is still running.
