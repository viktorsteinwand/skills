# Checking the routing

Measures, per routing row, what the subagents cost and whether their results held. Works on the Claude Code harness only: the scripts read its session transcripts.

`<transcript-dir>` is the project's transcript folder: by default `~/.claude/projects/` plus the project's working directory with every `/` replaced by `-`. Example: `/home/me/foo` becomes `~/.claude/projects/-home-me-foo`. `<skill-dir>` is the folder of this file; the scripts live in its `scripts/` folder. `<scratchpad>` is a folder for temporary files: the scratchpad directory of the session where it has one, otherwise a new folder below the temporary directory of the system.

Completion: a table per model and effort with runs, cost, and the counts of HELD, PATCHED, and REDONE results, plus a proposal for the routing table that the user decides on.

## Steps

1. **Cost.** Run `python3 <skill-dir>/scripts/subagent_costs.py <transcript-dir> [count]`. `count` is the number of newest sessions with subagents, default 10. The report prints the full path of each session file. Note the share of the main session in the total, and any model the script reports without a price.
2. **Condense.** For each session file in the cost report, run `python3 <skill-dir>/scripts/condense_transcript.py <session.jsonl> <scratchpad>/condensed/<first 8 characters of the session id>.txt`.
3. **Rate.** Hand the condensed files to subagents of the `summarize` row, about 30K tokens of files per subagent, all started in one message. Each brief asks for one line per `[AGENT START]` block:
   `session | description | model/effort | HELD, PATCHED, or REDONE | review findings: real / rejected / passed on unchecked | short quote of the orchestrator as evidence`
   - HELD: the orchestrator used the result as it was.
   - PATCHED: the orchestrator sent a follow-up or a second subagent for the same subtask.
   - REDONE: the orchestrator did the subtask itself or discarded the result.
   The brief also asks for every user message that criticizes a result, a model choice, cost, or speed, quoted.
4. **Verify.** Read the original transcript lines behind each PATCHED and REDONE rating, and behind every claim that goes into the proposal. The condensed files cut long results, so the raters miss some content.
5. **Count.** Per model and effort, count the HELD, PATCHED, and REDONE ratings, and per review row the real, rejected, and unchecked findings. Put the counts next to the costs from step 1.
6. **Propose.** Compare cost and held share per row. A row where nearly every result held is a candidate for a cheaper model or effort. A row with several PATCHED or REDONE results for the same cause is a candidate for a stronger one, or for a sharper brief when the cause was the brief. Present the proposal with the numbers behind it. The user decides; edit `SKILL.md` only after that.

## Limits

- Prices in `scripts/subagent_costs.py` are list prices from the pricing page the script names. Check them before relying on the totals.
- The script tells reviews from other work by the word "review" in the subagent description.
- Claude Code repeats the usage of a reply on every line of that reply. The cost script counts each reply id once; any other count of the transcripts has to do the same.
- A handful of sessions is a small sample. Name the number of runs behind each conclusion.
