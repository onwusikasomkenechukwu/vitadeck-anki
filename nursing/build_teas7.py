"""Build the ATI TEAS 7 study decks.

Run with Anki's bundled interpreter (the `anki` package isn't in the system
Python):

    %LOCALAPPDATA%\\AnkiProgramFiles\\.venv\\Scripts\\python.exe nursing\\build_teas7.py

Output: nursing/dist/ATI_TEAS_7.apkg              master deck (everything)
        nursing/dist/sections/TEAS 7 - <Section>.apkg   one deck per exam section
Import via Anki > File > Import.

Any third-party TEAS decks dropped in nursing/ as .apkg are cleaned, converted
to the same note types and merged into the same tree (see sources.py);
--no-sources skips them. --dump DIR writes every final note as JSONL for review.

Stable IDs: the note types have fixed ids and every note keeps a stable GUID,
so re-importing a rebuilt deck updates existing notes (keeping review history)
instead of duplicating them.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import pkgutil
import re
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path

from anki.collection import Collection, DeckIdLimit, ExportAnkiPackageOptions
from anki.consts import MODEL_CLOZE

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import teas7  # noqa: E402
from sources import merge_sources  # noqa: E402

OUT = HERE / "dist" / "ATI_TEAS_7.apkg"
SECTION_DIR = HERE / "dist" / "sections"
ROOT_DECK = "ATI TEAS 7"

CSS = """
.card { font-family: "Segoe UI", Arial, sans-serif; font-size: 22px;
        line-height: 1.45; color: #1b1b1b; background: #fbf7ee;
        text-align: left; max-width: 760px; margin: 0 auto; padding: 8px 14px; }
.front, .q { font-weight: 600; }
.choices { margin-top: 14px; padding-left: 6px; }
.back, .ans { font-weight: 600; color: #0b6b3a; }
.prompt { font-size: 15px; font-weight: 600; color: #6b6b6b; text-transform: uppercase;
          letter-spacing: .04em; margin-bottom: 6px; }
.nightMode .prompt, .night_mode .prompt { color: #aaa; }
/* Dark mode: .nightMode = Anki desktop / AnkiMobile, .night_mode = AnkiDroid
   (and desktop 2.1.x); either may sit on the same element as .card. */
.nightMode.card, .nightMode .card, .night_mode.card, .night_mode .card {
        color: #eee; background: #1e1e1e; }
.nightMode .back, .nightMode .ans, .night_mode .back, .night_mode .ans { color: #6fdc9c; }
.extra { margin-top: 14px; font-size: 18px; color: #444;
         border-left: 4px solid #e8b400; padding-left: 10px; }
.nightMode .extra, .night_mode .extra { color: #bbb; }
.cloze { font-weight: 700; color: #0067c5; }
.nightMode .cloze, .night_mode .cloze { color: #5fb6ff; }
.nightMode hr#answer, .night_mode hr#answer { border-top-color: #eee; }
img { max-width: 100%; height: auto; }
hr#answer { border: 0; border-top: 2px solid #1b1b1b; margin: 14px 0; }
"""

EXTRA = '{{#Extra}}<div class="extra">{{Extra}}</div>{{/Extra}}'

# Fixed note-type ids (an arbitrary, unused timestamp range).
NOTE_TYPES = {
    "basic": dict(
        id=1734400000101, name="TEAS7 Basic", fields=["Front", "Back", "Extra"], cloze=False,
        templates=[("Card 1", '<div class="front">{{Front}}</div>',
                    '{{FrontSide}}<hr id="answer"><div class="back">{{Back}}</div>' + EXTRA)],
    ),
    "mcq": dict(
        id=1734400000102, name="TEAS7 Multiple Choice",
        fields=["Question", "A", "B", "C", "D", "Answer", "Explanation"], cloze=False,
        templates=[("Card 1",
                    '<div class="q">{{Question}}</div><div class="choices">'
                    "A. {{A}}<br>B. {{B}}<br>C. {{C}}<br>D. {{D}}</div>",
                    '{{FrontSide}}<hr id="answer"><div class="ans">Answer: {{Answer}}</div>'
                    '{{#Explanation}}<div class="extra">{{Explanation}}</div>{{/Explanation}}')],
    ),
    "cloze": dict(
        id=1734400000103, name="TEAS7 Cloze", fields=["Text", "Extra"], cloze=True,
        templates=[("Cloze", "{{cloze:Text}}", "{{cloze:Text}}" + EXTRA)],
    ),
    "basic_rev": dict(
        id=1734400000104, name="TEAS7 Basic (and reversed)", fields=["Front", "Back", "Extra"],
        cloze=False,
        templates=[("Card 1", '<div class="prompt">Define:</div><div class="front">{{Front}}</div>',
                    '{{FrontSide}}<hr id="answer"><div class="back">{{Back}}</div>' + EXTRA),
                   ("Card 2", '<div class="prompt">Which term matches this description?</div>'
                              '<div class="front">{{Back}}</div>',
                    '{{FrontSide}}<hr id="answer"><div class="back">{{Front}}</div>' + EXTRA)],
    ),
}

DESCRIPTION = (
    "Study cards for the ATI TEAS 7 nursing entrance exam, organized by the "
    "official content outline: Reading, Math, Science and English &amp; Language "
    "Usage. Science, and A&amp;P above all, has the most cards.<br><br>"
    "Cards tagged <i>TEAS7::source::...</i> come from community decks, cleaned "
    "and reviewed; untagged-source cards are original.<br><br>"
    "Not affiliated with or endorsed by ATI."
)


def section_tag(deck: str) -> str:
    parts = deck.split("::")[1:]
    parts = [re.sub(r"^\d+\s*", "", p) for p in parts]
    parts = [re.sub(r"[^A-Za-z0-9]+", "_", p.replace("&", "and")).strip("_") for p in parts]
    return "TEAS7::" + "::".join(parts)


def guid_for(key: str) -> str:
    return "t7" + hashlib.sha1(key.encode("utf-8")).hexdigest()[:14]


def load_modules():
    mods = []
    for info in sorted(pkgutil.iter_modules(teas7.__path__), key=lambda i: i.name):
        if info.name.startswith("_"):
            continue
        mod = importlib.import_module(f"teas7.{info.name}")
        if not mod.DECK.startswith(ROOT_DECK + "::"):
            raise SystemExit(f"{info.name}: DECK must start with '{ROOT_DECK}::'")
        mods.append(mod)
    return mods


def add_note_types(col: Collection) -> dict[str, int]:
    """Create the note types, then move each to its fixed id. The backend
    refuses a preset id on add, so remap the rows before any note exists."""
    mm = col.models
    for spec in NOTE_TYPES.values():
        m = mm.new(spec["name"])
        if spec["cloze"]:
            m["type"] = MODEL_CLOZE
        for f in spec["fields"]:
            mm.add_field(m, mm.new_field(f))
        for tname, q, a in spec["templates"]:
            t = mm.new_template(tname)
            t["qfmt"], t["afmt"] = q, a
            mm.add_template(m, t)
        m["css"] = CSS
        old = mm.add_dict(m).id
        for table, col_name in (("notetypes", "id"), ("fields", "ntid"), ("templates", "ntid")):
            col.db.execute(f"update {table} set {col_name}=? where {col_name}=?", spec["id"], old)
    return {k: v["id"] for k, v in NOTE_TYPES.items()}


def dump_notes(col: Collection, path: Path, guid_map: dict | None = None) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with path.open("w", encoding="utf-8") as fh:
        for nid in sorted(col.find_notes("")):
            note = col.get_note(nid)
            m = note.note_type()
            src = next((t.split("::")[-1] for t in note.tags if t.startswith("TEAS7::source::")), "original")
            # "guid" is the source GUID for community notes (what
            # source_fixes.json is keyed by); "ship_guid" is what Anki sees.
            rec = {"guid": (guid_map or {}).get(note.guid, note.guid), "ship_guid": note.guid,
                   "source": src, "type": m["name"],
                   "deck": col.decks.name(note.cards()[0].did).replace(ROOT_DECK + "::", ""),
                   "fields": dict(zip([f["name"] for f in m["flds"]], note.fields))}
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            n += 1
    return n


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--no-sources", action="store_true",
                    help="build only the original cards; skip nursing/*.apkg")
    ap.add_argument("--dump", type=Path, help="write all final notes to DIR/notes.jsonl")
    args = ap.parse_args()
    mods = load_modules()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    seen: dict[str, str] = {}
    per_deck: Counter = Counter()
    per_kind: Counter = Counter()
    merged, sec_report = None, []

    with tempfile.TemporaryDirectory() as tmp:
        path = str(Path(tmp) / "build.anki2")
        col = Collection(path)
        ids = add_note_types(col)
        col.close()                 # reopen so the model cache sees new ids
        col = Collection(path)
        try:
            root = col.decks.get(col.decks.id(ROOT_DECK))
            root["desc"] = DESCRIPTION
            col.decks.save(root)

            if not args.no_sources:
                merged = merge_sources(col, HERE, ids)

            for mod in mods:
                did = col.decks.id(mod.DECK)
                stag = section_tag(mod.DECK)
                for card in mod.CARDS:
                    g = guid_for(card.key)
                    if g in seen:
                        raise SystemExit(f"duplicate card in {mod.__name__} "
                                         f"(also in {seen[g]}): {card.key[:80]!r}")
                    seen[g] = mod.__name__
                    note = col.new_note(col.models.get(ids[card.kind]))
                    for k, v in card.fields.items():
                        note[k] = v
                    note.guid = g
                    note.tags = ["TEAS7", stag, *card.tags]
                    col.add_note(note, did)
                    per_deck[mod.DECK] += 1
                    per_kind[card.kind] += 1

            msg, ok = col.fix_integrity()
            if not ok:
                raise SystemExit(f"integrity check failed: {msg}")
            n_cards, n_notes = col.card_count(), col.note_count()
            if args.dump:
                print(f"dumped {dump_notes(col, args.dump / 'notes.jsonl', merged and merged.get("guid_map"))} notes to {args.dump}")

            opts = ExportAnkiPackageOptions(with_scheduling=False, with_deck_configs=False,
                                            with_media=True, legacy=True)
            col.export_anki_package(out_path=str(OUT), options=opts, limit=None)

            # One package per exam section (its categories come along as
            # subdecks). Same GUIDs as the master deck, so importing both
            # never duplicates.
            shutil.rmtree(HERE / "dist" / "categories", ignore_errors=True)
            shutil.rmtree(SECTION_DIR, ignore_errors=True)
            SECTION_DIR.mkdir(parents=True)
            for d in sorted(col.decks.all_names_and_ids(), key=lambda d: d.name):
                parts = d.name.split("::")
                if len(parts) != 2 or parts[0] != ROOT_DECK or not re.match(r"^[1-9] ", parts[1]):
                    continue
                label = re.sub(r"^\d+\s*", "", parts[1]).replace("&", "and")
                fname = f"TEAS 7 - {label}.apkg"
                n = len(col.find_notes(f'"deck:{d.name}"'))
                col.export_anki_package(out_path=str(SECTION_DIR / fname), options=opts,
                                        limit=DeckIdLimit(deck_id=d.id))
                sec_report.append((n, fname))
        finally:
            col.close()

    print("Original cards:")
    for deck, n in sorted(per_deck.items()):
        print(f"  {n:5d} notes  {deck}")
    print(f"  {sum(per_deck.values()):5d} notes total "
          f"({', '.join(f'{v} {k}' for k, v in per_kind.items())})")
    if merged:
        print("Merged from", ", ".join(merged["sources"]) or "(no source decks found)")
        for k, v in sorted(merged["stats"].items()):
            print(f"  {v:5d}  {k}")
        for deck, n in sorted(merged["per_target"].items()):
            print(f"  {n:5d} notes  {deck}")
    print(f"Package: {n_notes} notes -> {n_cards} cards")
    print(f"wrote {OUT}")
    print(f"Section decks in {SECTION_DIR}:")
    for n, fname in sec_report:
        print(f"  {n:5d} notes  {fname}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
