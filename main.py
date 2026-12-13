import os

LINE = (
    "In its annual self-review, my AI coworker wrote 'great listener,' "
    "citing 312 meetings of me talking to myself."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
