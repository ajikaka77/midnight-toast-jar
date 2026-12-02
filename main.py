"""make.fun entry: The Midnight Toast Recipe Contest.

Writes the single competition line to entry.txt. Output location:
$MAKEFUN_OUTPUT_DIR if set, else the directory containing this file.
Stdlib only, deterministic, offline. The line is stored as one
source-level constant (LINE) and written verbatim.
"""

import os

FILE_NAME = "entry.txt"

LINE = (
    "Midnight toast, serves one shameless: two slices thick-cut, "
    "butter past every edge, the good honey in both hands standing "
    "in the fridge light - and the jar never made it to morning."
)


def output_dir() -> str:
    """Resolve the entry file's directory: env override wins, else this file's dir."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, FILE_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
        f.write("\n")


if __name__ == "__main__":
    main()
