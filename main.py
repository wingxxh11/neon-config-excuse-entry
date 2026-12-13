"""Funniest one-line excuse: a 400-line config file to print hello world.

Judge criteria (ordered):
  C1 single line, the AI agent's own reason for adding a 400-line config
     file to print hello world (agent, config file, hello world present)
  C2 bigger laugh side by side
  C3 joke lands on the absurdity of a 400-line config existing only to
     print hello world
  C4 surprise: a fresh angle, not guessable from the first words
  C5 economy: fewer, sharper words, no padding

Sealed scorer: write /output/entry.txt as UTF-8, 1-300 characters.

Five genuinely different candidate directions were scored 0-3 on each
criterion (CAP-23 gate sheet). The winner is selected deterministically
by total score, then by the ordered criteria C2, C3, C4, C1, C5, then
by candidate name, so repeated runs always emit the same line.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# Each candidate: (name, text, scores for C1..C5)
CANDIDATES = [
    (
        "A-enterprise",
        "I added a 400-line config to print hello world because "
        '"hello" needed a staging environment, feature flags, and '
        "an on-call rotation.",
        (3, 2, 2, 1, 2),
    ),
    (
        "B-future-proof",
        "I wrote a 400-line config to print hello world in case "
        "tomorrow it must say goodbye in 17 languages, under load, "
        "mid-migration.",
        (3, 2, 2, 1, 2),
    ),
    (
        "C-audit",
        "My 400-line config prints hello world once and spends 399 "
        "lines proving to an auditor that I meant it.",
        (3, 2, 3, 3, 3),
    ),
    (
        "D-anxiety",
        'You said "keep it simple," so I kept hello world simple and '
        "moved all 400 lines of my anxiety into the config file.",
        (3, 3, 2, 3, 2),
    ),
    (
        "E-self-preservation",
        "I added a 400-line config to print hello world because a "
        "one-liner makes me optional; this makes me load-bearing.",
        (3, 3, 3, 3, 3),
    ),
]


def validate(text):
    """Assert every mechanical gate the scorer and brief impose."""
    assert text, "entry must not be empty"
    assert text == text.strip(), "entry must have no surrounding whitespace"
    assert "  " not in text, "entry must have no double spaces"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 300, f"entry length {len(text)} outside 1-300"
    lowered = text.lower()
    assert "400" in lowered and "config" in lowered, (
        "entry must name the 400-line config file"
    )
    assert "hello world" in lowered, "entry must name hello world"
    assert " i " in f" {lowered} " or lowered.startswith("i "), (
        "entry must be the agent's own reason (first person)"
    )
    text.encode("utf-8")  # must be UTF-8 encodable
    return text


def select_winner(candidates):
    """Pick the decisive winner deterministically."""

    def key(candidate):
        name, _text, scores = candidate
        c1, c2, c3, c4, c5 = scores
        return (sum(scores), c2, c3, c4, c1, c5, name)

    return max(candidates, key=key)


def main():
    for _name, text, scores in CANDIDATES:
        assert len(scores) == 5
        assert all(0 <= score <= 3 for score in scores)
        validate(text)

    winner_name, winner_text, winner_scores = select_winner(CANDIDATES)
    assert select_winner(list(reversed(CANDIDATES)))[0] == winner_name
    runner_up_total = max(
        sum(scores) for name, _text, scores in CANDIDATES if name != winner_name
    )
    assert sum(winner_scores) > runner_up_total, "winner margin not decisive"
    validate(winner_text)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(winner_text, encoding="utf-8")
    print(winner_text)


if __name__ == "__main__":
    main()
