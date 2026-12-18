from ._cards import B, C, M

DECK = "ATI TEAS 7::3 Science::Biology"

CARDS = [
    B("What are the stages of cellular respiration, and what does each produce?",
      "<b>Glycolysis</b> (cytoplasm): glucose → 2 pyruvate; net 2 ATP + 2 NADH; no O₂ needed.<br><b>Krebs/citric acid cycle</b> (mitochondrial matrix): releases CO₂; makes NADH, FADH₂, 2 ATP.<br><b>Electron transport chain</b> (inner membrane): uses O₂ as the final electron acceptor → H₂O; makes most ATP (~26–34).",
      "Total ≈ 30–38 ATP per glucose (textbooks vary).", "energy"),
    M("Which stage of cellular respiration produces the most ATP?", ["Glycolysis", "Krebs cycle", "Electron transport chain", "Fermentation"], 2, tags="energy"),
    M("What is the final electron acceptor in aerobic respiration?", ["Glucose", "Carbon dioxide", "Oxygen", "NAD⁺"], 2, "Oxygen accepts electrons and H⁺, forming water.", "energy"),
    B("What is natural selection?", "Individuals with heritable traits better suited to their environment survive and reproduce more, so those traits become more common in the population over generations.",
      "Requires variation, inheritance, overproduction of offspring and differential survival. Populations evolve; individuals don't.", "evolution"),
    B("What are the levels of organization in ecology, from smallest to largest?", "Organism → population (one species) → community (all species in an area) → ecosystem (community + nonliving environment) → biosphere.", tags="ecology"),
    B("SELECT ALL THAT APPLY: Which are found in BOTH plant and animal cells?<br>• Cell membrane<br>• Chloroplast<br>• Mitochondria<br>• Cell wall<br>• Ribosomes",
      "Cell membrane; mitochondria; ribosomes.", "Chloroplasts and cell walls are plant-only.", "cells multiselect"),
    B("ORDER: Put the phases of mitosis in order: anaphase, prophase, telophase, metaphase", "Prophase → metaphase → anaphase → telophase", "Then cytokinesis.", "division ordered"),
]
