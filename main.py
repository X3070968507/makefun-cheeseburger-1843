"""One-line cheeseburger recipe entry: writes the recipe to /output/entry.txt."""

import os

RECIPE = (
    "Toast a soft bun, sear a thin 45g beef patty with salt and pepper, "
    "melt American cheese on top, then add pickles, diced onion, "
    "ketchup and mustard."
)
MAX_CHARS = 160


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    assert 1 <= len(RECIPE) <= MAX_CHARS, len(RECIPE)
    assert "\n" not in RECIPE
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
