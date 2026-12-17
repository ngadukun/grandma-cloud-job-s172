"""Explain a cloud engineer's job to grandma in one sentence: her
photo-album world (a warehouse, a shelf, rent) carrying the joke."""

import os

LINE = (
    "Grandma, I'm a cloud engineer: I keep everyone's photos in a "
    "warehouse you'll never see, then charge them rent for the shelf.\n"
)


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
