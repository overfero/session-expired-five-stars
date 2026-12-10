import os
from pathlib import Path

# One line, no newline: the expiry notice is funny enough without formatting.
LINE = (
    "Your session expired 40 minutes ago. "
    "You kept typing. "
    "We read it twice. "
    "Five stars. "
    "We're publishing it."
)

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8", newline="")
    os.chmod(target, 0o644)

if __name__ == "__main__":
    main()
