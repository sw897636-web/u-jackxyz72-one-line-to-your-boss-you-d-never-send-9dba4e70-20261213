import os

ENTRY = (
    "You ran a 47-minute 'Quick Question' meeting to ask why my "
    "calendar is all meetings, so I'm replying-all: found one."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
