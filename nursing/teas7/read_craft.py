from ._cards import B, C, M

DECK = "ATI TEAS 7::1 Reading::Craft & Structure"

CARDS = [
    # ---------------- Fact vs. opinion, bias (R.2.1) ----------------
    B("Fact vs. opinion", "<b>Fact</b>: can be proven true or false (dates, measurements, records).<br><b>Opinion</b>: a belief or judgment that can't be proven.",
      "Opinion signal words: best, worst, should, must, beautiful, believe, feel, probably, always/never (as judgments).", "factopinion"),
    M("Which statement is an opinion?",
      ["The hospital has 240 beds.", "Nurses at this hospital work 12-hour shifts.", "This is the best hospital in the state.", "The hospital opened in 1998."], 2, tags="factopinion"),
    M("Which statement is a fact?",
      ["Exercise is the most enjoyable part of the day.", "Adults should walk every day.", "Regular exercise lowers resting heart rate.", "Gyms are too expensive."], 2, tags="factopinion"),
    B("Bias", "A one-sided preference that leads an author to present only evidence favoring their view, use loaded language, or ignore other sides.", tags="factopinion"),
    B("Stereotype", "An oversimplified, generalized belief about all members of a group ('All teenagers are lazy').", "Assumptions about a whole group are a sign of bias.", "factopinion"),

    # ---------------- Word meaning in context (R.2.2) ----------------
    B("Figurative vs. literal language", "<b>Literal</b>: means exactly what it says.<br><b>Figurative</b>: goes beyond the literal meaning for effect (simile, metaphor, personification, hyperbole, idiom).",
      tags="context"),
    B("Common figures of speech",
      "<b>Simile</b>: comparison using like/as ('fast as lightning').<br><b>Metaphor</b>: direct comparison ('the ER was a zoo').<br><b>Personification</b>: human traits given to things ('the wind whispered').<br><b>Hyperbole</b>: extreme exaggeration ('I've told you a million times').<br><b>Idiom</b>: phrase with a non-literal meaning ('break a leg').",
      tags="context"),
    M("'After the double shift, my feet were screaming.' This is an example of:", ["Simile", "Personification", "Alliteration", "Onomatopoeia"], 1, tags="context"),
    M("'The new protocol was a double-edged sword.' The phrase suggests the protocol:", ["Was dangerous to staff", "Had both benefits and drawbacks", "Was used in surgery", "Was quickly cancelled"], 1, tags="context"),
    B("Tone vs. mood", "<b>Tone</b>: the author's attitude toward the subject (objective, critical, hopeful, sarcastic).<br><b>Mood</b>: the feeling the text creates in the reader.", tags="context"),

    # ---------------- Author's purpose (R.2.3) ----------------
    B("Author's purpose: the main types",
      "<b>Persuade</b>: convince the reader (editorials, ads).<br><b>Inform</b>: give facts (textbooks, news).<br><b>Entertain</b>: amuse or engage (stories, poems).<br><b>Express</b>: share feelings (diaries, letters).",
      "Mnemonic: PIE (+ E for express).", "purpose"),
    B("Types of text (genres)",
      "<b>Narrative</b>: tells a story (characters, plot).<br><b>Expository</b>: explains or informs.<br><b>Technical</b>: instructions or specialized information (manuals).<br><b>Persuasive/argumentative</b>: takes a position and argues for it.<br><b>Descriptive</b>: paints a picture with sensory detail.",
      tags="purpose"),
    M("A pamphlet lists flu-shot clinic times and explains who should get vaccinated. Its main purpose is to:", ["Entertain", "Persuade", "Inform", "Express feelings"], 2, tags="purpose"),
    M("'You owe it to your family: quit smoking today and add years to your life!' The author's purpose is to:", ["Inform", "Persuade", "Entertain", "Describe"], 1, tags="purpose"),

    # ---------------- Point of view (R.2.4) ----------------
    B("First-, second- and third-person point of view",
      "<b>First person</b>: narrator uses I, me, we (a character's view).<br><b>Second person</b>: addresses the reader as 'you' (instructions).<br><b>Third person</b>: he, she, they — <i>limited</i> (one character's thoughts) or <i>omniscient</i> (all characters' thoughts).",
      tags="pov"),
    M("'You should check the patient's ID band before giving any medication.' This is written in:", ["First person", "Second person", "Third-person limited", "Third-person omniscient"], 1, tags="pov"),
    B("Author's perspective / point of view on an issue", "The author's position or attitude toward the topic, revealed through word choice, the evidence chosen, and what is left out.", tags="pov"),

    # ---------------- Text structure ----------------
    B("Common text structures and their signal words",
      "<b>Chronological/sequence</b>: first, then, finally, dates.<br><b>Cause and effect</b>: because, therefore, as a result.<br><b>Compare/contrast</b>: similarly, however, unlike, both.<br><b>Problem/solution</b>: problem, solution, solved by.<br><b>Description</b>: for example, characteristics.",
      tags="structure"),
    M("A passage explains that untreated strep throat can lead to rheumatic fever, which can then damage heart valves. Its structure is:", ["Compare/contrast", "Cause and effect", "Problem/solution", "Description"], 1, tags="structure"),
    M("A passage describes a hospital's high fall rate and then explains how bed alarms reduced it. Its structure is:", ["Chronological", "Problem/solution", "Compare/contrast", "Description"], 1, tags="structure"),
]
