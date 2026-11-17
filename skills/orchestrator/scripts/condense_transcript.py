"""Shorten one Claude Code session transcript to what a rating of its subagents needs.

Usage: python3 condense_transcript.py <session.jsonl> <output.txt>

Keeps the chat text, every subagent start with its model, effort and brief,
every subagent result, and every follow-up message to a running subagent.
Drops all other tool calls and tool results.
"""

import json
import os
import sys

BRIEF_CHARS = 1500
RESULT_CHARS = 3000
TEXT_CHARS = 4000

# Claude Code names its delegation tool "Agent"; older versions named it "Task".
DELEGATION_TOOLS = ("Agent", "Task")


def text_of(content):
    if isinstance(content, str):
        return content
    parts = [part.get("text", "") for part in content if isinstance(part, dict)]
    return " ".join(parts)


def condensed_blocks(session_path):
    """Yield the condensed text, one piece per kept content block."""
    agent_descriptions = {}  # tool_use id -> subagent description

    with open(session_path) as transcript:
        for line in transcript:
            if not line.strip():
                continue
            entry = json.loads(line)
            role = entry.get("type")
            if role not in ("user", "assistant"):
                continue
            content = (entry.get("message") or {}).get("content") or []
            if isinstance(content, str):
                content = [{"type": "text", "text": content}]

            for block in content:
                if not isinstance(block, dict):
                    continue
                kind = block.get("type")

                if kind == "text":
                    text = block["text"]
                    is_injected = "<system-reminder>" in text[:200] or "Base directory for this skill" in text[:100]
                    if role == "user" and is_injected:
                        continue
                    yield f"\n[{role.upper()}] {text[:TEXT_CHARS]}\n"

                elif kind == "tool_use" and block.get("name") in DELEGATION_TOOLS:
                    call = block.get("input") or {}
                    agent_descriptions[block["id"]] = call.get("description")
                    yield (
                        f'\n[AGENT START] {call.get("description")} | '
                        f'{call.get("subagent_type")} {call.get("model")}/{call.get("effort")}\n'
                        f'BRIEF: {call.get("prompt", "")[:BRIEF_CHARS]}\n'
                    )

                elif kind == "tool_use" and block.get("name") == "SendMessage":
                    yield f'\n[SENDMESSAGE] {json.dumps(block.get("input"))[:800]}\n'

                elif kind == "tool_result" and block.get("tool_use_id") in agent_descriptions:
                    description = agent_descriptions[block["tool_use_id"]]
                    result = text_of(block.get("content") or "")
                    yield f"\n[AGENT RESULT {description}] {result[:RESULT_CHARS]}\n"


def main():
    session_path, output_path = sys.argv[1], sys.argv[2]
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "w") as output:
        for piece in condensed_blocks(session_path):
            output.write(piece)


if __name__ == "__main__":
    main()
