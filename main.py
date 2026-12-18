import os

LINE = (
    "Bug: Babysitter rang me mid-date to ask where Kevin was because my "
    "shared calendar said 'feed Kevin' and Kevin is my sourdough."
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = os.environ.get("ENTRY_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
