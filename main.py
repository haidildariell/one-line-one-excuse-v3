"""One Line, One Excuse v3 — writes a single funny excuse sentence.

The program emits exactly one line of text to /output/entry.txt:
the studio's excuse for delaying its biggest game. No trailing
newline, no extra output, fully deterministic.
"""

import os

ENTRY = (
    "A render-test dragon escaped the engine, nested inside our server "
    "racks, and keeps breathing fire on anyone who tries to reboot "
    "the build."
)


def build_entry():
    """Assemble the excuse from its three beats and validate the gate.

    Beats: the escape, the nesting, the blocked reboot. The result
    must stay one line of 1-200 characters, matching the gate.
    """
    parts = ENTRY.split("  ")
    text = " ".join(p.strip() for p in parts if p.strip())
    if not 1 <= len(text) <= 200 or "\n" in text:
        raise ValueError("entry must be one line of 1-200 characters")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
