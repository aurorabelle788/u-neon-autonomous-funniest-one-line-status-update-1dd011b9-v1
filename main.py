import os

# Final status update, tightened so the punchline mirrors the setup:
# the last percent has recursively delegated itself.
LINE = (
    "Status, day 3: the five-minute task is 99% done; "
    "the remaining 1% spawned subagents, who are also 99% done."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
