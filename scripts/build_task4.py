import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import *
from math import gcd

def euclid(a, b):
    rows = []
    while b:
        rows.append((a, a // b, b, a % b)); a, b = b, a % b
    return rows, a
def eq_lines(rows): return "\n".join(f"{a} = {q}·{b} + {r}" for a, q, b, r in rows)
def egcd(a, b):
    r0, r1, s0, s1, t0, t1 = a, b, 1, 0, 0, 1
    rows = [("—", r0, s0, t0), ("—", r1, s1, t1)]
    while r1:
        q = r0 // r1; r0, r1 = r1, r0 - q * r1; s0, s1 = s1, s0 - q * s1; t0, t1 = t1, t0 - q * t1; rows.append((q, r1, s1, t1))
    return r0, s0, t0, rows

o = [header(4, "Mathematical Foundations", "Tutorial 4 · 20 numerical & analytical exercises", "CSS301_Tutorial4_Mathematical_Foundations_No_Answers.pdf",
            "\nAll numerical results were evaluated with Python (`pow`, `math.gcd`, extended Euclid) and cross-checked by substitution.\n")]
def sec(t): o.append(f"\n## {t}\n")
def q(n, t): o.append(f"### Q{n} — {t}\n{img(4, n)}\n")

sec("Part 1 — Divisibility and the Division Algorithm")
q(1, "Division algorithm, a = 463, n = 21")
o.append("21 · 22 = 462 ≤ 463 < 21 · 23 = 483, so q = 22 and r = 463 − 462 = 1.\n\nCheck: 22·21 + 1 = 462 + 1 = 463 ✓\n\n**q = 22, r = 1**\n")
q(2, "Division algorithm, a = −359, n = 17")
o.append("We need 0 ≤ r < 17, so q must be the *floor* of −359/17 = −21.12…, i.e. q = −22 (not −21, which would give r = −2 < 0).\n\nr = −359 − (−22)(17) = −359 + 374 = 15.\n\nCheck: (−22)(17) + 15 = −374 + 15 = −359 ✓\n\n**q = −22, r = 15**\n")
q(3, "Divisibility and linear combinations")
o.append("455 = 13 · 35 → 13 | 455 ✓; 728 = 13 · 56 → 13 | 728 ✓.\n\nProperty: if d | a and d | b then d | (ma + nb). Hence 13 | (3·455 − 2·728).\n\nDirect check: 3·455 − 2·728 = 1365 − 1456 = −91 = 13 · (−7) ✓ (also 3·35 − 2·56 = 105 − 112 = −7).\n\n**13 | 455, 13 | 728, and 13 | (3·455 − 2·728) = −91 — proved.**\n")

sec("Part 2 — Modular arithmetic and congruences")
q(4, "(238 + 175 − 96) mod 19")
o.append("238 = 12·19 + 10 → 10; 175 = 9·19 + 4 → 4; 96 = 5·19 + 1 → 1.\n\n(10 + 4 − 1) mod 19 = 13 mod 19 = 13.\n\nCheck: 238 + 175 − 96 = 317 = 16·19 + 13 ✓\n\n**Answer: 13**\n")
q(5, "Is 157 ≡ 37 (mod 15)?")
o.append("*Divisibility test:* 157 − 37 = 120 = 15 · 8 → 15 | 120 ✓.\n\n*Remainder test:* 157 = 10·15 + 7 and 37 = 2·15 + 7 → same remainder 7 ✓.\n\n**Yes, 157 ≡ 37 ≡ 7 (mod 15).**\n")
q(6, "(24683 × 13572) mod 97")
o.append("24683 = 254·97 + 45 → 45; 13572 = 139·97 + 89 → 89 (check: 254·97 = 24638, 139·97 = 13483).\n\n45 · 89 = 4005 = 41·97 + 28 (41·97 = 3977) → 28.\n\nCheck with the full product 24683·13572 = 334,997,676 = 3,453,584·97 + 28 ✓ (verified in Python).\n\n**Answer: 28**\n")
q(7, "7²³ mod 19 by repeated squaring")
o.append("23 = 16 + 4 + 2 + 1 (binary 10111).\n\n" + table(["Power", "Computation", "mod 19"], [("7¹", "7", 7), ("7²", "49 = 2·19 + 11", 11), ("7⁴", "11² = 121 = 6·19 + 7", 7), ("7⁸", "7² ≡ 11", 11), ("7¹⁶", "11² ≡ 7", 7)]) +
         "\n\n7²³ = 7¹⁶ · 7⁴ · 7² · 7¹ ≡ 7 · 7 · 11 · 7. Step by step: 7·7 = 49 ≡ 11; 11·11 = 121 ≡ 7; 7·7 = 49 ≡ 11.\n\nCheck: `pow(7,23,19) = 11` ✓\n\n**Answer: 11**\n")

sec("Part 3 — Residue classes, modular rings, invertibility")
q(8, "x ≡ 3 (mod 7), −25 ≤ x ≤ 25")
o.append("x = 3 + 7k. −25 ≤ 3 + 7k ≤ 25 → −4 ≤ k ≤ 3.14, so k = −4 … 3.\n\n" + table(["k", "−4", "−3", "−2", "−1", "0", "1", "2", "3"], [("x", "−25", "−18", "−11", "−4", 3, 10, 17, 24)]) +
         "\n\n(k = −4 gives 3 − 28 = −25 ✓, k = 4 would give 31 > 25.)\n\n**{−25, −18, −11, −4, 3, 10, 17, 24}**\n")
q(9, "Additive inverses in Z₉")
o.append("The inverse of a is 9 − a (and 0 for 0).\n\n" + table(["a", 0, 1, 2, 3, 4, 5, 6, 7, 8], [("−a mod 9", 0, 8, 7, 6, 5, 4, 3, 2, 1), ("a + (−a) mod 9", "0", "9→0", "9→0", "9→0", "9→0", "9→0", "9→0", "9→0", "9→0")]) + "\n\n**Inverses: 0↔0, 1↔8, 2↔7, 3↔6, 4↔5.**\n")
q(10, "Zero divisors: E(p) = 6p mod 12")
o.append("E(p) = 0 for even p and 6 for odd p. Take p₁ = 1 and p₂ = 3:\n\nE(1) = 6 and E(3) = 18 mod 12 = 6 → **collision** (6·1 ≡ 6·3, but 1 ≢ 3 mod 12).\n\nEquivalently 6·(3 − 1) = 12 ≡ 0, so 6 is a zero divisor.\n\nInverse of 6 mod 12 exists iff gcd(6,12) = 1; but gcd(6,12) = 6 ≠ 1, so **6 has no multiplicative inverse mod 12**, and E is not injective → it cannot be decrypted uniquely.\n")
q(11, "Euler totient φ(35)")
units = [a for a in range(1, 35) if gcd(a, 35) == 1]
o.append(f"35 = 5·7 (distinct primes) → φ(35) = (5−1)(7−1) = 24.\n\nExclude multiples of 5 (5, 10, 15, 20, 25, 30) and of 7 (7, 14, 21, 28): 34 − 6 − 4 = 24 values remain.\n\n`{units}`\n\nCount = {len(units)} = φ(35) ✓\n\n**φ(35) = 24**\n")

sec("Part 4 — Euclidean algorithm")
q(12, "gcd(924, 396)")
r, g = euclid(924, 396); o.append(f"```\n{eq_lines(r)}\n```\nLast non-zero remainder = {g}.\n\n**gcd(924, 396) = {g}**\n")
q(13, "Are 221 and 144 relatively prime?")
r, g = euclid(221, 144); o.append(f"```\n{eq_lines(r)}\n```\nLast non-zero remainder = {g} = 1.\n\n**gcd = 1 → 221 and 144 are relatively prime.** (221 = 13·17 and 144 = 2⁴·3² share no prime factor.)\n")
q(14, "Euclid on Fibonacci numbers 144, 89; Lamé's theorem")
r, g = euclid(144, 89); o.append(f"```\n{eq_lines(r)}\n```\ngcd = {g}; **{len(r)} division steps**, every quotient is 1 except the last (2).\n\nLamé: the number of steps never exceeds 5 × (decimal digits of the smaller number) = 5 × 2 = **10** (89 has 2 digits). Here steps = 10, so consecutive Fibonacci numbers meet the bound exactly — they are the **worst case** (F₁₂ = 144, F₁₁ = 89: k steps need b ≥ F_(k+1), and F₁₁ = 89 → k = 10).\n")

sec("Part 5 — Extended Euclid and Bézout")
q(15, "Bézout: 315x + 138y = gcd(315, 138)")
r, g = euclid(315, 138)
o.append(f"```\n{eq_lines(r)}\n```\ngcd = {g}. Back-substitution:\n\n```\n3 = 21 − 1·18\n  = 21 − (39 − 1·21) = 2·21 − 39\n  = 2(138 − 3·39) − 39 = 2·138 − 7·39\n  = 2·138 − 7(315 − 2·138) = 16·138 − 7·315\n```\nCheck: 315·(−7) + 138·16 = −2205 + 2208 = 3 ✓\n\n**x = −7, y = 16, gcd = 3**\n")
q(16, "Extended Euclid table, a = 391, b = 150")
g, s, t, rows = egcd(391, 150)
o.append("Recurrence: rᵢ = rᵢ₋₂ − qᵢ·rᵢ₋₁ (same for s and t).\n\n" + table(["q", "r", "s", "t"], [(a if a == "—" else a, b, c, d) for a, b, c, d in rows]) +
         f"\n\nLast non-zero remainder r = {g} with s = {s}, t = {t}.\n\nCheck: 391·{s} + 150·({t}) = {391*s} − {-150*t} = {391*s + 150*t} ✓\n\n**gcd = 1, x = 61, y = −159**\n")

sec("Part 6 — Modular inverses and linear congruences")
q(17, "Units of Z₁₅ and their inverses")
inv = {a: pow(a, -1, 15) for a in range(15) if gcd(a, 15) == 1}
o.append("a is invertible iff gcd(a, 15) = 1. Excluded: 0, 3, 5, 6, 9, 10, 12 (share 3 or 5 with 15).\n\n" + table(["a", "a⁻¹", "a·a⁻¹", "mod 15"], [(a, b, a * b, (a * b) % 15) for a, b in inv.items()]) + "\n\n**Units: {1, 2, 4, 7, 8, 11, 13, 14} (φ(15) = 8); inverses 1↔1, 2↔8, 4↔4, 7↔13, 11↔11, 14↔14.**\n")
q(18, "23⁻¹ mod 47")
r, g = euclid(47, 23)
o.append(f"```\n{eq_lines(r)}\n```\nThe first division already leaves remainder 1, so gcd = 1 and 1 = 47 − 2·23.\n\nHence 23·(−2) ≡ 1 (mod 47) → 23⁻¹ ≡ −2 ≡ **45**.\n\nCheck: 23 · 45 = 1035 = 22·47 + 1 ✓\n")
q(19, "9x ≡ 5 (mod 28)")
o.append("gcd(9, 28) = 1 → unique solution. 28 = 3·9 + 1 → 1 = 28 − 3·9 → 9⁻¹ ≡ −3 ≡ 25 (check 9·25 = 225 = 8·28 + 1 ✓).\n\nx ≡ 25 · 5 = 125 = 4·28 + 13 → **x ≡ 13 (mod 28)**.\n\nCheck: 9·13 = 117 = 4·28 + 5 ✓\n")
q(20, "18x ≡ 30 (mod 42)")
sols = [x for x in range(42) if (18 * x - 30) % 42 == 0]
o.append(f"d = gcd(18, 42) = 6 and 6 | 30 → solutions exist, and there are **d = 6 incongruent solutions** mod 42.\n\nDivide by 6: 3x ≡ 5 (mod 7). 3⁻¹ ≡ 5 (3·5 = 15 ≡ 1) → x ≡ 25 ≡ 4 (mod 7).\n\nAll solutions mod 42: x = 4 + 7k, k = 0…5:\n\n" +
         table(["x", "18x", "18x mod 42"], [(x, 18 * x, (18 * x) % 42) for x in sols]) + "\n\n**x ∈ {4, 11, 18, 25, 32, 39} (mod 42)** — each gives 30 ✓\n")
assert sols == [4, 11, 18, 25, 32, 39]
write(4, "\n".join(o))
