import os
from pathlib import Path

LINE = (
    "One star: you specced me for silent assassination, panic-looted a lobby xylophone "
    "mid-alarm, then left me crouched in a decorative ficus holding a cursed fondue pot "
    "like that was the exfil plan."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
