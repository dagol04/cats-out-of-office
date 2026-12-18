#!/usr/bin/env python3
"""Cat's Out-of-Office -- one-line entry writer.

The bounty asks for a single short funny line: the out-of-office email
auto-reply a cat sets up while its owner is away on vacation.  A judge
model compares entries two at a time, weighing (in order) whether the
line is on that subject, whether it is genuinely funny, whether it
sounds like a cat wrote it (feline habits, priorities, self-importance)
rather than a generic office worker, whether it lands quickly and pays
off cleanly, and whether it feels fresh rather than a stock cat joke.

Drafting notes (kept here so the choice below is auditable):

Round one produced twenty candidates.  The weak ones leaned on stock
material the brief warns about: knocking things off the desk as the
whole joke, walking across the keyboard to type ";;;;;pppp", a bare
3 a.m. scream, and the empty-bowl complaint on its own.  Those read as
jokes *about* a cat rather than a reply *by* one.

The stronger family of drafts used a specifically feline piece of
logic: a cat sitting on something claims it.  That gives the reply a
cat's own reasoning, a small escalation (read -> sat on -> mine ->
therefore no answer owed), and a clean payoff in one line.  First
person helped too: "I am the cat in charge" is self-importance doing
the work, where third-person versions sounded like the owner joking.

Runner-up family: classifying the sender's email as "not food" and
offering escalation only by opening a can.  Funny and on-subject, but
the can opener is a more familiar beat than the ownership claim.

The line chosen below is the tightest version of the winning family.
It names the vacation, puts the cat in charge of email, applies the
sitting rule, and lands the refusal as the final clause: the cat does
not answer its own property.  An earlier version ended "I don't have
to answer it", which explained the joke; the property line states the
cat's rule instead and lets the reader finish it, which is funnier
and more deadpan.  No puns: the brief explicitly prefers a real laugh
over a mild pun, so "purr-fect" style wordplay was cut everywhere.

Determinism: the program writes one fixed string, no clock, no
randomness, no input, so two runs produce identical bytes.  The gate
wants UTF-8 text of 1 to 200 characters in /output/entry.txt, not
only whitespace; the chosen line is well inside that.  Locally, when
/output does not exist or is not writable, it falls back to writing
entry.txt beside this file so a developer can inspect the result
without root -- the grader's sandbox provides /output.
"""

import os
import sys

# The entry: one line, first person, cat logic, clean payoff.
LINE = (
    "My human is on vacation and I, the cat, am covering email. "
    "Your message has been sat on, which makes it mine, and I do "
    "not answer my own property."
)


def validate(line: str) -> str:
    """Enforce the gate's shape locally so a bad edit fails loudly."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    count = len(line)
    if count < 1 or count > 200:
        raise ValueError(f"entry is {count} characters; gate allows 1-200")
    # Must round-trip as UTF-8, exactly as the gate will read it.
    line.encode("utf-8").decode("utf-8")
    return line


def output_path() -> str:
    """Prefer the grader's /output; fall back beside this file."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main() -> int:
    line = validate(LINE)
    path = output_path()
    # Write bytes explicitly: no platform newline translation, so the
    # file is byte-identical on every run and every machine.
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
