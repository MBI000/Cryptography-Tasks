# 4th Task — Mathematical Foundations

> **CSS301 — Cryptography** · Tutorial 4 · 20 numerical & analytical exercises
> Source sheet: `CSS301_Tutorial4_Mathematical_Foundations_No_Answers.pdf`

All numerical results were evaluated with Python (`pow`, `math.gcd`, extended Euclid) and cross-checked by substitution.



## Part 1 — Divisibility and the Division Algorithm

### Q1 — Division algorithm, a = 463, n = 21
![Q1 snapshot](assets/task4/q01.png)

21 · 22 = 462 ≤ 463 < 21 · 23 = 483, so q = 22 and r = 463 − 462 = 1.

Check: 22·21 + 1 = 462 + 1 = 463 ✓

**q = 22, r = 1**

### Q2 — Division algorithm, a = −359, n = 17
![Q2 snapshot](assets/task4/q02.png)

We need 0 ≤ r < 17, so q must be the *floor* of −359/17 = −21.12…, i.e. q = −22 (not −21, which would give r = −2 < 0).

r = −359 − (−22)(17) = −359 + 374 = 15.

Check: (−22)(17) + 15 = −374 + 15 = −359 ✓

**q = −22, r = 15**

### Q3 — Divisibility and linear combinations
![Q3 snapshot](assets/task4/q03.png)

455 = 13 · 35 → 13 | 455 ✓; 728 = 13 · 56 → 13 | 728 ✓.

Property: if d | a and d | b then d | (ma + nb). Hence 13 | (3·455 − 2·728).

Direct check: 3·455 − 2·728 = 1365 − 1456 = −91 = 13 · (−7) ✓ (also 3·35 − 2·56 = 105 − 112 = −7).

**13 | 455, 13 | 728, and 13 | (3·455 − 2·728) = −91 — proved.**


## Part 2 — Modular arithmetic and congruences

### Q4 — (238 + 175 − 96) mod 19
![Q4 snapshot](assets/task4/q04.png)

238 = 12·19 + 10 → 10; 175 = 9·19 + 4 → 4; 96 = 5·19 + 1 → 1.

(10 + 4 − 1) mod 19 = 13 mod 19 = 13.

Check: 238 + 175 − 96 = 317 = 16·19 + 13 ✓

**Answer: 13**

### Q5 — Is 157 ≡ 37 (mod 15)?
![Q5 snapshot](assets/task4/q05.png)

*Divisibility test:* 157 − 37 = 120 = 15 · 8 → 15 | 120 ✓.

*Remainder test:* 157 = 10·15 + 7 and 37 = 2·15 + 7 → same remainder 7 ✓.

**Yes, 157 ≡ 37 ≡ 7 (mod 15).**

### Q6 — (24683 × 13572) mod 97
![Q6 snapshot](assets/task4/q06.png)

24683 = 254·97 + 45 → 45; 13572 = 139·97 + 89 → 89 (check: 254·97 = 24638, 139·97 = 13483).

45 · 89 = 4005 = 41·97 + 28 (41·97 = 3977) → 28.

Check with the full product 24683·13572 = 334,997,676 = 3,453,584·97 + 28 ✓ (verified in Python).

**Answer: 28**

### Q7 — 7²³ mod 19 by repeated squaring
![Q7 snapshot](assets/task4/q07.png)

23 = 16 + 4 + 2 + 1 (binary 10111).

| Power | Computation | mod 19 |
|---|---|---|
| 7¹ | 7 | 7 |
| 7² | 49 = 2·19 + 11 | 11 |
| 7⁴ | 11² = 121 = 6·19 + 7 | 7 |
| 7⁸ | 7² ≡ 11 | 11 |
| 7¹⁶ | 11² ≡ 7 | 7 |

7²³ = 7¹⁶ · 7⁴ · 7² · 7¹ ≡ 7 · 7 · 11 · 7. Step by step: 7·7 = 49 ≡ 11; 11·11 = 121 ≡ 7; 7·7 = 49 ≡ 11.

Check: `pow(7,23,19) = 11` ✓

**Answer: 11**


## Part 3 — Residue classes, modular rings, invertibility

### Q8 — x ≡ 3 (mod 7), −25 ≤ x ≤ 25
![Q8 snapshot](assets/task4/q08.png)

x = 3 + 7k. −25 ≤ 3 + 7k ≤ 25 → −4 ≤ k ≤ 3.14, so k = −4 … 3.

| k | −4 | −3 | −2 | −1 | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|---|---|
| x | −25 | −18 | −11 | −4 | 3 | 10 | 17 | 24 |

(k = −4 gives 3 − 28 = −25 ✓, k = 4 would give 31 > 25.)

**{−25, −18, −11, −4, 3, 10, 17, 24}**

### Q9 — Additive inverses in Z₉
![Q9 snapshot](assets/task4/q09.png)

The inverse of a is 9 − a (and 0 for 0).

| a | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| −a mod 9 | 0 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |
| a + (−a) mod 9 | 0 | 9→0 | 9→0 | 9→0 | 9→0 | 9→0 | 9→0 | 9→0 | 9→0 |

**Inverses: 0↔0, 1↔8, 2↔7, 3↔6, 4↔5.**

### Q10 — Zero divisors: E(p) = 6p mod 12
![Q10 snapshot](assets/task4/q10.png)

E(p) = 0 for even p and 6 for odd p. Take p₁ = 1 and p₂ = 3:

E(1) = 6 and E(3) = 18 mod 12 = 6 → **collision** (6·1 ≡ 6·3, but 1 ≢ 3 mod 12).

Equivalently 6·(3 − 1) = 12 ≡ 0, so 6 is a zero divisor.

Inverse of 6 mod 12 exists iff gcd(6,12) = 1; but gcd(6,12) = 6 ≠ 1, so **6 has no multiplicative inverse mod 12**, and E is not injective → it cannot be decrypted uniquely.

### Q11 — Euler totient φ(35)
![Q11 snapshot](assets/task4/q11.png)

35 = 5·7 (distinct primes) → φ(35) = (5−1)(7−1) = 24.

Exclude multiples of 5 (5, 10, 15, 20, 25, 30) and of 7 (7, 14, 21, 28): 34 − 6 − 4 = 24 values remain.

`[1, 2, 3, 4, 6, 8, 9, 11, 12, 13, 16, 17, 18, 19, 22, 23, 24, 26, 27, 29, 31, 32, 33, 34]`

Count = 24 = φ(35) ✓

**φ(35) = 24**


## Part 4 — Euclidean algorithm

### Q12 — gcd(924, 396)
![Q12 snapshot](assets/task4/q12.png)

```
924 = 2·396 + 132
396 = 3·132 + 0
```
Last non-zero remainder = 132.

**gcd(924, 396) = 132**

### Q13 — Are 221 and 144 relatively prime?
![Q13 snapshot](assets/task4/q13.png)

```
221 = 1·144 + 77
144 = 1·77 + 67
77 = 1·67 + 10
67 = 6·10 + 7
10 = 1·7 + 3
7 = 2·3 + 1
3 = 3·1 + 0
```
Last non-zero remainder = 1 = 1.

**gcd = 1 → 221 and 144 are relatively prime.** (221 = 13·17 and 144 = 2⁴·3² share no prime factor.)

### Q14 — Euclid on Fibonacci numbers 144, 89; Lamé's theorem
![Q14 snapshot](assets/task4/q14.png)

```
144 = 1·89 + 55
89 = 1·55 + 34
55 = 1·34 + 21
34 = 1·21 + 13
21 = 1·13 + 8
13 = 1·8 + 5
8 = 1·5 + 3
5 = 1·3 + 2
3 = 1·2 + 1
2 = 2·1 + 0
```
gcd = 1; **10 division steps**, every quotient is 1 except the last (2).

Lamé: the number of steps never exceeds 5 × (decimal digits of the smaller number) = 5 × 2 = **10** (89 has 2 digits). Here steps = 10, so consecutive Fibonacci numbers meet the bound exactly — they are the **worst case** (F₁₂ = 144, F₁₁ = 89: k steps need b ≥ F_(k+1), and F₁₁ = 89 → k = 10).


## Part 5 — Extended Euclid and Bézout

### Q15 — Bézout: 315x + 138y = gcd(315, 138)
![Q15 snapshot](assets/task4/q15.png)

```
315 = 2·138 + 39
138 = 3·39 + 21
39 = 1·21 + 18
21 = 1·18 + 3
18 = 6·3 + 0
```
gcd = 3. Back-substitution:

```
3 = 21 − 1·18
  = 21 − (39 − 1·21) = 2·21 − 39
  = 2(138 − 3·39) − 39 = 2·138 − 7·39
  = 2·138 − 7(315 − 2·138) = 16·138 − 7·315
```
Check: 315·(−7) + 138·16 = −2205 + 2208 = 3 ✓

**x = −7, y = 16, gcd = 3**

### Q16 — Extended Euclid table, a = 391, b = 150
![Q16 snapshot](assets/task4/q16.png)

Recurrence: rᵢ = rᵢ₋₂ − qᵢ·rᵢ₋₁ (same for s and t).

| q | r | s | t |
|---|---|---|---|
| — | 391 | 1 | 0 |
| — | 150 | 0 | 1 |
| 2 | 91 | 1 | -2 |
| 1 | 59 | -1 | 3 |
| 1 | 32 | 2 | -5 |
| 1 | 27 | -3 | 8 |
| 1 | 5 | 5 | -13 |
| 5 | 2 | -28 | 73 |
| 2 | 1 | 61 | -159 |
| 2 | 0 | -150 | 391 |

Last non-zero remainder r = 1 with s = 61, t = -159.

Check: 391·61 + 150·(-159) = 23851 − 23850 = 1 ✓

**gcd = 1, x = 61, y = −159**


## Part 6 — Modular inverses and linear congruences

### Q17 — Units of Z₁₅ and their inverses
![Q17 snapshot](assets/task4/q17.png)

a is invertible iff gcd(a, 15) = 1. Excluded: 0, 3, 5, 6, 9, 10, 12 (share 3 or 5 with 15).

| a | a⁻¹ | a·a⁻¹ | mod 15 |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 8 | 16 | 1 |
| 4 | 4 | 16 | 1 |
| 7 | 13 | 91 | 1 |
| 8 | 2 | 16 | 1 |
| 11 | 11 | 121 | 1 |
| 13 | 7 | 91 | 1 |
| 14 | 14 | 196 | 1 |

**Units: {1, 2, 4, 7, 8, 11, 13, 14} (φ(15) = 8); inverses 1↔1, 2↔8, 4↔4, 7↔13, 11↔11, 14↔14.**

### Q18 — 23⁻¹ mod 47
![Q18 snapshot](assets/task4/q18.png)

```
47 = 2·23 + 1
23 = 23·1 + 0
```
The first division already leaves remainder 1, so gcd = 1 and 1 = 47 − 2·23.

Hence 23·(−2) ≡ 1 (mod 47) → 23⁻¹ ≡ −2 ≡ **45**.

Check: 23 · 45 = 1035 = 22·47 + 1 ✓

### Q19 — 9x ≡ 5 (mod 28)
![Q19 snapshot](assets/task4/q19.png)

gcd(9, 28) = 1 → unique solution. 28 = 3·9 + 1 → 1 = 28 − 3·9 → 9⁻¹ ≡ −3 ≡ 25 (check 9·25 = 225 = 8·28 + 1 ✓).

x ≡ 25 · 5 = 125 = 4·28 + 13 → **x ≡ 13 (mod 28)**.

Check: 9·13 = 117 = 4·28 + 5 ✓

### Q20 — 18x ≡ 30 (mod 42)
![Q20 snapshot](assets/task4/q20.png)

d = gcd(18, 42) = 6 and 6 | 30 → solutions exist, and there are **d = 6 incongruent solutions** mod 42.

Divide by 6: 3x ≡ 5 (mod 7). 3⁻¹ ≡ 5 (3·5 = 15 ≡ 1) → x ≡ 25 ≡ 4 (mod 7).

All solutions mod 42: x = 4 + 7k, k = 0…5:

| x | 18x | 18x mod 42 |
|---|---|---|
| 4 | 72 | 30 |
| 11 | 198 | 30 |
| 18 | 324 | 30 |
| 25 | 450 | 30 |
| 32 | 576 | 30 |
| 39 | 702 | 30 |

**x ∈ {4, 11, 18, 25, 32, 39} (mod 42)** — each gives 30 ✓
