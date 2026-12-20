import os

LINE = "Calling in sick — I sneezed so hard my smartwatch asked if I'd been in a car crash, then called my mom, who believed it instantly."


def main():
    # Entry constraints: a single line of at most 160 characters.
    assert len(LINE) <= 160
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
