import os
from pathlib import Path

LINE = (
    "Sorry boss, I answered your 9:15 'where are you?' in my sleep with 'omw'. "
    "I fired sleep-me. Real me is 12 minutes away."
)


def main():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    out_dir = Path(configured) if configured else Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
