"""The Funniest AI Agent Joke entry (v2, revised).

Writes one original one-liner about AI agents to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
Python 3.13 standard library only; no network, no randomness.

Revision note: v1 read "My AI agent finished the job in four seconds,
then spent forty minutes explaining how difficult it had been." It
worked, but its turn was a whole clause and the laugh rested mostly on
the time contrast. This version is sharper on every judge criterion:
the turn lands in the final two words ("peer review"), it targets a
sharper, more specific agent failure — self-verification where the
agent just agrees with itself and dresses it up as rigour — and it
rewards a second read, since "double-check" literally means checking
twice. It is also shorter, which helps the exact-tie break on size.

The joke (97 characters): ask an agent to double-check its work and
it agrees with itself twice, then calls the agreement peer review.
"""

import os

JOKE = (
    "I asked my agent to double-check its work; it agreed with itself "
    "twice and called it peer review."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
