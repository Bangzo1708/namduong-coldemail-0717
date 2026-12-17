"""Cold-email subject-line formula entry.

Peer proof plus a concrete result earns the open; offering a small,
ready-made teardown keeps the ask easy to say yes to. Every bracketed
slot can be refilled for another recipient, offer, or sender.
"""

FORMULA = (
    "Formula: [Similar company] [verb] [metric] [result] "
    "with [tactic]; want the [asset] for [company]?"
)

EXAMPLE = (
    "Example: A 40-store retailer cut returns 31% with fit quizzes; "
    "want the 2-page teardown for Northwind?"
)

ENTRY = FORMULA + "\n" + EXAMPLE + "\n"


def write_entry() -> None:
    """Write the entry where the grader reads it, with a local fallback."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
