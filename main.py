import os

ENTRY = (
    "You stood behind my chair saying 'no pressure, just watching' "
    "for 26 minutes, then asked why the report was late. "
    "The pressure had a name."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
