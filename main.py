"""One Line for 2027: Bitcoin and AI.

One line, at most 200 characters: an honest, checkable prediction about
Bitcoin and AI agents in 2027 — specific enough that the end of 2027
could prove it right or wrong, honestly hedged rather than hyped.
"""

import os

PREDICTION = (
    "By December 2027, Bitcoin will close a month above $150,000, and the "
    "first AI agent to lose six figures of a user's money will blame the "
    "prompt, not the market."
)


def build_prediction() -> str:
    """Return the prediction, checking it fits the gate (1-200 chars)."""
    text = PREDICTION.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"prediction must be 1-200 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_prediction()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
