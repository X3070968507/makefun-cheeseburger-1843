"""One-line cheeseburger recipe entry: writes the recipe to /output/entry.txt."""

import os

# Classic build, amounts named: soft bun, thin patty, American cheese,
# pickle chips, diced onion, ketchup and mustard -- nothing off-brief.
RECIPE = (
    "Warm toasted soft bun, thin 45g beef patty griddled crisp-edged with "
    "salt and pepper, melted American cheese, two pickle chips, diced "
    "onion, ketchup, mustard."
)
MAX_CHARS = 160


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text.strip() == text and "\n" not in text
    for word in ("bun", "beef patty", "American cheese", "pickle"):
        assert word in text, word


def main():
    validate(RECIPE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    os.chmod(path, 0o644)
    # Read back so a truncated write fails here, not at the 160-char gate.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == RECIPE
    print(RECIPE)


if __name__ == "__main__":
    main()
