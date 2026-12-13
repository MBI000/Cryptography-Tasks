import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import *
from mcq_data import L1, L2

PARTS1 = [("1.1 Computer Security Concepts & CIA Triad",1,10),("1.2 The OSI Security Architecture (X.800)",11,15),
 ("1.3 Security Attacks: Passive vs. Active",16,29),("1.4 Security Services (X.800)",30,38),("1.5 Security Mechanisms (X.800)",39,49),
 ("1.6 Fundamental Security Design Principles",50,63),("1.7 Attack Surfaces & Attack Trees",64,72),("1.8 Model for Network Security",73,79)]
PARTS2 = [("1 Classical to Modern Security",1,6),("2 Symmetric Cipher Model",7,15),("3 Cryptanalysis, Brute Force & Attack Models",16,23),
 ("4 Caesar Cipher & Modular Shift",24,33),("5 Monoalphabetic Substitution & Frequency Analysis",34,43),("6 Affine Cipher",44,50),
 ("7 Playfair Cipher",51,62),("8 Vigenere Cipher & Cryptanalysis",63,76),("9 Transposition Ciphers",77,86),
 ("10 Product Ciphers, Rotor Machines & Enigma",87,96),("11 Comparison & Final Review",97,103)]

def build(task, data, parts, title, sub, sheet, intro):
    n = len(data)
    key = " ".join(f"{q}{data[q][0]}" for q in sorted(data))
    out = [header(task, title, sub, sheet), intro, "\n## Answer key\n"]
    rows = []
    for i in range(0, n, 10):
        qs = list(range(i + 1, min(i + 10, n) + 1))
        rows.append(qs)
    head = ["Q"] + [""] * 0
    # compact key table: 10 questions per row
    for i in range(0, n, 10):
        qs = range(i + 1, min(i + 10, n) + 1)
        out.append(f"- **Q{qs[0]}-{qs[-1]}:** " + " ".join(f"`{data[q][0]}`" for q in qs))
    for name, a, b in parts:
        out.append(f"\n## Part {name}\n")
        for q in range(a, b + 1):
            L, why = data[q]
            out.append(f"### Q{q}\n{img(task, q)}\n\n**Answer: {L}** — {why}\n")
    write(task, "\n".join(out))

build(1, L1, PARTS1, "Computer & Network Security Concepts (Lecture 1 MCQs)",
      "Tutorial Sheet — Lecture 1: Computer and Network Security Concepts · 79 multiple-choice questions",
      "CSS301_Lecture1_Tutorial_MCQs_No_Answers.pdf",
      "Each question is shown as a snapshot taken from the sheet, followed by the correct option and the reasoning behind it.")
build(2, L2, PARTS2, "Classical Encryption Techniques (Lecture 2 MCQs)",
      "Tutorial Sheet — Lecture 2: Classical Encryption Techniques · 103 multiple-choice questions",
      "CSS301_Lecture2_Tutorial_MCQs_No_Answers.pdf",
      "Each question is shown as a snapshot, followed by the correct option and the reasoning. Items that need a calculation (Q29, Q30, Q62, Q69, Q82) were recomputed with `scripts/classical.py`.")
