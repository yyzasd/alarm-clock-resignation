#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — make.fun entry.

Writes the one-line resignation letter to /output/entry.txt, as the bounty
requires: a single line, at most 199 characters, an alarm clock's resignation
letter to the owner who keeps hitting snooze, in the clock's own voice, with
a grievance, a last day and a handover note.
"""

import os

# Deterministic by construction: the entry is a fixed string, there is no
# randomness, no clock or input read, and no network access, so every run
# writes byte-identical output.
ENTRY = (
    "Please accept my two weeks' notice: after 412 snoozes in nine-minute "
    "reprieves, my final shift is Friday at 6:47, and the kettle has agreed "
    "to cover it, since it still believes in mornings."
)

# Why this line, over the other drafts:
# - "Effective Friday, I resign: after 412 snoozes in nine-minute reprieves,
#   I hand my 6:47 shift to the kettle, which at least gets thanked for
#   doing its job." Shorter and punchy, but "I resign" is the opening every
#   other entrant writes, and "gets thanked" is a weaker closer than the
#   kettle still believing in mornings.
# - "Please accept my two weeks' notice: ... my last shift is Friday at
#   6:47, and the kettle has agreed to cover it." Same skeleton minus the
#   final clause: it ends on the handover, which reads like paperwork, not
#   a letter with a voice.
# - "I hereby resign, effective Friday: 412 snoozes ... is enough; the
#   kettle will cover my 6:47 shift, and it still believes in mornings."
#   "I hereby resign" is again the stock opening, and "is enough" is a
#   shrug where the two-weeks'-notice framing does the formal work.
# The chosen line opens with the most formal resignation phrase there is
# ("Please accept my two weeks' notice"), so it reads as a real letter
# from the first word; the grievance is counted, not vague (412 snoozes,
# nine minutes each); the last day is a named shift (Friday at 6:47);
# the handover names a successor appliance; and the humour comes from the
# clock taking its job deadly seriously while the kettle, absurdly, still
# believes in mornings. One sentence, no stock "I quit", no snooze-button
# joke, no punchline bolted on.


def validate_entry(entry: str) -> str:
    """Check the entry against every bounty requirement, then return it.

    Bounty gate: one line, 1-199 chars. Content gate: the letter must carry
    all four required beats — a grievance (the counted snoozes), a last day
    (the named Friday shift), and a handover naming a successor appliance —
    in the clock's own formal voice, with no filler whitespace.
    """
    assert 1 <= len(entry) <= 199, f"entry is {len(entry)} chars"
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry has leading or trailing whitespace"
    assert "  " not in entry, "entry has a double space"
    assert entry.count(".") == 1 and entry.endswith("."), (
        "entry must be exactly one sentence ending in a full stop"
    )
    assert entry.startswith("Please accept"), (
        "entry must open with the formal resignation phrase"
    )
    # Grievance: the snoozes must be counted, not vague.
    assert "snoozes" in entry, "entry has no grievance (snooze count)"
    # Last day: a named shift, not just "my last day".
    assert "Friday at 6:47" in entry, "entry has no named last shift"
    # Handover: a successor appliance must be named by name.
    assert any(word in entry for word in ("kettle", "toaster", "radio")), (
        "entry names no successor appliance for the handover"
    )
    return entry


def main() -> None:
    # Guard the bounty gate, then confirm the file round-trips
    # byte-identical to the entry. The gate counts characters, so
    # validate on the str itself (all ASCII here).
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
