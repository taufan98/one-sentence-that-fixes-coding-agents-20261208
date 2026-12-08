#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents - make.fun bounty entry.

Writes a single system-prompt line (under 200 characters) to
/output/entry.txt. The line targets a real coding-agent failure mode -
hallucinated APIs: agents inventing library functions that do not exist
and shipping code that cannot run. It names the exact behaviour wanted
(check the call against the installed version's real docs or source
before using it), closes the loop the agent would otherwise skip, and
is short and concrete enough to paste into a system prompt or CLAUDE.md
unchanged. The line below is 137 characters, so it passes the sealed
gate's 1-200 character check.
"""
import os

LINE = (
    "Before using any library function, verify it exists in the installed "
    "version's real docs or source \u2014 never call an API from memory alone."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-200")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back: the gate rejects an empty or whitespace-only file,
    # so confirm what landed on disk is exactly the line above.
    written = open(out_path, encoding="utf-8").read()
    if written != LINE or not written.strip():
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
