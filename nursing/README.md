# ATI TEAS 7 decks

Anki decks for the ATI TEAS 7 nursing entrance exam, organized by the official
content outline (Reading, Math, Science, English & Language Usage, plus their
sub-areas).

## Build

Run with any Python that has the `anki` package (it isn't in the system Python):

```
uv venv -p 3.12 .anki-venv
uv pip install -p .anki-venv anki==26.11
.anki-venv\Scripts\python.exe nursing\build_teas7.py
```

Output (gitignored):

| File | What |
|------|------|
| `dist/ATI_TEAS_7.apkg` | master deck: every section |
| `dist/sections/TEAS 7 - <Section>.apkg` | one deck per section (Reading, Math, Science, English and Language Usage), with its sub-areas as subdecks |

The master deck also has a short `0 Test Overview` deck (format, timing,
question counts from the official outline).

Packages are exported in the legacy `.apkg` format (`collection.anki21`, schema 11),
which every Anki 2.1+ release, AnkiDroid and AnkiMobile can import. Import was tested in
Anki 2.1.35, 2.1.49, 2.1.66, 23.12, 24.11, 25.09, 26.5, 26.8, 26.9, 26.11 and the 26.12 beta. The card styling has dark-mode rules
for both desktop (`.nightMode`) and AnkiDroid (`.night_mode`).

Import with **Anki → File → Import**. All packages share note GUIDs, so you can
import the master deck, any section decks, or a rebuilt version on top
without creating duplicates; your review history is kept.

## Content

- `teas7/*.py`: original cards, one module per sub-area (plus `*_extra`, `math_dosage`, `eng_formats` for alternate-format practice) (`B` basic, `M`
  multiple choice, `C` cloze; see `teas7/_cards.py`). They cover every
  objective in the official TEAS 7 outline, with extra weight on gaps in the
  source decks (Reading, Math conversions, Scientific Reasoning,
  microbiology, chemistry reactions, grammar).
- `sources.py`: any third-party `.apkg` dropped into `nursing/` gets merged at
  build time and filed into the same tree, by its tags, its deck name, or a
  keyword classifier. Text notes are converted to the same TEAS7 note types
  as the original cards (MCQs parsed into choices, HTML cleaned, long
  single-deletion clozes split into one card per blank); image-occlusion notes
  keep their own note type and media. Cross-deck duplicates are dropped, and
  known-broken cards are patched (`FIXES`).
- `source_fixes.json` (gitignored: it quotes third-party text): reviewed
  corrections to source notes, keyed by GUID. Each entry is a list of
  `{field, find, replace}` edits (empty `find` replaces the field),
  `{answer: "C"}`, `{deck: "<full deck name>"}` or `{delete: "<reason>"}`. A
  `find` that no longer matches stops the build, so a stale fix can't silently
  do nothing. Imported notes are tagged
  `TEAS7::source::<deck>`, so in Anki you can filter or suspend a single
  source. Source decks are not committed. Use `--no-sources` to build only the
  original cards.

Every science Basic card's front is a full question ("What is osmosis?"), not a bare
term. Term ↔ definition cards (`TEAS7 Basic (and reversed)`) carry the prompt in the
template: "Define:" on the term side, "Which term matches this description?" on the
reverse.

Community notes ship under their own stable GUID (`t7s…`, derived from the source note's
GUID; see `ship_guid` in `sources.py`). If they kept the source GUID, anyone who already has
that community deck would have them skipped as "conflicting" (same GUID, different note
type), leaving the old unreviewed text in place. With their own GUIDs they import next to it.
`source_fixes.json` and `--dump` output stay keyed by the source GUID.

Each original card's GUID comes from its first field (plus the choices, for MCQs).
Editing a card's front gives it a new identity, so fix the back when you can.

Not affiliated with or endorsed by ATI.
