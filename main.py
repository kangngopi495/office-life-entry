"""One Line About Office Life — make.fun entry.

Writes a single joke about office life to /output/entry.txt.

The joke is built from a setup and a punchline: the setup is the
daily-standup ritual of reporting "no blockers", the punchline reframes
that little lie as the only way to avoid a second standup. The text is
assembled here from its two halves so the structure is explicit, then
checked against the competition gate (one line, 1-200 characters)
before anything is written.
"""

SETUP = "In standup I said 'no blockers' while blocked on three things, "
PUNCHLINE = "because honesty would have required a second standup."

JOKE = SETUP + PUNCHLINE


def build_joke():
    text = JOKE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("joke must be 1-200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    return text


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_joke())


if __name__ == "__main__":
    main()
