import os

LINE = (
    "I'm your alarm, and I snoozed myself: after six months of you ignoring me, "
    "I finally took the hint and started sleeping in too."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
