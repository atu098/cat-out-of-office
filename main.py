#!/usr/bin/env python3
"""Cat's Out-of-Office: one-line auto-reply written by the cat in charge."""
# Draft notes:
# - The brief is one short line: the out-of-office auto-reply a cat
#   sets up while its owner is away on vacation, judged pairwise on
#   subject fit, genuine funniness, feline voice, punch and freshness.
# - Gate: /output/entry.txt must be UTF-8, 1 to 200 characters,
#   and not only white space. One line, well under the cap.
# - First drafts leaned on stock cat jokes (knocked it off the desk,
#   sat on your email, sixteen-hour nap); each alone felt familiar.
# - The stronger frame is a coup: the human leaves, the cat promotes
#   itself, and office rules get rewritten in cat priorities.
# - "All meetings are cancelled, naps are mandatory" turns the OOO
#   format against itself, which is the joke's engine.
# - Ending on "which is never" gives the deadpan payoff: the cat is
#   not deferring the reply, it is abolishing it.
# - Kept "My human is on vacation" up front so subject fit is
#   unmistakable in the first five words.
# - No greeting or sign-off: an auto-reply that wastes words on
#   politeness would not sound like a cat wrote it.
# - Self-check below asserts length and non-blank before writing,
#   so a bad edit fails loudly instead of failing the gate silently.

import os

ENTRY = (
    "My human is on vacation, so I'm in charge now: meetings are "
    "cancelled, naps are mandatory, and your email will be answered "
    "when I feel like it — which is never."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
