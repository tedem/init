#!/usr/bin/env python3
"""Claude Code hook, for every project: no commit message without reading the rules first.

The project's AGENTS.md and CONTRIBUTING.md, those of the two it has, must have been read in
full since the user's last message, or since the conversation was last summarized. A project
with neither is left alone. The project is the one the command runs in, so a commit made in
another repository (`cd other && git commit`) asks for that repository's rules.

PreToolUse (Bash): refuses `git commit`, `limon commit` / `commit-msg` and `commitlint` until then.
Stop: sends an answer that proposes a commit back until then.
"""

import json
import os
import re
import sys

RULES = ("AGENTS.md", "CONTRIBUTING.md")
COMMIT = re.compile(
    r"\blimon\s+commit\b"
    r"|\bgit\s+(?:-\S+\s+(?:[^-\s]\S*\s+)?)*commit\b(?!-)"
    r"|(?:\b(?:npx|bunx)\b.*\s|\.bin/)commitlint(?![-./\w])"
)
PROPOSAL = re.compile(r"\bgit\s+(?:-C\s+\S+\s+)?commit\b[^\n]*\s-[a-zA-Z]*m\b|\blimon\s+commit\b(?!-)")
HEREDOC = re.compile(r"(<<-?\s*['\"]?(\w+)['\"]?[^\n]*\n).*?^\s*\2$", re.DOTALL | re.MULTILINE)


def resolve(folder, path):
    path = os.path.expanduser(os.path.expandvars(path.strip("\"'")))
    return os.path.realpath(os.path.join(folder, path))


def steps(text, folder):
    """The commands in a shell line, each with its folder and the sign after it.

    Heredocs are left out: text written to a file is not run.
    """
    parts = re.split(r"(&&|\|\||[;|&\n])", HEREDOC.sub(r"\1", text or ""))
    for index in range(0, len(parts), 2):
        command = parts[index].strip().lstrip("({ ")
        yield folder, command, parts[index + 1] if index + 1 < len(parts) else ""
        moved = re.match(r"cd\s+(\"[^\"]+\"|'[^']+'|\S+)$", command)
        if moved:
            folder = resolve(folder, moved[1])


def project(folder):
    """The repository a folder is in, or the folder itself."""
    current = os.path.realpath(folder)
    while not os.path.exists(os.path.join(current, ".git")):
        parent = os.path.dirname(current)
        if parent == current:
            return os.path.realpath(folder)
        current = parent
    return current


def lines_from_end(path, size=1 << 20):
    """The transcript's lines, newest first; it can be far too large to read whole."""
    with open(path, "rb") as file:
        position = file.seek(0, os.SEEK_END)
        rest = b""
        while position > 0:
            step = min(size, position)
            position -= step
            file.seek(position)
            parts = (file.read(step) + rest).split(b"\n")
            rest = parts[0]
            yield from reversed(parts[1:])
        yield rest


def starts_turn(entry, content):
    if entry.get("isCompactSummary") or entry.get("subtype") == "compact_boundary":
        return True
    if entry.get("type") != "user" or entry.get("isMeta") or entry.get("isSidechain"):
        return False
    if (entry.get("origin") or {}).get("kind", "human") != "human":
        return False
    return isinstance(content, str) or not any(block.get("type") == "tool_result" for block in content)


def files_read(block, folder):
    data = block.get("input") or {}
    if block.get("name") == "Read" and not data.get("offset") and not data.get("limit"):
        return {os.path.realpath(data.get("file_path") or "")}
    if block.get("name") == "Bash":
        # `cat` with neither a pipe nor a redirect after it: the whole file, not a part of it.
        return {
            resolve(where, word)
            for where, command, sign in steps(data.get("command"), folder)
            if command.startswith("cat ") and sign != "|" and not re.search(r"[<>]", command)
            for word in command.split()[1:]
        }
    return set()


def unread(event, wanted):
    tried, failed = {}, set()
    for line in lines_from_end(event["transcript_path"]):
        if not line.strip():
            continue
        entry = json.loads(line)
        content = (entry.get("message") or {}).get("content") or []
        if starts_turn(entry, content):
            break
        if isinstance(content, str) or entry.get("isSidechain"):
            continue
        for block in content:
            if block.get("type") == "tool_result" and block.get("is_error"):
                failed.add(block.get("tool_use_id"))
            # The call being judged does not count: its message was written before the read.
            if block.get("type") == "tool_use" and block.get("id") != event.get("tool_use_id"):
                tried[block.get("id")] = files_read(block, entry.get("cwd") or event["cwd"])
    read = set().union(*(paths for call, paths in tried.items() if call not in failed))
    return [path for path in wanted if os.path.realpath(path) not in read]


def folders(event):
    """The folders this event commits in, or proposes to."""
    if event.get("hook_event_name") == "Stop":
        if event.get("stop_hook_active") or not PROPOSAL.search(event.get("last_assistant_message") or ""):
            return set()
        return {event["cwd"]}
    found = set()
    for folder, command, _ in steps((event.get("tool_input") or {}).get("command"), event["cwd"]):
        if COMMIT.search(command):
            other = re.search(r"\bgit\s+-C\s+(\"[^\"]+\"|'[^']+'|\S+)", command)
            found.add(resolve(folder, other[1]) if other else folder)
    return found


def main():
    event = json.load(sys.stdin)
    roots = sorted({project(folder) for folder in folders(event)})
    wanted = [path for root in roots for name in RULES if os.path.exists(path := os.path.join(root, name))]
    if not wanted:
        return 0
    try:
        files = unread(event, wanted)
    except Exception as error:  # Unsure means unread.
        print(f"commit-rules hook could not read the transcript: {error}", file=sys.stderr)
        files = wanted
    if not files:
        return 0
    print(
        f"Commit rules not read since the user's last message. Run `cat {' '.join(files)}` in a call of its own "
        "and follow them, not your memory: list the commit's files, split it when they do two different things, "
        "choose the type by effect, check the message with the project's own tool (Limon or commitlint) and the "
        "commit's files, and only then commit or propose it.",
        file=sys.stderr,
    )
    return 2


sys.exit(main())
