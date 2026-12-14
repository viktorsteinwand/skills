"""Cost of the main session and of every subagent in recent Claude Code sessions.

Usage: python3 subagent_costs.py <transcript-dir> [session-count]

<transcript-dir> is a project folder under ~/.claude/projects/.
The script reads the newest sessions that started subagents (default: 10).
Costs are API list prices in US dollars. On a subscription only the ratios count.
"""

import glob
import json
import os
import sys
from collections import defaultdict

# Dollars per million tokens: input, 5-minute cache write, 1-hour cache write,
# cache read, output.
# Source: https://platform.claude.com/docs/en/about-claude/pricing
# Check the prices before relying on the totals.
PRICES = {
    "claude-fable-5-2": (8.00, 10.00, 16.00, 0.20, 40.00),
    "claude-opus-5-5": (4.00, 5.00, 8.00, 0.20, 20.00),
    "claude-sonnet-5-5": (2.00, 2.50, 4.00, 0.10, 10.00),
    "claude-haiku-5-5": (0.10, 0.125, 0.20, 0.01, 0.50),
}
# Haiku 5.5 costs five times as much for a prompt above 100K tokens.
# This is a price fact, not a routing rule: the totals stay correct for long prompts.
HAIKU_LONG_PROMPT_PRICES = (0.50, 0.625, 1.00, 0.05, 2.50)
HAIKU_LONG_PROMPT_TOKENS = 100_000

# Models found in the transcripts without a price. Printed at the end.
unpriced_models = set()


def message_cost(model, usage):
    fresh_input = usage.get("input_tokens", 0)
    # The cache_creation object splits the writes by cache lifetime.
    # Without it, every write counts as a 5-minute write.
    cache_write_split = usage.get("cache_creation")
    if cache_write_split:
        cache_write_5m = cache_write_split.get("ephemeral_5m_input_tokens", 0)
        cache_write_1h = cache_write_split.get("ephemeral_1h_input_tokens", 0)
    else:
        cache_write_5m = usage.get("cache_creation_input_tokens", 0)
        cache_write_1h = 0
    cache_read = usage.get("cache_read_input_tokens", 0)
    output = usage.get("output_tokens", 0)

    prices = PRICES[model]
    prompt_size = fresh_input + cache_write_5m + cache_write_1h + cache_read
    if model == "claude-haiku-5-5" and prompt_size > HAIKU_LONG_PROMPT_TOKENS:
        prices = HAIKU_LONG_PROMPT_PRICES

    dollars = fresh_input * prices[0]
    dollars += cache_write_5m * prices[1]
    dollars += cache_write_1h * prices[2]
    dollars += cache_read * prices[3]
    dollars += output * prices[4]
    return dollars / 1e6


def transcript_cost(path):
    """Return (models used, dollars) for one transcript file.

    Claude Code writes one line per content block of a reply, and every
    line repeats the usage of the whole reply. Each reply id counts once.
    """
    models = []
    dollars = 0.0
    seen_ids = set()
    with open(path) as transcript:
        for line in transcript:
            if not line.strip():
                continue
            entry = json.loads(line)
            if entry.get("type") != "assistant":
                continue
            message = entry.get("message") or {}
            message_id = message.get("id")
            if message_id in seen_ids:
                continue
            seen_ids.add(message_id)

            model = message.get("model")
            if model not in PRICES:
                if model and model != "<synthetic>":
                    unpriced_models.add(model)
                continue
            if model not in models:
                models.append(model)
            dollars += message_cost(model, message.get("usage") or {})
    return ",".join(models), dollars


def newest_sessions_with_subagents(transcript_dir, count):
    sessions = []
    for path in glob.glob(os.path.join(transcript_dir, "*.jsonl")):
        session_dir = path[: -len(".jsonl")]
        if os.path.isdir(os.path.join(session_dir, "subagents")):
            sessions.append(path)
    sessions.sort(key=os.path.getmtime, reverse=True)
    return sessions[:count]


def main():
    transcript_dir = sys.argv[1]
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 10

    sessions = newest_sessions_with_subagents(transcript_dir, count)
    if not sessions:
        print(f"No sessions with subagents found in {transcript_dir}")
        return

    # Key: "model/effort kind", value: [runs, dollars]
    totals = defaultdict(lambda: [0, 0.0])

    for session_path in sessions:
        main_models, main_dollars = transcript_cost(session_path)
        print(f"== {session_path}")
        print(f"   main {main_models} ${main_dollars:.2f}")
        totals[f"main {main_models}"][0] += 1
        totals[f"main {main_models}"][1] += main_dollars

        meta_pattern = os.path.join(session_path[: -len(".jsonl")], "subagents", "*.meta.json")
        for meta_path in sorted(glob.glob(meta_pattern)):
            with open(meta_path) as meta_file:
                meta = json.load(meta_file)
            agent_path = meta_path.replace(".meta.json", ".jsonl")
            _, agent_dollars = transcript_cost(agent_path)
            description = meta.get("description", "")
            kind = "review" if "review" in description.lower() else "other"
            row = f'{meta.get("model")}/{meta.get("effort")} {kind}'
            print(f"   {row:24} ${agent_dollars:6.2f}  {description[:60]}")
            totals[row][0] += 1
            totals[row][1] += agent_dollars

    print()
    print("Totals by model/effort and kind:")
    for row, (runs, dollars) in sorted(totals.items(), key=lambda item: -item[1][1]):
        print(f"   {row:28} runs={runs:3}  ${dollars:8.2f}  average ${dollars / runs:.2f}")

    if unpriced_models:
        print()
        print("No price for these models, their replies count as $0:", ", ".join(sorted(unpriced_models)))


if __name__ == "__main__":
    main()
