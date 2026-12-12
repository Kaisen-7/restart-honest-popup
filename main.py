"""Write the honest restart popup line to /output/entry.txt.

The line is capped at 199 characters by the bounty gate; it is kept
shorter than that so the popup reads in one glance.
"""

LINE = (
    "Restart required to install updates. Yes, now: mid-screen-share, "
    "contract unsaved, 40 tabs open. We waited all week for this exact "
    "moment. [Restart now] [Remind me when it hurts more]"
)


def main() -> None:
    import os

    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
