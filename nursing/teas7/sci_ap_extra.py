from ._cards import B, C, M

DECK = "ATI TEAS 7::3 Science::Anatomy & Physiology"

# Gap-fill topics from the final topic search, plus practice in the TEAS 7
# alternate formats: multiple select ("select all that apply") and ordered response.
CARDS = [
    # ---------------- Immune ----------------
    B("What are the five antibody (immunoglobulin) classes and their key roles?",
      "<b>IgG</b>: most abundant; crosses the placenta; long-term immunity.<br><b>IgM</b>: first antibody made in a new infection (largest, pentamer).<br><b>IgA</b>: in secretions — saliva, tears, breast milk, mucus.<br><b>IgE</b>: allergies and parasites (triggers histamine release from mast cells).<br><b>IgD</b>: on B-cell surfaces (B-cell activation).",
      "Mnemonic: GAMED.", "immune"),
    M("Which antibody crosses the placenta to protect the fetus?", ["IgA", "IgE", "IgG", "IgM"], 2, tags="immune"),
    M("Which antibody is most associated with allergic reactions?", ["IgD", "IgE", "IgG", "IgM"], 1, tags="immune"),
    B("What is herd (community) immunity?", "When enough of a population is immune (by vaccination or prior infection), spread is limited, which protects people who can't be vaccinated.", tags="immune"),
    B("What is histamine, and what does it do?", "Released by mast cells and basophils during inflammation and allergy; dilates blood vessels and makes capillaries leakier (redness, swelling).", tags="immune"),

    # ---------------- Integumentary ----------------
    B("How are burns classified by depth?",
      "<b>Superficial (1st degree)</b>: epidermis only; red, painful, no blisters (sunburn).<br><b>Partial-thickness (2nd degree)</b>: epidermis + part of dermis; blisters, very painful.<br><b>Full-thickness (3rd degree)</b>: through the dermis; white, brown or charred and leathery; little pain because nerve endings are destroyed.",
      tags="integumentary"),
    B("What is the rule of nines (adult)?", "Estimates burned body surface area: head 9%, each arm 9%, front of trunk 18%, back of trunk 18%, each leg 18%, perineum 1%.", tags="integumentary"),

    # ---------------- Nervous ----------------
    C("Brain structures: the {{c1::hippocampus}} forms new memories; the {{c2::amygdala}} processes emotions such as fear; the {{c3::thalamus}} relays sensory signals to the cerebral cortex.",
      "The hippocampus and amygdala are part of the limbic system.", "nervous"),
    B("Where is the pons, and what does it do?", "Part of the brainstem above the medulla; relays signals between the cerebrum and cerebellum and helps the medulla regulate breathing rhythm.", tags="nervous respiratory"),
    B("What are the meninges, from outer to inner?", "<b>Dura mater</b> → <b>arachnoid mater</b> → <b>pia mater</b>. Cerebrospinal fluid circulates in the subarachnoid space (between arachnoid and pia).",
      "Mnemonic: DAP.", "nervous"),

    # ---------------- Cardiovascular / urinary ----------------
    B("What are the layers of the heart wall, from outer to inner?", "<b>Epicardium</b> (visceral pericardium) → <b>myocardium</b> (cardiac muscle) → <b>endocardium</b> (lines the chambers and valves).",
      "The pericardial sac surrounds the whole heart.", "cardiovascular"),
    B("How does the renin–angiotensin–aldosterone system (RAAS) raise blood pressure?",
      "Low blood pressure → kidneys release <b>renin</b> → angiotensinogen → angiotensin I → (ACE, in the lungs) → <b>angiotensin II</b>, which constricts vessels and triggers <b>aldosterone</b> → Na⁺ and water retained → blood pressure rises.",
      tags="urinary cardiovascular"),
    B("How is oxygen transported in the blood?", "About 98% of O₂ in blood is carried bound to hemoglobin (iron-containing protein) in red blood cells; each hemoglobin carries up to 4 O₂.",
      "Most CO₂ travels as bicarbonate (HCO₃⁻) in plasma.", "cardiovascular respiratory"),

    # ---------------- Reproductive ----------------
    B("What is the difference between spermatogenesis and oogenesis?",
      "<b>Spermatogenesis</b>: in the testes, continuous from puberty; each cell → <b>4 sperm</b>.<br><b>Oogenesis</b>: in the ovaries, starts before birth and pauses; each cell → <b>1 egg + polar bodies</b>.",
      tags="reproductive"),
    B("Which pituitary hormones control the gonads, and what do they do?", "<b>FSH</b> (follicle-stimulating hormone): follicle growth / sperm production.<br><b>LH</b> (luteinizing hormone): triggers ovulation / testosterone production.",
      tags="reproductive endocrine"),

    # ---------------- Multiple select practice ----------------
    B("SELECT ALL THAT APPLY: Which are functions of the liver?<br>• Produces bile<br>• Stores glycogen<br>• Secretes insulin<br>• Detoxifies drugs and alcohol<br>• Absorbs most nutrients",
      "Produces bile; stores glycogen; detoxifies drugs and alcohol.", "Insulin comes from the pancreas; most nutrient absorption happens in the small intestine.", "digestive multiselect"),
    B("SELECT ALL THAT APPLY: Which are effects of the sympathetic nervous system?<br>• Increased heart rate<br>• Pupil dilation<br>• Increased digestion<br>• Bronchodilation<br>• Increased salivation",
      "Increased heart rate; pupil dilation; bronchodilation.", "Digestion and salivation increase with the parasympathetic ('rest and digest') system.", "nervous multiselect"),
    B("SELECT ALL THAT APPLY: Which structures are part of the axial skeleton?<br>• Skull<br>• Sternum<br>• Femur<br>• Vertebrae<br>• Clavicle",
      "Skull; sternum; vertebrae.", "The femur and clavicle are appendicular (the clavicle belongs to the pectoral girdle).", "skeletal multiselect"),
    B("SELECT ALL THAT APPLY: Which are part of the body's innate (nonspecific) defenses?<br>• Intact skin<br>• Antibodies<br>• Fever<br>• Phagocytes<br>• Memory T cells",
      "Intact skin; fever; phagocytes.", "Antibodies and memory cells belong to adaptive immunity.", "immune multiselect"),

    # ---------------- Ordered response practice ----------------
    B("ORDER: Put the path of air in order: bronchioles, larynx, trachea, alveoli, pharynx, bronchi",
      "Pharynx → larynx → trachea → bronchi → bronchioles → alveoli", tags="respiratory ordered"),
    B("ORDER: Put the path of urine in order: urethra, ureter, kidney, bladder", "Kidney → ureter → bladder → urethra", tags="urinary ordered"),
    B("ORDER: Put the parts of the small intestine in order from the stomach: ileum, duodenum, jejunum", "Duodenum → jejunum → ileum", "Mnemonic: 'Dow Jones Industrial'.", "digestive ordered"),
    B("ORDER: Put the cardiac conduction pathway in order: Purkinje fibers, AV node, SA node, bundle of His, bundle branches",
      "SA node → AV node → bundle of His → bundle branches → Purkinje fibers", tags="cardiovascular ordered"),
]
