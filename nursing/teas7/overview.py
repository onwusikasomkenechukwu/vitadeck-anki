from ._cards import B, C, M

DECK = "ATI TEAS 7::0 Test Overview"

# Facts from ATI's official TEAS Version 7 content outline (2022).
CARDS = [
    B("How many questions does the ATI TEAS 7 have, and how much time do you get?", "<b>170 questions in 209 minutes</b>: 150 scored + 20 unscored pretest items (you can't tell which are unscored).",
      tags="overview"),
    B("In what order do the TEAS 7 sections come, and how many questions and minutes does each have?",
      "<b>Reading</b>: 45 questions, 55 min<br><b>Math</b>: 38 questions, 57 min<br><b>Science</b>: 50 questions, 60 min<br><b>English &amp; Language Usage</b>: 37 questions, 37 min",
      "Scored items: Reading 39, Math 34, Science 44, English 33.", "overview"),
    C("TEAS 7 question formats: {{c1::multiple choice}}, {{c2::multiple select}} (choose all that apply), {{c3::fill-in-the-blank numeric}}, {{c4::hot spot}} (click an area of an image), and {{c5::ordered response}} (put steps in order).",
      "Every question type counts the same; on multiple-select, read the instructions for how many to choose.", "overview"),
    B("Which TEAS 7 section has the most scored questions, and which sub-area within it?",
      "<b>Science</b> (44 scored, 29%) — and within it <b>Human Anatomy &amp; Physiology</b> (18 scored), tied with Math's Numbers &amp; Algebra (18) as the biggest sub-area on the test.",
      tags="overview"),
    B("What are the TEAS 7 Reading sub-areas, and how many scored questions does each have?", "Key Ideas &amp; Details (15), Craft &amp; Structure (9), Integration of Knowledge &amp; Ideas (15).", tags="overview"),
    B("What are the TEAS 7 Math sub-areas, and how many scored questions does each have?", "Number &amp; Algebra (18), Measurement &amp; Data (16).", tags="overview"),
    B("What are the TEAS 7 Science sub-areas, and how many scored questions does each have?", "Human A&amp;P (18), Biology (9), Chemistry (8), Scientific Reasoning (9).", tags="overview"),
    B("What are the TEAS 7 English sub-areas, and how many scored questions does each have?", "Conventions of Standard English (12), Knowledge of Language (11), Vocabulary Acquisition (10).", tags="overview"),
]
