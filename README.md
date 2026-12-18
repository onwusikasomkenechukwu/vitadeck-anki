# VitaDeck

**Anki-compatible flashcard review client for the PlayStation Vita, with a desktop exporter/importer.**

VitaDeck turns a PS Vita into a dedicated spaced-repetition machine. You export your Anki
decks on the desktop into a frozen, Vita-friendly package format, review them on the go with
a neo-brutalist UI (gamification, per-deck stats, audio, images, session resume), and replay
your grades back into your real Anki collection through Anki's own scheduler.

It runs fully offline — no AnkiWeb, no network, no account.

---

## How it works

```
 .apkg ──exporter.py──►  <deck>.vitadeck  ──USB──►  ux0:data/vitadeck/  ──►  Vita reviewer
                          (cards.sqlite, media,                                   │ grades
                           manifest.json, ...)                                    ▼
 Anki collection  ◄──importer.py──  reviews.jsonl  ◄──USB──  ux0:data/vitadeck/<deck>/
```

Two codebases meet at the **`.vitadeck`** package format (see [`FORMAT.md`](FORMAT.md), the
frozen v1 spec):

- **Desktop (Python, stdlib + `zstandard`):**
  - `exporter.py` — reads `.apkg` (incl. modern zstd `.anki21b`), resolves templates/cloze/HTML
    to ready-to-render front/back, hashes media, and writes a `.vitadeck` folder.
  - `importer.py` — drains `reviews.jsonl` and replays each grade into a live `collection.anki2`
    via `col.sched.answerCard()`.
- **Vita (C++ / [vitaSDK](https://vitasdk.org)):** `vita_app2/` — opens `cards.sqlite` read-only,
  renders cards, records grades to `reviews.jsonl`.

## Features

- **Deck picker** — scans `ux0:data/vitadeck/` for `.vitadeck` folders; D-pad / left-stick nav.
- **Reviewer** — cloze rendering, word-wrapped text, image cards (32-entry texture LRU),
  `<pre>` code blocks, table→text, long-answer scrolling, and an on-screen grade-button row.
- **Gamification** — streaks (with freeze tokens), XP/levels, daily missions, achievements,
  a session-summary screen (`player.json`).
- **Per-deck stats** — today's summary cards + a 90-day activity heatmap with a day cursor.
- **Session resume** — `progress.json` lets you pick up mid-deck.
- **Audio** — SFX + streaming background music (user-supplied; see *Assets* below).
- **Neo-brutalist UI** — cream + halftone background, hard shadows, Space Grotesk via freetype.

## Build

**Desktop**
```bash
pip install -r requirements.txt   # zstandard (exporter), for .anki21b support
python exporter.py path/to/deck.apkg out/
# ...review on the Vita, then:
python importer.py out/deck.vitadeck "%APPDATA%/Anki2/<profile>/collection.anki2"
```
> `importer.py` needs the `anki` package, which isn't on PyPI for the newest Pythons. Make a
> venv for it (`uv venv -p 3.12 .anki-venv` then `uv pip install -p .anki-venv anki==26.11`,
> matching your Anki version), or use the old launcher's `%LOCALAPPDATA%/AnkiProgramFiles/.venv`
> if you have one. **Close Anki first.**

**Vita** (requires vitaSDK)
```bash
cd vita_app2 && cmake -S . -B build && cmake --build build
# -> build/vitadeck_p3.vpk  (install with VitaShell)
```

## Install on the Vita

1. Install `vitadeck_p3.vpk` via VitaShell.
2. Copy your exported `<deck>.vitadeck` folders to `ux0:data/vitadeck/`.
3. (Optional) drop the BGM streams (`menu0/menu1/rev0/rev1.raw`, mono 48k s16) in
   `ux0:data/vitadeck/`.

## Bundled deck project: ATI TEAS 7 (nursing school entrance)

[`nursing/`](nursing/README.md) builds Anki decks for the **ATI TEAS 7**, the entrance exam
many US nursing programs require. They're organized by the official content outline:

- **Master deck** `ATI_TEAS_7.apkg`: a short test-overview deck (format, timing, question
  counts), then Reading, Math, Science, and English & Language Usage, each with its official
  sub-areas as subdecks.
- **Four section decks** (`TEAS 7 - Reading.apkg`, etc.) for studying one section at a time.
  They share GUIDs with the master deck, so importing both never creates duplicates.

Content comes from two places:

- **Original cards** (`nursing/teas7/*.py`, about 620). They cover every outline objective,
  with extra weight on topics the community decks miss: reading passages, unit conversions
  and dosage math, scientific reasoning, microbiology, grammar. They also include practice in
  the TEAS 7 alternate formats (select-all-that-apply, ordered response).
- **Community decks you supply.** Drop `.apkg` files into `nursing/` and the build merges
  them into the same tree:
  - text notes are converted to the TEAS7 note types (MCQs parsed into choices, HTML
    cleaned, long clozes split into one card per blank);
  - image-occlusion notes are kept as they are;
  - duplicates across decks are dropped.

  Every note is fact-checked before it ships. The reviewed corrections, deletions, and
  re-filings live in `nursing/source_fixes.json`; a fix that no longer matches stops the build.

```bash
.anki-venv/Scripts/python.exe nursing/build_teas7.py   # any Python with the anki package
# -> nursing/dist/ATI_TEAS_7.apkg, nursing/dist/sections/TEAS 7 - <Section>.apkg
python exporter.py nursing/dist/ATI_TEAS_7.apkg out/   # optional: take it to the Vita
```

The community decks, build output, and `source_fixes.json` (it quotes third-party text) are
gitignored. Keep a backup of `source_fixes.json` alongside the source decks: without it, a
rebuild brings back the unreviewed versions. Not affiliated with or endorsed by ATI.

## Assets not in this repo

To keep the repo clean and avoid redistributing third-party content, the `.gitignore`
excludes: `.apkg` decks and their exports (including the TEAS 7 source decks, builds, and
`nursing/source_fixes.json`), all audio (the background music and SFX are
**user-supplied**), build artifacts, and crash dumps. The bundled **Space Grotesk** fonts are
included under the SIL Open Font License.

## Repo layout

| Path | What |
|------|------|
| `exporter.py`, `importer.py` | desktop pipeline |
| `FORMAT.md` | the frozen `.vitadeck` v1 spec |
| `vita_app2/` | the Vita app — `main.cpp`, `font.h`, `draw.h`, `audio.h`, `CMakeLists.txt` |
| `vita_app2/assets/fonts/` | Space Grotesk (OFL) |
| `nursing/` | ATI TEAS 7 deck builder: `build_teas7.py`, `sources.py`, original cards in `teas7/` |
| `PROJECT_RECAP.md` | full development history / architecture tour |

## Status

Confirmed working on hardware. One known cosmetic limitation: the custom LiveArea splash
background doesn't display on install-over (the bubble icon and name apply correctly). See
[`PROJECT_RECAP.md`](PROJECT_RECAP.md) for the full story.

## License

[MIT](LICENSE) © 2026 Somkene Onwusika. The bundled Space Grotesk fonts are under the SIL
Open Font License (see [`LICENSE`](LICENSE)).

## Credits

- [Space Grotesk](https://github.com/floriankarsten/space-grotesk) — SIL Open Font License.
- Built with [vitaSDK](https://vitasdk.org) and [vita2d](https://github.com/xerpi/libvita2d).
