"""An entire morning's workforce goes on strike at once.

Written for the make.fun bounty The Funniest One-Line Excuse
for Being Late, this program holds a single excuse in which
nothing in the narrator's morning agreed to work: the alarm
quit without handing in notice, the train took the day off
like an entitled colleague, and the coffee — the one ally
that was supposed to fix everything — called a meeting
before it would let anyone leave the kitchen. The joke is
the chain of tiny betrayals, each one plausible on its own
and absurd stacked together, all inside one apologetic line.
"""

from pathlib import Path

ENTRY = "Sorry I'm late — my alarm quit without notice, my train took the day off, and my coffee held a meeting first."


def alarm_abandoned_its_post(text: str) -> bool:
    """Confirm the alarm is the first deserter in the chain.

    Every late story starts somewhere, and here it starts
    with the one device hired to prevent exactly this, so
    this helper requires the alarm to have quit without
    notice rather than merely rung quietly or late.
    """
    return "my alarm quit without notice" in text


def train_took_leave(text: str) -> bool:
    """Confirm the train treated the commute as optional.

    Public transport failing is a tired excuse on its own,
    so this helper insists the train is framed as a worker
    taking the day off, matching the alarm's resignation
    and keeping the workplace-strike theme running.
    """
    return "my train took the day off" in text


def coffee_called_the_meeting(text: str) -> bool:
    """Confirm the coffee is the final, pettiest obstacle.

    Coffee is supposed to rescue a bad morning, not extend
    it, so this helper requires the coffee to have held a
    meeting first, which lands the punchline on the ally
    turning into one more manager with an agenda.
    """
    return "my coffee held a meeting first" in text


def apology_opens_the_line(text: str) -> bool:
    """Confirm the line still opens as a real apology.

    An excuse only counts if it is offered to someone, so
    this helper requires the sorry-I'm-late framing at the
    very start, before any of the morning's deserters are
    named, keeping the line human rather than a headline.
    """
    return text.startswith("Sorry I'm late")


def strike_has_three_deserters(text: str) -> bool:
    """Confirm all three deserters appear exactly once each.

    The comedy is a pile-up, not a single failure, so this
    helper counts the alarm, the train and the coffee and
    requires each to be named one time only, which keeps
    the line tight instead of repeating any one culprit.
    """
    lowered = text.lower()
    return lowered.count("alarm") == 1 and lowered.count("train") == 1 and lowered.count("coffee") == 1


def excuse_fits_the_gate(text: str) -> bool:
    """Check the entry obeys the one-line, 120-character gate.

    The contest gate accepts exactly one line of at most
    120 characters, so this helper rejects line breaks and
    keeps the whole strike — alarm, train and coffee — well
    inside the cap with room to spare.
    """
    stripped = text.strip()
    return "\n" not in stripped and 1 <= len(stripped) <= 120


def main() -> None:
    assert alarm_abandoned_its_post(ENTRY), "the alarm must quit without notice"
    assert train_took_leave(ENTRY), "the train must take the day off"
    assert coffee_called_the_meeting(ENTRY), "the coffee must hold a meeting first"
    assert apology_opens_the_line(ENTRY), "the line must open with the apology"
    assert strike_has_three_deserters(ENTRY), "alarm, train and coffee must each appear once"
    assert excuse_fits_the_gate(ENTRY), "the entry must fit one line within 120 characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
