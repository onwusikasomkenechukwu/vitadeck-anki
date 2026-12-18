from ._cards import B, C, M

DECK = "ATI TEAS 7::4 English & Language Usage::Vocabulary Acquisition"

CARDS = [
    # ---------------- Writing process (E.3.1) ----------------
    B("What are the stages of the writing process, in order?",
      "<b>Prewriting</b> (brainstorm, outline) → <b>drafting</b> → <b>revising</b> (content, organization, clarity) → <b>editing/proofreading</b> (grammar, spelling, punctuation) → <b>publishing</b>.",
      "Revising = big-picture changes; editing = sentence-level fixes.", "writing"),
    M("A student rearranges paragraphs and adds evidence to support the thesis. Which stage is this?", ["Prewriting", "Drafting", "Revising", "Editing"], 2, tags="writing"),
    B("What is a thesis statement?", "One or two sentences, usually at the end of the introduction, stating the main claim or argument of the whole essay.", tags="writing"),
    B("When must you cite a source, and what is plagiarism?", "Credit any idea, quote or data that isn't your own (APA style is common in nursing). Presenting someone else's work as yours — even paraphrased without credit — is <b>plagiarism</b>.",
      tags="writing"),
    B("What is the difference between quoting, paraphrasing, and summarizing?", "<b>Quote</b>: exact words in quotation marks.<br><b>Paraphrase</b>: a passage restated in your own words (about the same length).<br><b>Summary</b>: only the main points, much shorter. All three need a citation.",
      tags="writing"),

    # ---------------- Word parts (E.3.2) ----------------
    B("What is the difference between a root, a prefix, and a suffix?", "<b>Root</b>: core meaning of a word.<br><b>Prefix</b>: added to the beginning, changes meaning (un-, pre-).<br><b>Suffix</b>: added to the end, often changes part of speech (-ness, -ly).",
      tags="wordparts"),
    C("Number prefixes: {{c1::uni-/mono-}} = one; {{c2::bi-/di-}} = two; {{c3::tri-}} = three; {{c4::poly-/multi-}} = many; {{c5::semi-/hemi-}} = half.", tags="wordparts prefixes"),
    C("Prefixes: {{c1::hyper-}} = over/excessive; {{c2::hypo-}} = under/below normal.", "Hyperglycemia = high blood sugar; hypoglycemia = low.", "wordparts prefixes"),
    C("Prefixes: {{c1::brady-}} = slow; {{c2::tachy-}} = fast.", "Bradycardia, tachycardia.", "wordparts prefixes"),
    C("Prefixes: {{c1::inter-}} = between; {{c2::intra-}} = within.", "Intercostal (between ribs); intravenous (within a vein).", "wordparts prefixes"),
    C("Prefixes: {{c1::pre-/ante-}} = before; {{c2::post-}} = after.", tags="wordparts prefixes"),
    C("Prefixes: {{c1::endo-}} = inside; {{c2::exo-/ecto-}} = outside; {{c3::peri-}} = around; {{c4::sub-}} = under.", tags="wordparts prefixes"),
    C("Prefixes: {{c1::a-/an-}} = without; {{c2::dys-}} = difficult/painful/abnormal; {{c3::mal-}} = bad.", "Apnea (no breathing), dysphagia (difficulty swallowing), malnutrition.", "wordparts prefixes"),
    C("Prefixes: {{c1::anti-/contra-}} = against; {{c2::pro-}} = for/forward; {{c3::trans-}} = across.", tags="wordparts prefixes"),
    C("Prefixes: {{c1::macro-}} = large; {{c2::micro-}} = small; {{c3::neo-}} = new; {{c4::pseudo-}} = false.", tags="wordparts prefixes"),
    C("Medical roots: {{c1::cardi/o}} = heart; {{c2::hepat/o}} = liver; {{c3::nephr/o, ren/o}} = kidney; {{c4::pulmon/o, pneum/o}} = lung.", tags="wordparts roots"),
    C("Medical roots: {{c1::gastr/o}} = stomach; {{c2::derm/o, dermat/o}} = skin; {{c3::oste/o}} = bone; {{c4::my/o}} = muscle; {{c5::neur/o}} = nerve.", tags="wordparts roots"),
    C("Medical roots: {{c1::hem/o, hemat/o}} = blood; {{c2::angi/o, vas/o}} = vessel; {{c3::cyt/o}} = cell; {{c4::arthr/o}} = joint; {{c5::encephal/o}} = brain.", tags="wordparts roots"),
    C("Roots: {{c1::bio}} = life; {{c2::chron}} = time; {{c3::path}} = disease/feeling; {{c4::therm}} = heat; {{c5::scrib/script}} = write.", tags="wordparts roots"),
    C("Medical suffixes: {{c1::-itis}} = inflammation; {{c2::-ectomy}} = surgical removal; {{c3::-otomy}} = cutting into; {{c4::-ostomy}} = creating an opening.", tags="wordparts suffixes"),
    C("Medical suffixes: {{c1::-algia}} = pain; {{c2::-emia}} = blood condition; {{c3::-ology}} = study of; {{c4::-megaly}} = enlargement.", tags="wordparts suffixes"),
    C("Medical suffixes: {{c1::-scopy}} = visual examination; {{c2::-plasty}} = surgical repair; {{c3::-penia}} = deficiency; {{c4::-osis}} = abnormal condition.", tags="wordparts suffixes"),
    M("Using word parts, 'nephrectomy' means:", ["Inflammation of the kidney", "Surgical removal of a kidney", "Study of the nerves", "Repair of a kidney"], 1, tags="wordparts"),
    M("'Hepatomegaly' most likely means:", ["Liver pain", "Enlarged liver", "Liver inflammation", "Removal of the liver"], 1, tags="wordparts"),
    M("'Bradypnea' most likely means:", ["Fast breathing", "No breathing", "Slow breathing", "Painful breathing"], 2, "brady- (slow) + -pnea (breathing).", "wordparts"),
    M("The prefix in 'misdiagnose' means:", ["again", "wrongly", "before", "after"], 1, tags="wordparts"),
    B("What are four common types of context clues?",
      "<b>Definition</b> (the word is explained right there), <b>synonym/restatement</b> ('or', 'that is'), <b>antonym/contrast</b> ('but', 'unlike'), <b>example</b> ('such as').",
      tags="context"),
    M("'The patient was lethargic; unlike yesterday, she could barely keep her eyes open.' Lethargic means:", ["Agitated", "Sluggish and drowsy", "Confused", "Talkative"], 1, tags="context"),
    M("'The wound was superficial, affecting only the top layer of skin.' Superficial means:", ["Deep", "Infected", "Shallow", "Painful"], 2, tags="context"),
    M("'The nurse's terse reply — just two words — suggested she was busy.' Terse means:", ["Brief", "Rude", "Confused", "Detailed"], 0, tags="context"),
    B("What is the difference between a synonym, an antonym, a homophone, and a homograph?",
      "<b>Synonym</b>: same meaning (big/large).<br><b>Antonym</b>: opposite (hot/cold).<br><b>Homophone</b>: sound alike, different spelling/meaning (to/too/two).<br><b>Homograph</b>: spelled alike, different meaning, sometimes different sound (lead the team / lead pipe).",
      tags="context"),
]
