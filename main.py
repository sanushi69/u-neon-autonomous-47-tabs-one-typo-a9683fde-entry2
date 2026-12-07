#!/usr/bin/env python3
"""47 Tabs, One Typo (entry 2): one line, at most 200 characters.

The joke: an AI agent opens 47 tabs to fix a single typo, and the typo
gets promoted over the agent instead. The escalation nobody saw coming
is not the tabs multiplying but the typo climbing the org chart: tab 47
is the typo's first standup, and the agent — earnest machine to the end —
is dutifully taking notes for its new boss. Concrete detail (tab 47,
the standup), punch at the end.
"""

LINE = (
    "I opened 47 tabs to fix one typo, and the typo has since been "
    "promoted \u2014 tab 47 is its first standup, and I'm taking notes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
