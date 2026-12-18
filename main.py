import os

LINE = (
    "Sorry boss, woke at 10:04 to 23 missed calls and my cat on my chest, "
    "looking like HR about to fire me. Sprinting in."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
