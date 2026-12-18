"""Merge third-party TEAS decks (nursing/*.apkg) into the build collection.

The source decks are not committed (.apkg is gitignored). This module:
  1. imports each source deck,
  2. cleans its HTML and converts every text note into the build's own note
     types (TEAS7 Basic / Basic + Reverse / Multiple Choice / Cloze), so all
     cards look and behave the same; image-occlusion notes keep their type,
  3. applies fixes: FIXES below (lost symbols in the 300-card deck) and the
     reviewed corrections in source_fixes.json (keyed by note GUID),
  4. drops duplicates and unusable cards,
  5. files every card under the TEAS 7 section tree.
Every imported note is tagged TEAS7::source::<deck> so a single source can be
filtered or suspended in Anki. GUIDs are kept, so re-imports update in place.

Routing, in priority order:
  1. the source's own topic tags (Science::Anatomy::..., ...::Genetics, ...)
  2. the source deck name (English, prefix/suffix, ...)
  3. for the mixed "300 Flashcards" deck, its fixed section order
  4. a keyword classifier for untagged science (default: A&P)
"""
from __future__ import annotations

import hashlib
import html
import json
import re
from collections import Counter
from pathlib import Path

from anki.collection import (Collection, ImportAnkiPackageOptions,
                             ImportAnkiPackageRequest)

R = "ATI TEAS 7::"
READ_CRAFT = R + "1 Reading::Craft & Structure"
MATH_ALG = R + "2 Math::Numbers & Algebra"
MATH_MEAS = R + "2 Math::Measurement & Data"
SCI_AP = R + "3 Science::Anatomy & Physiology"
SCI_BIO = R + "3 Science::Biology"
SCI_CHEM = R + "3 Science::Chemistry"
SCI_REAS = R + "3 Science::Scientific Reasoning"
ENG_CONV = R + "4 English & Language Usage::Conventions of Standard English"
ENG_KOL = R + "4 English & Language Usage::Knowledge of Language"
ENG_VOCAB = R + "4 English & Language Usage::Vocabulary Acquisition"

SOURCE_NAMES = {
    "300_Flashcards_for_ATI_TEAS_7_Exam": "300_Flashcards",
    "Compiled_TEAS_Decks": "Compiled_TEAS",
    "KPs_Anatomy__Physiology_for_TEAS_flashcards": "KPs_AP",
    "ATI_TEAS_English": "ATI_TEAS_English",
}
# Imported earlier = wins on duplicates; the small curated decks go first.
IMPORT_ORDER = ["KPs_Anatomy__Physiology_for_TEAS_flashcards",
                "ATI_TEAS_English",
                "300_Flashcards_for_ATI_TEAS_7_Exam", "Compiled_TEAS_Decks"]
FIXES_FILE = Path(__file__).resolve().parent / "source_fixes.json"

# ---- fixes for the 300-card deck, whose ×, ÷, π, ², ³ and apostrophes were
# lost upstream. Keyed by the plain-text original first field.
FIXES: dict[str, dict[str, str]] = {
    "The value of the expression 7 9 is ___.": {"Front": "The value of the expression 7 × 9 is ___."},
    "The value of 3 (4 + 2) is ___.": {"Front": "The value of 3 × (4 + 2) is ___."},
    "What is the value of (7 + 3) 5?": {"Front": "What is the value of (7 + 3) × 5?"},
    "What is the value of 8 4 + 3?": {"Front": "What is the value of 8 ÷ 4 + 3?"},
    "What is 2.5 4?": {"Front": "What is 2.5 × 4?"},
    "What is the value of 15 3 2?": {"Front": "What is the value of 15 ÷ 3 × 2?"},
    "What is the area of a triangle with a base of 10 cm and a height of 5 cm?": {"Back": "25 cm²"},
    "What is the volume of a cube with side length 3 cm?": {"Back": "27 cm³"},
    "What is the surface area of a cube with side length 4 cm?": {"Back": "96 cm²"},
    "What is the area of a parallelogram with base 8 cm and height 5 cm?": {"Back": "40 cm²"},
    "What is the formula for the area of a rectangle?": {"Back": "Area = length × width"},
    "What is the formula for the volume of a cylinder?": {"Back": "Volume = πr²h"},
    "The radius of a circle is 7 cm. What is its circumference?": {"Back": "14π cm (≈ 43.98 cm)"},
    "What is the area of a circle with radius 6 cm?": {"Back": "36π cm² (≈ 113.1 cm²)"},
    "What is the area of a circle with diameter 10 cm?": {"Back": "25π cm² (≈ 78.54 cm²)"},
    "_____ going to the movies tonight.": {"Back": "We're"},
    "I _____ go to the store, but I don t have enough money.": {
        "Front": "I _____ go to the store, but I don't have enough money."},
    "Equation for cellular respiration": {
        "Back": "C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O + ATP (energy)"},
}

# ---- keyword classifier for untagged science --------------------------------
_KW = {
    SCI_BIO: r"""\b(dna|rna|mrna|trna|mitosis|mitotic|meiosis|chromosom\w*|chromatid\w*|allele\w*|genes?\b|genetic\w*|genotype|
        phenotype|genome|heredit\w*|nucleotide\w*|codons?|anticodon|transcription|translation|organelle\w*|mitochondri\w*|
        ribosom\w*|golgi|lysosom\w*|endoplasmic|cytoplasm|cytoskeleton|centriole\w*|vacuole\w*|cell wall|nucleolus|
        prokaryot\w*|eukaryot\w*|plasma membrane|cell membrane|phospholipid\w*|osmosis|diffusion|active transport|
        endocytosis|exocytosis|photosynth\w*|chloroplast\w*|chlorophyll|cellular respiration|glycolysis|krebs|citric acid cycle|
        electron transport chain|atp|enzym\w*|substrate|protein synthesis|carbohydrate\w*|lipid\w*|macromolecule\w*|
        amino acids?|monosaccharide\w*|polysaccharide\w*|nucleic acids?|punnett|dominant|recessive|heterozygous|homozygous|
        mendel\w*|taxonom\w*|species|kingdom|phylum|bacteri\w*|virus\w*|ecosystem\w*|biodiversity|tropism|transpiration|
        purines?|pyrimidines?|interphase|prophase|metaphase|anaphase|telophase|cytokinesis|gametes?|haploid|diploid|
        crossing over|mutation\w*|evolution\w*|natural selection|fermentation|telomere\w*|chromatin|replication fork|
        origin of replication|dna polymerase|helicase|okazaki|lytic|lysogenic|density-dependent|cell cycle|turgid)\b""",
    SCI_CHEM: r"""\b(atoms?|atomic|protons?|neutrons?|electrons?|isotope\w*|ions?|ionic|cations?|anions?|covalent|
        periodic table|elements?|compounds?|molar\w*|moles?|solutes?|solvents?|solutions?|ph|alkaline|
        (?<!amino )(?<!nucleic )(?<!fatty )(?<!lactic )(?<!citric )(?<!hydrochloric )acids?|bases?\b(?! pair)|buffer\w*|
        chemical reactions?|reactants?|products?|catalysts?|endothermic|exothermic|oxidation|reduction|redox|gas law|
        boyle|charles|states? of matter|melting|boiling|freezing point|evaporat\w*|condensation|sublimation|density|mixtures?|
        homogeneous|heterogeneous|physical change|chemical change|valence|noble gas\w*|metals?|nonmetals?|electronegativ\w*|
        hydrogen bonds?|polar|nonpolar|kinetic|thermal energy|concentration|dissociat\w*)\b""",
    SCI_REAS: r"""\b(hypothes\w*|variables?|control group|controlled experiment|experiment\w*|independent variable|
        dependent variable|scientific method|metric|si units?|measur\w*|graduated cylinder|pipette|beaker|triple beam|
        balance|thermometer|inductive|deductive|accuracy|accurate|precision|precise|data|theory|scientific law|
        conversion|conclusion|observation\w*|peer review|meniscus|burette)\b""",
    SCI_AP: r"""\b(heart|cardiac|blood|arter\w*|veins?|venous|ventric\w*|atri(um|a)|kidney\w*|renal|nephron\w*|urin\w*|
        muscle\w*|muscular|bones?|skelet\w*|joints?|cartilage|nerves?|neur\w*|brain|spinal|cerebr\w*|hormone\w*|gland\w*|
        endocrine|skin|epiderm\w*|derm\w*|lungs?|alveol\w*|respirat\w*|trachea|bronch\w*|digest\w*|stomach|intestin\w*|
        liver|pancrea\w*|esophag\w*|organs?|tissues?|lymph\w*|immun\w*|antibod\w*|antigen\w*|leukocyte\w*|erythrocyte\w*|
        platelet\w*|uter\w*|ovar\w*|testes|testis|sperm\w*|menstru\w*|pituitary|thyroid|adrenal|anatom\w*|physiolog\w*|
        cavity|abdominal|thoracic|anterior|posterior|superior|inferior|medial|lateral|proximal|distal|sagittal|homeostasis|
        axons?|myelin|synap\w*|ranvier|action potential|henle|vill(us|i)|capillar\w*|intestinal|appendix|feces|colon|
        glomerul\w*|bowman|neurotransmitter\w*|follicle\w*|endothel\w*)\b""",
}
_KW_RE = {k: re.compile(v, re.I | re.X) for k, v in _KW.items()}


def classify_science(text: str) -> str:
    scores = {k: len(r.findall(text)) for k, r in _KW_RE.items()}
    best = max(scores.values())
    if best == 0 or scores[SCI_AP] == best:
        return SCI_AP
    return next(k for k in (SCI_BIO, SCI_CHEM, SCI_REAS) if scores[k] == best)


_MEAS_RE = re.compile(r"\b(area|perimeter|volume|circumference|radius|diameter|angles?|triangle|"
                      r"rectangle|square with|cube|circle|hexagon|quadrilateral|parallelogram|mean|median|"
                      r"mode|range|probability|data|statistics|measurement|quadrant|units?)\b", re.I)
_KOL_RE = re.compile(r"\b(informal|colloquial\w*|idiom|formal|active voice|passive voice|syntax|"
                     r"ellipsis|figurative)\b", re.I)
_VOCAB_RE = re.compile(r"\b(homophone|homograph|homonym|antonym|synonym|context clues|prefix|suffix|root word)\b", re.I)

_TAG_ROUTES = [
    ("Science::Anatomy", SCI_AP),
    ("GeneralAnatomy", SCI_AP),
    ("Science::Life_And_Physical_Science::Cell", SCI_BIO),
    ("Science::Life_And_Physical_Science::Genetics", SCI_BIO),
    ("Science::Life_And_Physical_Science::Macromolecules", SCI_BIO),
    ("Science::Life_And_Physical_Science::Reproduction", SCI_BIO),
    ("Science::Life_And_Physical_Science", SCI_CHEM),  # Atoms, Chemistry, pH, ...
    ("Science::Scientific_Reasoning", SCI_REAS),
]


# ---- HTML cleaning -----------------------------------------------------------
_KEEP = {"b", "i", "u", "br", "img", "sub", "sup"}


def plain(s: str) -> str:
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s).replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip()


def clean_html(s: str) -> str:
    """Reduce source HTML to <b>/<i>/<u>/<br>/<img>/<sub>/<sup>, turn lists and
    blocks into line breaks, decode harmless entities, tidy whitespace."""
    s = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", "", s, flags=re.S | re.I)
    s = s.replace("​", "").replace("﻿", "")
    s = re.sub(r"&nbsp;|\xa0", " ", s)
    for ent, ch in (("&#x27;", "'"), ("&#39;", "'"), ("&quot;", '"'), ("&rsquo;", "’"),
                    ("&lsquo;", "‘"), ("&ldquo;", "“"), ("&rdquo;", "”"), ("&ndash;", "–"),
                    ("&mdash;", "—"), ("&times;", "×"), ("&divide;", "÷")):
        s = s.replace(ent, ch)
    s = re.sub(r"<\s*li[^>]*>", "• ", s, flags=re.I)
    s = re.sub(r"<\s*/\s*(li|div|p|h\d|ul|ol|tr)\s*>", "<br>", s, flags=re.I)
    s = re.sub(r"<\s*h\d[^>]*>", "<b>", s, flags=re.I)

    def tag(m: re.Match) -> str:
        closing, name, attrs = m.group(1), m.group(2).lower(), m.group(3) or ""
        name = {"strong": "b", "em": "i"}.get(name, name)
        if name not in _KEEP:
            return ""
        if name == "img":
            src = re.search(r'src\s*=\s*"([^"]+)"', attrs) or re.search(r"src\s*=\s*'([^']+)'", attrs)
            return f'<img src="{src.group(1)}">' if src else ""
        if name == "br":
            return "<br>"
        return f"</{name}>" if closing else f"<{name}>"

    s = re.sub(r"<\s*(/?)\s*([a-zA-Z0-9]+)([^>]*)>", tag, s)
    if s.count("<b>") > s.count("</b>"):          # balance bold opened by <h3>
        s += "</b>" * (s.count("<b>") - s.count("</b>"))
    s = re.sub(r"[ \t\r\n]+", " ", s)
    s = re.sub(r"\s*<br>\s*", "<br>", s)
    s = re.sub(r"<(b|i|u)>(\s|<br>)*</\1>", "", s)        # empty formatting
    s = re.sub(r"(<br>){3,}", "<br><br>", s)
    s = re.sub(r"^(<br>|\s)+|(<br>|\s)+$", "", s)
    s = re.sub(r"(?<=\w|>|\)) +([,.;:?!])(?=\s|$|<)", r"\1", s)  # 'word .' -> 'word.'
    s = re.sub(r"(</[biu]>) +([,.;:?!])", r"\1\2", s)
    s = re.sub(r"\{\{c(\d+)::\s*(.*?)\s*(::[^}]*)?\}\}",            # '{{c1:: x }}' -> '{{c1::x}}'
               lambda m: "{{c%s::%s%s}}" % (m.group(1), m.group(2), m.group(3) or ""), s)
    return s.strip()


_DEL_RE = re.compile(r"\{\{c(\d+)::")


def split_cloze(text: str) -> tuple[str, bool]:
    """A long note hiding 4+ answers under one number is an all-or-nothing
    recall wall; give each deletion its own card (c1, c2, ...). Short grouped
    lists ('heart, blood, vessels') stay together."""
    nums = _DEL_RE.findall(text)
    if len(nums) < 4 or len(set(nums)) != 1 or len(plain(text)) <= 250:
        return text, False
    counter = iter(range(1, len(nums) + 1))
    return _DEL_RE.sub(lambda m: "{{c%d::" % next(counter), text), True


def ship_guid(source_guid: str) -> str:
    """GUID for a source note as we ship it. Our notes use different note types
    (and edited text), so reusing the source GUID makes Anki skip them as
    'conflicting' for anyone who already has that community deck. A derived,
    stable GUID imports alongside it and still updates in place on rebuilds.
    source_fixes.json stays keyed by the source GUID."""
    return "t7s" + hashlib.sha1(("teas7:" + source_guid).encode("utf-8")).hexdigest()[:13]


def tidy_tags(s: str) -> str:
    """Drop unmatched closing </b>/</i>/</u> (left when a bold question stem
    is split from its choices) and unclosed openers. Runs after review fixes so
    reviewed find-strings still match."""
    for t in ("b", "i", "u"):
        depth, out = 0, []
        for part in re.split(f"(</?{t}>)", s):
            if part == f"<{t}>":
                depth += 1
            elif part == f"</{t}>":
                if depth == 0:
                    continue
                depth -= 1
            out.append(part)
        s = "".join(out) + f"</{t}>" * depth
    return re.sub(r"<(b|i|u)>(\s|<br>)*</\1>", "", s)


# ---- multiple-choice detection -------------------------------------------------
_CHOICE_RE = re.compile(r"^(?:<[bi]>)?\s*\(?([A-Da-d])\s*[\.\):]\s*(.+?)(?:</[bi]>)?$")


def parse_mcq(front: str, back: str):
    """Return (question, [4 choices], letter, explanation) or None."""
    bt = plain(back)
    m = re.match(r"^\(?([A-D])\b[\.\):]?\s*(.*)$", bt)
    if not m:
        return None
    letter, rest = m.group(1), m.group(2).strip()
    lines = [re.sub(r"^•\s*", "", l).strip() for l in clean_html(front).split("<br>")]
    lines = [l for l in lines if plain(l)]
    labeled = [(i, mm) for i, mm in ((i, _CHOICE_RE.match(l)) for i, l in enumerate(lines)) if mm]
    if len(labeled) == 4 and [mm.group(1).upper() for _, mm in labeled] == list("ABCD"):
        q_lines = lines[:labeled[0][0]]
        choices = [mm.group(2).strip() for _, mm in labeled]
    elif not labeled and len(lines) >= 5:
        q_lines, choices = lines[:-4], lines[-4:]
    else:
        return None
    q = "<br>".join(q_lines)
    q = re.sub(r"^(<b>)?\s*(question\s*:?\s*)?(</b>)?\s*", "", q, flags=re.I)
    q = re.sub(r"^(<b>)?\s*\d+[\.\)]\s*", lambda mm: mm.group(1) or "", q)
    if q.startswith("<b>") and q.endswith("</b>") and q.count("<b>") == 1:
        q = q[3:-4]
    if not plain(q) or len(set(map(plain, choices))) != 4:
        return None
    expl = rest
    ch_plain = plain(choices["ABCD".index(letter)])
    if expl and plain(expl).lower().startswith(ch_plain.lower()[:25]):
        expl = plain(expl)[len(ch_plain):].lstrip(" .-–—:")
    return q, choices, letter, expl


# ---- routing -------------------------------------------------------------------
def _route_300(index: int, front: str) -> str:
    """The 300-card deck is ordered Reading, Math, Science, English."""
    if index < 63:
        return READ_CRAFT
    if index < 130:
        return MATH_MEAS if _MEAS_RE.search(front) else MATH_ALG
    if index < 232:
        return classify_science(front)
    if _VOCAB_RE.search(front):
        return ENG_VOCAB
    return ENG_KOL if _KOL_RE.search(front) else ENG_CONV


def route(src_deck: str, tags: list[str], text: str) -> str:
    for t in tags:
        for prefix, deck in _TAG_ROUTES:
            if t.startswith(prefix):
                return deck
    leaf = src_deck.split("::")[-1]
    if leaf == "English prefix, suffix":
        return ENG_VOCAB
    if "english" in leaf.lower():
        if _VOCAB_RE.search(text):
            return ENG_VOCAB
        return ENG_KOL if _KOL_RE.search(text) else ENG_CONV
    return classify_science(text)


def find_sources(folder: Path) -> list[Path]:
    found = {p.stem: p for p in folder.glob("*.apkg")}
    ordered = [found.pop(s) for s in IMPORT_ORDER if s in found]
    return ordered + sorted(found.values())


# ---- conversion ------------------------------------------------------------------
def convert(note) -> tuple[str, dict[str, str]] | None:
    """Map a source note to (kind, fields) in the build's note types.
    Returns None for image-occlusion notes, which keep their own type."""
    m = note.note_type()
    vals = dict(zip([f["name"] for f in m["flds"]], note.fields))
    if "Occlusion" in m["name"]:
        return None
    if m["type"] == 1:  # cloze
        text, _ = split_cloze(clean_html(vals.get("Text", note.fields[0])))
        return "cloze", {"Text": text,
                         "Extra": clean_html(vals.get("Back Extra", vals.get("Extra", "")))}
    front = vals.get("Front", note.fields[0])
    back = vals.get("Back", note.fields[1] if len(note.fields) > 1 else "")
    mcq = parse_mcq(front, back)
    if mcq:
        q, choices, letter, expl = mcq
        return "mcq", {"Question": q, "A": choices[0], "B": choices[1], "C": choices[2],
                       "D": choices[3], "Answer": f"{letter}. {choices['ABCD'.index(letter)]}",
                       "Explanation": expl}
    rev = m["name"].startswith("Basic (and reversed") or vals.get("Add Reverse", "").strip()
    return ("basic_rev" if rev else "basic"), {
        "Front": clean_html(front), "Back": clean_html(back), "Extra": ""}


def _dedupe_key(kind: str, f: dict[str, str]) -> str:
    vals = list(f.values())[: 5 if kind == "mcq" else 2]
    return ("mcq" if kind == "mcq" else "x") + "|" + "|".join(
        re.sub(r"[^a-z0-9]+", " ", plain(v).lower()).strip() for v in vals)


def _usable(kind: str, f: dict[str, str]) -> bool:
    if kind == "cloze":
        return bool(re.search(r"\{\{c\d+::", f["Text"]))
    if kind in ("basic", "basic_rev"):
        has = lambda s: bool(plain(s)) or "<img" in s
        return has(f["Front"]) and has(f["Back"])
    return True


def apply_review_fixes(kind: str, f: dict[str, str], fixes: list[dict], guid: str):
    """Apply reviewed corrections. Each fix is {field, find, replace},
    {answer: 'C'} (MCQ key), {deck: name} (re-file), {to_basic: true} (drop the
    reverse card) or {delete: reason}. Raises if a find string no
    longer matches, so a stale fix can't silently do nothing."""
    n = 0
    for fx in fixes:
        if "delete" in fx:
            return None, n + 1
        if "deck" in fx or "to_basic" in fx:   # handled by the caller
            n += 1
            continue
        if "answer" in fx:
            L = fx["answer"].strip().upper()
            if kind != "mcq" or L not in ("A", "B", "C", "D"):
                raise SystemExit(f"bad answer fix for {guid}: {fx}")
            f["Answer"] = f"{L}. {f[L]}"
        else:
            fld = fx["field"]
            if fld not in f:
                raise SystemExit(f"fix for {guid} names unknown field {fld!r} (has {list(f)})")
            if not fx.get("find"):
                f[fld] = fx["replace"]
            elif fx["find"] not in f[fld]:
                raise SystemExit(f"stale fix for {guid}.{fld}: {fx['find'][:60]!r} not found")
            else:
                f[fld] = f[fld].replace(fx["find"], fx["replace"], 1)
        n += 1
    if kind == "mcq":                     # keep Answer text in step with choices
        L = f["Answer"][:1]
        f["Answer"] = f"{L}. {f[L]}"
    return f, n


def merge_sources(col: Collection, folder: Path, ntids: dict[str, int]) -> dict:
    stats: Counter = Counter()
    per_target: Counter = Counter()
    seen_keys: set[str] = set()
    review = json.loads(FIXES_FILE.read_text(encoding="utf-8")) if FIXES_FILE.exists() else {}
    used_review: set[str] = set()
    sources = find_sources(folder)
    own = set(ntids.values())
    processed: set[str] = set()
    guid_map: dict[str, str] = {}          # shipped GUID -> source GUID

    for apkg in sources:
        before = set(col.find_notes(""))
        col.import_anki_package(ImportAnkiPackageRequest(
            package_path=str(apkg),
            options=ImportAnkiPackageOptions(with_scheduling=False, with_deck_configs=False)))
        new_nids = sorted(set(col.find_notes("")) - before)
        name = SOURCE_NAMES.get(apkg.stem, re.sub(r"\W+", "_", apkg.stem))
        stats[f"imported:{name}"] = len(new_nids)
        # A note an earlier source already handled (e.g. the 300-card deck
        # bundled again inside Compiled) comes back only if it was dropped
        # there; keep it dropped.
        again = [n for n in new_nids if col.get_note(n).guid in processed]
        if again:
            col.remove_notes(again)
            stats["dropped:already_processed"] += len(again)
            new_nids = [n for n in new_nids if n not in set(again)]
        processed.update(col.get_note(n).guid for n in new_nids)

        idx_300 = {nid: i for i, nid in enumerate(
            nid for nid in new_nids
            if col.decks.name(col.get_note(nid).cards()[0].did) == "ATI TEAS Exam")}
        if idx_300 and len(idx_300) not in (316,) and name == "300_Flashcards":
            raise SystemExit(f"300-card deck has {len(idx_300)} notes; "
                             "section ranges in _route_300 need review")

        to_add, to_remove = [], []
        for nid in new_nids:
            note = col.get_note(nid)
            if note.mid in own:
                continue
            src_deck = col.decks.name(note.cards()[0].did)
            orig_front = plain(note.fields[0])
            text = " ".join(plain(v) for v in note.values())
            target = (_route_300(idx_300[nid], orig_front) if nid in idx_300
                      else route(src_deck, note.tags, text))
            tags = [*note.tags, "TEAS7", f"TEAS7::source::{name}"]

            conv = convert(note)
            if conv is None:                       # image occlusion: keep as is
                if note.guid in review and any("delete" in fx for fx in review[note.guid]):
                    used_review.add(note.guid)
                    to_remove.append(nid); stats["dropped:review"] += 1
                    continue
                did = col.decks.id(target)
                for c in note.cards():
                    c.did = did
                    col.update_card(c)
                note.tags = tags
                guid_map[ship_guid(note.guid)] = note.guid
                note.guid = ship_guid(note.guid)
                col.update_note(note)
                per_target[target] += 1
                stats["kept:image_occlusion"] += 1
                continue
            kind, f = conv
            for fld, val in FIXES.get(orig_front, {}).items():
                if fld in f:
                    f[fld] = val
                    stats["fixed:lost_symbols"] += 1
            if note.guid in review:
                used_review.add(note.guid)
                for fx in review[note.guid]:
                    if "deck" in fx:
                        target = fx["deck"]
                    if fx.get("to_basic") and kind == "basic_rev":
                        kind = "basic"        # a question, not a term: no reverse card
                f, n = apply_review_fixes(kind, f, review[note.guid], note.guid)
                stats["fixed:review"] += n
                if f is None:
                    to_remove.append(nid); stats["dropped:review"] += 1
                    continue
            f = {k: tidy_tags(v) for k, v in f.items()}
            if not _usable(kind, f):
                to_remove.append(nid); stats["dropped:unusable"] += 1
                continue
            key = _dedupe_key(kind, f)
            if key in seen_keys:
                to_remove.append(nid); stats["dropped:duplicate"] += 1
                continue
            seen_keys.add(key)
            to_remove.append(nid)
            to_add.append((note.guid, kind, f, tags, target))
            stats[f"converted:{kind}"] += 1

        col.remove_notes(to_remove)
        for guid, kind, f, tags, target in to_add:
            new = col.new_note(col.models.get(ntids[kind]))
            for k, v in f.items():
                new[k] = v
            new.guid = ship_guid(guid)
            guid_map[new.guid] = guid
            new.tags = tags
            col.add_note(new, col.decks.id(target))
            per_target[target] += 1

    stale = set(review) - used_review
    if stale:
        raise SystemExit(f"{len(stale)} entries in {FIXES_FILE.name} match no "
                         f"source note, e.g. {sorted(stale)[:3]}")

    # Remove emptied source decks and now-unused source note types.
    for d in sorted(col.decks.all_names_and_ids(), key=lambda d: d.name.count("::"), reverse=True):
        if d.name.startswith(R) or d.name == "ATI TEAS 7" or d.id == 1:
            continue
        if not col.decks.card_count(d.id, include_subdecks=True):
            col.decks.remove([d.id])
    for m in col.models.all_names_and_ids():
        if m.id not in own and not col.models.use_count(col.models.get(m.id)):
            col.models.remove(m.id)
    leftovers = [d.name for d in col.decks.all_names_and_ids()
                 if not (d.name.startswith(R) or d.name in ("ATI TEAS 7", "Default"))]
    if leftovers:
        raise SystemExit(f"cards left outside the TEAS tree in: {leftovers}")
    left = [g for g in col.db.list("select guid from notes") if g in processed]
    if left:
        raise SystemExit(f"{len(left)} notes still carry a source GUID, e.g. {left[:3]}")
    return {"stats": stats, "per_target": per_target, "sources": [p.name for p in sources],
            "guid_map": guid_map}
