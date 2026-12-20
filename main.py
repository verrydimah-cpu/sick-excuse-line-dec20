import os

LINE = 'Calling in sick: I sneezed so hard my smartwatch reported a car crash to Mom, who texted, "Who hit you?"'


def main():
    # Entry constraints: one line, at most 160 characters, punchline last.
    assert len(LINE) <= 160
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
