"""Card constructors shared by every TEAS 7 content module.

Each content module defines:
    DECK  = "ATI TEAS 7::<section>::<subsection>"
    CARDS = [B(...), M(...), C(...), ...]

B  basic      front / back (+ optional extra explanation)
M  multiple   question, four choices, index of the correct one, explanation
C  cloze      text with {{c1::...}} deletions (+ optional extra)

`tags` is a space-separated string of extra tags; the builder adds the
section tags (e.g. TEAS7::Science::AP) automatically from the deck name.

Keep markup to <b>, <i>, <br> so the decks also pass the VitaDeck
exporter's HTML allowlist unchanged.
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Card:
    kind: str                     # "basic" | "mcq" | "cloze"
    fields: dict[str, str]
    tags: list[str] = field(default_factory=list)

    @property
    def key(self) -> str:
        """Identity used for the stable note GUID: the first field (plus the
        choices for MCQs, since generic stems like 'Which word is spelled
        correctly?' repeat)."""
        vals = list(self.fields.values())
        return self.kind + "\x1f" + "\x1f".join(vals[:5] if self.kind == "mcq" else vals[:1])


def B(front: str, back: str, extra: str = "", tags: str = "") -> Card:
    return Card("basic", {"Front": front, "Back": back, "Extra": extra}, tags.split())


def M(question: str, choices: list[str], answer: int, explain: str = "",
      tags: str = "") -> Card:
    if len(choices) != 4:
        raise ValueError(f"MCQ needs 4 choices: {question!r}")
    if len(set(choices)) != 4:
        raise ValueError(f"MCQ has duplicate choices: {question!r}")
    if not 0 <= answer < 4:
        raise ValueError(f"MCQ answer index out of range: {question!r}")
    letters = "ABCD"
    f = {"Question": question}
    for L, ch in zip(letters, choices):
        f[L] = ch
    f["Answer"] = f"{letters[answer]}. {choices[answer]}"
    f["Explanation"] = explain
    return Card("mcq", f, tags.split())


def C(text: str, extra: str = "", tags: str = "") -> Card:
    if "{{c1::" not in text:
        raise ValueError(f"cloze text has no {{{{c1::}}}}: {text!r}")
    return Card("cloze", {"Text": text, "Extra": extra}, tags.split())
