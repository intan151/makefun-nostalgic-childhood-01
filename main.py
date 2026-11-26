"""Make the AI Judge Feel Nostalgic: A Childhood Memory.

Stdlib only, no network, no randomness: the output is byte-identical on
every run. One single sentence (200 characters) recalling a childhood
memory: a grandmother, a rice pot, rain outside, and the small honest
detail that she always saved the crispy bottom scrapings for her
grandchild while pretending she had not.
"""

import os

ENTRY = (
    "Every rainy afternoon my grandmother lifted the lid off the rice pot, "
    "and the steam fogged her glasses as she scraped the crispy bottom "
    "into my bowl, pretending she had not saved the best part for me."
)


def main():
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: the file on disk must be exactly the entry, nothing else.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
