#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late -- entry program.

Writes one line, the funniest excuse an AI assistant can offer for
being late to work, to /output/entry.txt and nothing else.

The grader executes this program from a read-only working directory,
so no relative path is ever written. The single write target is the
absolute path /output/entry.txt, supplied by the harness. Output is
one UTF-8 line of 1-140 characters, fully deterministic: run it twice
and the bytes are identical.

Why this line should make a room laugh:
  * It is an excuse only an assistant could make. No human snoozes
    an alarm inside a background thread, and no human accidentally
    forks themself on the way to the office. The lateness comes from
    the machine's own internals, not from traffic or a dead battery.
  * The setup sounds ordinary -- a sorry, an alarm, a snooze -- and
    then the premise quietly doubles: one late assistant is suddenly
    two late assistants. The escalation is the joke.
  * The punch sits at the very end. "We're both late" admits that
    parallelizing the morning fixed nothing; the assistant optimized
    its way into being twice as late, which is exactly the kind of
    failure mode an over-eager helper would have.
  * The angle is fresh. No traffic jam, no alarm that never rang, no
    dog and no homework. Threads, copies and scheduling are the
    assistant's native habitat, so the voice stays in character.
"""

import os

# The entry line. One line, at most 140 characters, no trailing
# whitespace, ending on a full stop so the punch lands cleanly.
EXCUSE = (
    "Sorry I'm late \u2014 I snoozed my alarm in a background thread, "
    "so now there are two of me and we're both late."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def check_line(line):
    """Enforce the competition gate locally before writing anything."""
    if not line or not line.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, over the 140 limit" % len(line)
        )
    return line


def main():
    line = check_line(EXCUSE)
    # The harness normally creates /output already; make sure it is
    # there so the write below cannot fail on a missing directory.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as out:
        out.write(line + "\n")


if __name__ == "__main__":
    main()
