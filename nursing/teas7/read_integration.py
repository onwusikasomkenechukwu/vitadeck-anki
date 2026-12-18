from ._cards import B, C, M

DECK = "ATI TEAS 7::1 Reading::Integration of Knowledge & Ideas"

P_A = ("<b>Passage A:</b> <i>Twelve-hour shifts let nurses work three days a week, giving them more days off "
       "to rest and fewer handoffs between staff, which reduces communication errors.</i>")
P_B = ("<b>Passage B:</b> <i>Fatigue builds over a twelve-hour shift. Several surveys link the final hours of long "
       "shifts with more charting mistakes and lower alertness.</i>")

CARDS = [
    # ---------------- Evidence, predictions, conclusions (R.3.1) ----------------
    B("How do you use text evidence to answer a question?", "Choose the answer the passage <b>directly supports</b> — a quote, statistic or detail that proves the point. Avoid answers that rely on outside knowledge or go further than the text.",
      tags="evidence"),
    B("How do you make a prediction from a text?", "Use what has already happened plus clues (character behavior, cause–effect patterns, foreshadowing) to judge what will most likely happen next.", tags="evidence"),

    # ---------------- Themes across texts (R.3.2) ----------------
    B("What is the difference between theme and main idea?", "<b>Theme</b>: the underlying message or life lesson (often in fiction) — 'perseverance leads to success.'<br><b>Main idea</b>: what a specific passage is mostly about.",
      tags="themes"),
    B("How do you compare two texts on the same topic?", "Ask: What is each author's main point and purpose? Where do they agree or disagree? What evidence does each use? Which is more objective?", tags="themes"),
    M(P_A + "<br>" + P_B + "<br><br>How do the two passages relate?",
      ["Both argue twelve-hour shifts should be banned.", "A focuses on benefits of twelve-hour shifts; B focuses on a drawback.", "B supports A's claim about handoffs.", "Both are mainly about patient satisfaction."], 1, tags="themes"),
    M(P_A + "<br>" + P_B + "<br><br>On which point might both authors agree?",
      ["Long shifts have no effect on alertness.", "Staff errors matter for patient safety.", "Nurses prefer eight-hour shifts.", "Surveys are unreliable."], 1, "Both passages discuss errors (communication errors; charting mistakes).", "themes"),

    # ---------------- Evaluating arguments (R.3.3) ----------------
    B("What are the parts of an argument?", "<b>Claim</b>: the position being argued.<br><b>Evidence/reasons</b>: support for the claim.<br><b>Counterargument</b>: an opposing view the author acknowledges.<br><b>Rebuttal</b>: the author's response to it.",
      tags="argument"),
    B("What makes evidence strong?", "Relevant, sufficient, recent, from credible sources, objective (data and research rather than anecdote or emotion).", tags="argument"),
    B("What are the appeals ethos, pathos, and logos?", "<b>Ethos</b>: credibility/authority ('As a nurse for 20 years...').<br><b>Pathos</b>: emotion.<br><b>Logos</b>: logic, facts and statistics.", tags="argument"),
    B("What are the common logical fallacies?",
      "<b>Ad hominem</b>: attacking the person, not the argument.<br><b>Bandwagon</b>: everyone does it, so it's right.<br><b>Hasty generalization</b>: conclusion from too few examples.<br><b>False dilemma</b>: only two options offered when more exist.<br><b>Slippery slope</b>: one step will inevitably cause a chain of disasters.<br><b>Straw man</b>: misrepresenting the opposing view.<br><b>Circular reasoning</b>: the conclusion is used as the evidence.",
      tags="argument"),
    M("'My two patients from that town were rude, so people from that town are rude.' This is a:", ["Bandwagon", "Hasty generalization", "Straw man", "False dilemma"], 1, tags="argument"),
    M("'Dr. Lee's study can't be right — she drives an old car.' This is a(n):", ["Ad hominem attack", "Slippery slope", "Circular argument", "Appeal to logic"], 0, tags="argument"),
    M("'Either we cut nursing staff or the hospital will close.' This is a:", ["Straw man", "False dilemma", "Bandwagon", "Hasty generalization"], 1, tags="argument"),
    M("Which evidence would best support the claim 'Hourly rounding reduces patient falls'?",
      ["A nurse's story about one patient", "A survey showing patients like rounding", "A study comparing fall rates before and after rounding in 20 hospitals", "An editorial by a hospital CEO"], 2, tags="argument"),

    # ---------------- Integrating sources and media (R.3.4) ----------------
    B("What is the difference between primary and secondary sources?", "<b>Primary</b>: firsthand, original evidence (diaries, research articles reporting original data, interviews, photographs, lab results).<br><b>Secondary</b>: interprets or summarizes primary sources (textbooks, encyclopedias, review articles, biographies).",
      tags="sources"),
    M("Which is a primary source about a 1918 flu outbreak?", ["A 2010 history textbook chapter", "A nurse's diary written during the outbreak", "An encyclopedia entry", "A documentary narrator's summary"], 1, tags="sources"),
    B("How do you judge a source's credibility?", "Check the author's expertise, the publisher (.gov, .edu, peer-reviewed journals tend to be reliable), the date (current?), evidence and citations, and possible bias or commercial motive.",
      tags="sources"),
    M("Which source is most credible for current hypertension treatment guidelines?",
      ["A supplement company's website", "A 2003 magazine article", "A recent guideline from a national heart association", "A personal blog"], 2, tags="sources"),
    B("How do you integrate information from text and graphics?", "Check whether a chart supports, adds to, or contradicts the text; the best answer combines information from both.", tags="sources"),
]
