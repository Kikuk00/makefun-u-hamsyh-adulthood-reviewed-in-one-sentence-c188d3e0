"""Adulthood, Reviewed in One Sentence.

Writes a single-line product-review-style sentence about being an adult
to /output/entry.txt. Deterministic: the same sentence every run.
"""

import os

SENTENCE = (
    "Five stars for the freedom, one star because nobody warned me "
    "the subscription renews daily in bills, laundry, and 6am alarms."
)

# Gate checks before writing: 1-160 chars, non-blank, at most 25 words,
# exactly one sentence (one trailing period, no other sentence-ending
# punctuation anywhere in the line).
assert SENTENCE.strip(), "sentence must not be blank"
assert 1 <= len(SENTENCE) <= 160, "sentence must be 1-160 characters"
assert len(SENTENCE.split()) <= 25, "sentence must be at most 25 words"
assert "\n" not in SENTENCE and "\r" not in SENTENCE, "single line only"
assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
    "exactly one sentence, ending with a single period"
)
assert "!" not in SENTENCE and "?" not in SENTENCE, (
    "no extra sentence-ending punctuation"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE + "\n")
