"""I Was Never Here.

Deny Everything: The Cat on the Keyboard, make.fun $2 across 10 places.
The frame is one close-up gag: an orange cat fills most of the picture,
stares straight at the camera with wide innocent eyes, and keeps one big
white paw planted on the laptop keys while gibberish glows on the screen.
Nothing else competes for attention, so the denial reads in two seconds.
This program copies the finished 1024x1024 JPEG beside it to the output
path the kit grades, after checking the size cap and JPEG magic bytes.
"""

import os

MAX_BYTES = 1024 * 1024
OUTPUT_PATH = "/output/entry.png"


def load_entry_bytes():
    folder = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(folder, "entry.jpg")
    with open(source, "rb") as handle:
        data = handle.read()
    assert data[:2] == b"\xff\xd8", "entry.jpg is not a JPEG"
    assert 0 < len(data) <= MAX_BYTES, len(data)
    return data


def main():
    payload = load_entry_bytes()
    assert payload[-2:] == b"\xff\xd9", "JPEG end marker missing"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    print("wrote", OUTPUT_PATH, len(payload), "bytes")


if __name__ == "__main__":
    main()
