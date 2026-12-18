from ._cards import B, C, M

DECK = "ATI TEAS 7::2 Math::Numbers & Algebra"

# Medication-style proportion problems: a common real-world context on TEAS 7 math.
CARDS = [
    B("What is the dose formula (desired over have)?", "Amount to give = (desired dose ÷ dose on hand) × quantity (tablet or mL).",
      "Convert units first so the desired dose and the dose on hand match (e.g., g → mg).", "dosage ratio"),
    M("Ordered: 0.75 mg. Available: 0.25 mg tablets. How many tablets?", ["0.33", "2", "3", "4"], 2, "0.75 ÷ 0.25 = 3.", "dosage ratio"),
    M("Ordered: 1.5 g. Available: 500 mg tablets. How many tablets?", ["0.3", "3", "5", "30"], 1, "1.5 g = 1,500 mg; 1,500 ÷ 500 = 3.", "dosage ratio"),
    M("Ordered: 250 mg of a liquid that contains 125 mg per 5 mL. How many mL?", ["2.5 mL", "5 mL", "10 mL", "25 mL"], 2, "250/125 × 5 mL = 10 mL.", "dosage ratio"),
    M("A drug is dosed at 2 mg/kg. The patient weighs 154 lb. What is the dose?", ["70 mg", "140 mg", "154 mg", "308 mg"], 1, "154 ÷ 2.2 = 70 kg; 70 × 2 = 140 mg.", "dosage ratio"),
    M("A patient takes 5 mL of syrup three times a day. How many days will a 150 mL bottle last?", ["5", "10", "15", "30"], 1, "15 mL/day; 150 ÷ 15 = 10 days.", "dosage ratio"),
    M("Solve for x: 4/x = 10/25", ["1.6", "10", "6.25", "62.5"], 1, "10x = 100 → x = 10.", "ratio"),
    B("ORDER: Put in order from least to greatest: 3/5, 0.58, 61%, 4/7", "4/7 (≈0.571) → 0.58 → 3/5 (0.6) → 61%", tags="order ordered"),
    B("SELECT ALL THAT APPLY: Which are equal to 0.25?<br>• 1/4<br>• 25%<br>• 2/5<br>• 5/20<br>• 2.5%",
      "1/4; 25%; 5/20.", "2/5 = 0.4 and 2.5% = 0.025.", "convert multiselect"),
]
