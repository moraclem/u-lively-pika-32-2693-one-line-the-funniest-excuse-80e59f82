import os

LINE = 'Calling in sick: HR diagnosed my fever from my 8am calendar block titled "Beach Day (Do Not Move)."'


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
