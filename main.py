import os
from pathlib import Path

ENTRY = "Third night running, he whispered at 2 a.m., 'Don't let me go to work.' So this pillow didn't let him. I'm the only one here who listens."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        path = Path(output_dir)
        if path.is_dir() or not path.suffix:
            path = path / "entry.txt"
    else:
        path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
