from ._cards import B, C, M

DECK = "ATI TEAS 7::1 Reading::Key Ideas & Details"

# Short original passages reused by several questions.
P_HANDWASH = (
    "<i>Before 1847, doctors at a Vienna maternity clinic often moved straight from autopsies to "
    "delivering babies. Ignaz Semmelweis noticed that mothers on the doctors' ward died of fever far "
    "more often than those on the midwives' ward. After he required doctors to wash their hands in a "
    "chlorine solution, deaths on the doctors' ward fell sharply. Many colleagues rejected his idea, "
    "and it was not widely accepted until germ theory gained support years later.</i>"
)
P_SLEEP = (
    "<i>Night-shift nurses often sleep less than day-shift nurses. Short sleep slows reaction time "
    "and makes errors more likely. Some hospitals now offer nap rooms and limit consecutive night "
    "shifts. Early results suggest that staff who use these programs report fewer near-miss "
    "medication errors, although researchers caution that the studies are still small.</i>"
)

CARDS = [
    # ---------------- Main idea, summary, details (R.1.1, R.1.4) ----------------
    B("What is the difference between the topic and the main idea?", "<b>Topic</b>: what the passage is about, in a word or phrase ('hand washing').<br><b>Main idea</b>: the point the author makes about the topic, as a full sentence.",
      tags="mainidea"),
    B("Where is the main idea usually found?", "Most often in the first sentence (topic sentence) of a paragraph or the thesis of the introduction; sometimes at the end. It can also be <b>implied</b> — then you infer it from the details.",
      tags="mainidea"),
    B("What are supporting details?", "Facts, examples, statistics, reasons or descriptions that explain or prove the main idea.", tags="mainidea"),
    B("What makes a good summary?", "Short, in your own words, states only the main idea and key points in order, leaves out minor details and personal opinion.", tags="summary"),
    M(P_HANDWASH + "<br><br>Which statement best summarizes the passage?",
      ["Semmelweis used chlorine to clean hospital floors.",
       "Semmelweis showed that hand washing reduced deaths, but his idea was resisted at first.",
       "Midwives were better trained than doctors in 1847.",
       "Germ theory was discovered in a maternity clinic."], 1, "It covers the discovery, the result and the reaction, without minor details.", "summary"),
    M(P_HANDWASH + "<br><br>According to the passage, what did Semmelweis require doctors to do?",
      ["Stop performing autopsies", "Work only on the midwives' ward", "Wash their hands in a chlorine solution", "Study germ theory"], 2,
      "Locating a specific detail: the answer is stated directly.", "details"),

    # ---------------- Inferences and conclusions (R.1.2) ----------------
    B("What is an inference?", "A logical conclusion based on evidence in the text plus reasoning — something the author suggests but doesn't state directly.",
      "On the TEAS, the right inference must be supported by the passage, not just plausible.", "inference"),
    M(P_HANDWASH + "<br><br>It can be inferred that the doctors' ward had more deaths because:",
      ["the doctors were less experienced", "something on the doctors' hands was spreading disease", "the midwives' ward was cleaner and newer", "mothers there were sicker to begin with"], 1,
      "Death rates fell once hands were washed, which points to hands carrying the cause.", "inference"),
    M(P_SLEEP + "<br><br>Which conclusion is best supported by the passage?",
      ["Nap rooms have been proven to eliminate errors.", "Night shifts should be banned.", "Programs that help night staff rest may reduce errors, but more research is needed.", "Day-shift nurses make more errors."], 2,
      "The passage says early results are promising but the studies are small — avoid answers that overstate.", "inference"),

    # ---------------- Directions and sequence (R.1.3, R.1.6) ----------------
    B("What are some tips for following written directions?", "Read all steps before starting, note the order and any conditions (if/unless/only), track each change carefully, and re-check the final result.",
      tags="directions"),
    M("Start with the word NURSE. Swap the first and last letters. Replace the U with an A. Remove the R. What word results?",
      ["EASN", "EARN", "NASE", "EUSN"], 0, "NURSE → EURSN → EARSN → EASN.", "directions"),
    M("Start with 12. Double it, subtract 6, divide by 3, then add 4. What is the result?", ["8", "10", "12", "14"], 1, "12 × 2 = 24; 24 − 6 = 18; 18 ÷ 3 = 6; 6 + 4 = 10.", "directions"),
    B("Which words signal sequence (order of steps or events)?", "first, second, next, then, before, after, meanwhile, during, finally, lastly, later, eventually", tags="sequence"),
    M("'Before applying the dressing, clean the wound. After cleaning, let it air-dry, then apply ointment.' What is the second step?",
      ["Apply the dressing", "Clean the wound", "Let it air-dry", "Apply ointment"], 2, "Order: clean → air-dry → ointment → dressing.", "sequence"),
    M(P_HANDWASH + "<br><br>Which event happened LAST?",
      ["Semmelweis noticed the difference in death rates", "Doctors began washing in chlorine", "Deaths on the doctors' ward fell", "His idea became widely accepted"], 3, tags="sequence"),

    # ---------------- Charts, graphs and visuals (R.1.5) ----------------
    B("How should you read a table or graph on the TEAS?", "Read the title, labels, units, and key first. Find the exact row/column the question asks about. Watch for scale (thousands? percent?).", tags="graphics"),
    B("What are the main features of a map?", "<b>Legend/key</b>: explains symbols and colors.<br><b>Scale</b>: relates map distance to real distance.<br><b>Compass rose</b>: shows directions (N, S, E, W).", tags="graphics"),
    B("Which text features help you locate information?",
      "<b>Table of contents</b> (front: chapters in order), <b>index</b> (back: alphabetical topics with page numbers), <b>glossary</b> (back: definitions), <b>headings/subheadings</b>, captions, bold terms, sidebars, footnotes.",
      tags="textfeatures"),
    M("To find every page that mentions 'insulin' in a textbook, the best place to look is the:", ["Table of contents", "Glossary", "Index", "Preface"], 2, tags="textfeatures"),
    B("What are dictionary guide words?", "The two words at the top of a dictionary page: the first and last entries on that page. A word appears on that page if it falls alphabetically between them.",
      tags="textfeatures"),
    M("A dictionary page has the guide words 'lamp' and 'latch.' Which word is on that page?", ["lab", "language", "lattice", "lawn"], 1, "la-n... falls between la-m and la-t.", "textfeatures"),
    M("A clinic sign shows: Mon–Thu 8 a.m.–6 p.m.; Fri 8 a.m.–noon; Sat 9 a.m.–1 p.m.; Sun closed. A patient can come only after 2 p.m. Which days work?",
      ["Monday–Friday", "Monday–Thursday", "Monday–Saturday", "Friday and Saturday"], 1, tags="graphics"),
]
