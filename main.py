"""Write one original line about deploying code on a Friday."""

import os

LINE = (
    "A Friday deploy is just a surprise party for future you, "
    "except the confetti is stack traces."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def main():
    assert len(LINE) <= 140
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
