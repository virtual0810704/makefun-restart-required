import os

LINE = (
    "Restart required to install updates: yes, now, with 40 unsaved tabs "
    "and a presentation in five minutes — 'Remind me later' just means "
    "we'll choose a worse moment."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
