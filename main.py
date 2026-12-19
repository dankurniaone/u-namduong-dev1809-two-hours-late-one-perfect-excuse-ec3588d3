import os

TEXT = (
    "Boss, dream-you fired me at 8:15, so I stayed asleep to negotiate. "
    "Woke two hours late, in by 10:30. Please say he was bluffing."
)


def write_entry(path):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    paths = []
    if out_dir:
        paths.append(os.path.join(out_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    for path in paths:
        try:
            write_entry(path)
        except OSError:
            continue


if __name__ == "__main__":
    main()
