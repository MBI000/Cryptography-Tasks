# 7th Task — Modern Cryptographic Algorithms

> **CSS301 — Cryptography** · Tutorial 7 · 24 numerical, analytical and encryption/decryption exercises
> Source sheet: `CSS301_Tutorial7_No_Answers.pdf`

**Conventions.** AES states are 4×4 matrices written row by row exactly as on the sheet. The reduced two-round AES, toy XOR block cipher (E_K(x) = D_K(x) = x ⊕ K) and toy RC4/RSA examples are educational only. Computations use `scripts/aes_edu.py` and Python's `pow`, `hashlib`, `hmac`; the AES decryption returns the Q5 plaintext, and the SHA-256/HMAC digests supplied by the sheet were re-derived independently and match.



## Part 1 — Polynomial arithmetic & Galois fields

### Q1 — A(x) = x⁴+x³+x+1, B(x) = x³+x²+1 over GF(2)
![Q1 snapshot](assets/task7/q01.png)

Coefficients mod 2 → A = `11011`, B = `01101`.

- **A + B** = XOR = `10110` = **x^4 + x^2 + x**
- **A − B** = A + B in GF(2) (−1 = 1) = **x^4 + x^2 + x** (`10110`)
- **A × B**: partial products by each term of B (x³, x², 1):

```
A·x³ = 11011000
A·x² = 01101100
A·1  = 00011011
-----------
XOR  = 10101111
```

**A × B = x^7 + x^5 + x^3 + x^2 + x + 1** (`10101111`, degree 7, no reduction needed over plain GF(2)[x]).

### Q2 — (x³+x+1)(x²+1) in GF(2⁴), m = x⁴+x+1
![Q2 snapshot](assets/task7/q02.png)

Product (before reduction): (x³+x+1)(x²+1) = x⁵ + x³ + x³ + x + x² + 1 → x³ terms cancel → **x⁵ + x² + x + 1** (`100111`).

Reduce mod x⁴ + x + 1 (x⁴ ≡ x + 1): x⁵ = x·x⁴ ≡ x(x+1) = x² + x.

x⁵ + x² + x + 1 ≡ (x² + x) + x² + x + 1 = **1**.

So the product is **1** (`0001`): A and B are multiplicative inverses in GF(2⁴).


## Part 2 — AES encryption & decryption

### Q3 — SubBytes then ShiftRows
![Q3 snapshot](assets/task7/q03.png)

S-box lookup: high nibble = row, low nibble = column of Appendix A.

| Row | Input → S-box |
|---|---|
| 0 | 19→D4  A0→E0  9A→B8  E9→1E |
| 1 | 3D→27  F4→BF  C6→B4  F8→41 |
| 2 | E3→11  E2→98  8D→5D  48→52 |
| 3 | BE→AE  2B→F1  2A→E5  08→30 |

**After SubBytes**

```
D4 E0 B8 1E
27 BF B4 41
11 98 5D 52
AE F1 E5 30
```
**ShiftRows** (row r rotated left by r bytes)

```
D4 E0 B8 1E
BF B4 41 27
5D 52 11 98
30 AE F1 E5
```

### Q4 — MixColumns on [D4 BF 5D 30], then AddRoundKey with [A0 FA FE 17]
![Q4 snapshot](assets/task7/q04.png)

First the needed multiples in GF(2⁸) (reduce with 1B when the top bit overflows):

| a | 01·a | 02·a | 03·a = 02·a ⊕ a |
|---|---|---|---|
| D4 | D4 | B3 | 67 |
| BF | BF | 65 | DA |
| 5D | 5D | BA | E7 |
| 30 | 30 | 60 | 50 |


- s'0 = 02·D4 · 03·BF · 01·5D · 01·30 = B3 ⊕ DA ⊕ 5D ⊕ 30 = **04**
- s'1 = 01·D4 · 02·BF · 03·5D · 01·30 = D4 ⊕ 65 ⊕ E7 ⊕ 30 = **66**
- s'2 = 01·D4 · 01·BF · 02·5D · 03·30 = D4 ⊕ BF ⊕ BA ⊕ 50 = **81**
- s'3 = 03·D4 · 01·BF · 01·5D · 02·30 = 67 ⊕ BF ⊕ 5D ⊕ 60 = **E5**

MixColumns output: **[04 66 81 E5]**

AddRoundKey (XOR): 04 ⊕ A0 = A4, 66 ⊕ FA = 9C, 81 ⊕ FE = 7F, E5 ⊕ 17 = F2

**Result column: [A4 9C 7F F2]**

### Q5 — Reduced two-round AES encryption
![Q5 snapshot](assets/task7/q05.png)

Input state:

```
00 11 22 33
44 55 66 77
88 99 AA BB
CC DD EE FF
```
Keys K0, K1, K2 as printed on the sheet.

**1. Initial AddRoundKey (⊕ K0)**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | 00 | 15 | 2A | 3F |
| 1 | 45 | 50 | 6F | 7A |
| 2 | 8A | 9F | A0 | B5 |
| 3 | CF | DA | E5 | F0 |

**2. Round 1 SubBytes**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | 63 | 59 | E5 | 75 |
| 1 | 6E | 53 | A8 | DA |
| 2 | 7E | DB | E0 | D5 |
| 3 | 8A | 57 | D9 | 8C |

**3. Round 1 ShiftRows**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | 63 | 59 | E5 | 75 |
| 1 | 53 | A8 | DA | 6E |
| 2 | E0 | D5 | 7E | DB |
| 3 | 8C | 8A | 57 | D9 |

**4. Round 1 MixColumns**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | 5F | 0E | 8D | 5A |
| 1 | 72 | FC | 9F | 06 |
| 2 | 64 | C5 | 3A | C6 |
| 3 | 15 | 99 | 3E | 83 |

**5. Round 1 AddRoundKey (⊕ K1)**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | 89 | DC | 57 | 8C |
| 1 | D8 | 53 | 39 | AD |
| 2 | 10 | B7 | 42 | B0 |
| 3 | E8 | 63 | CF | 7D |

**6. Round 2 SubBytes**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | A7 | 86 | 5B | 64 |
| 1 | 61 | ED | 12 | 95 |
| 2 | CA | A9 | 2C | E7 |
| 3 | 9B | FB | 8A | FF |

**7. Round 2 ShiftRows**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | A7 | 86 | 5B | 64 |
| 1 | ED | 12 | 95 | 61 |
| 2 | 2C | E7 | CA | A9 |
| 3 | FF | 9B | FB | 8A |

**8. Round 2 AddRoundKey (⊕ K2) = ciphertext**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | 11 | E2 | E5 | 0C |
| 1 | 7F | 2F | 0E | 51 |
| 2 | E3 | 5A | 0F | 1A |
| 3 | F4 | 6A | FB | 74 |

Spot check of MixColumns column 0 of step 4 (input 63 53 E0 8C): 5F 72 64 15 → 5F 72 64 15 ✓.

**Ciphertext state:**

```
11 E2 E5 0C
7F 2F 0E 51
E3 5A 0F 1A
F4 6A FB 74
```

### Q6 — Reduced two-round AES decryption
![Q6 snapshot](assets/task7/q06.png)

Input ciphertext (it equals the Q5 output):

```
11 E2 E5 0C
7F 2F 0E 51
E3 5A 0F 1A
F4 6A FB 74
```
Inverse MixColumns uses the matrix [0E 0B 0D 09 / 09 0E 0B 0D / 0D 09 0E 0B / 0B 0D 09 0E]; inverse S-box from Appendix B; inverse ShiftRows rotates row r right by r.

**1. AddRoundKey K2**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | A7 | 86 | 5B | 64 |
| 1 | ED | 12 | 95 | 61 |
| 2 | 2C | E7 | CA | A9 |
| 3 | FF | 9B | FB | 8A |

**2. Inverse ShiftRows**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | A7 | 86 | 5B | 64 |
| 1 | 61 | ED | 12 | 95 |
| 2 | CA | A9 | 2C | E7 |
| 3 | 9B | FB | 8A | FF |

**3. Inverse SubBytes**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | 89 | DC | 57 | 8C |
| 1 | D8 | 53 | 39 | AD |
| 2 | 10 | B7 | 42 | B0 |
| 3 | E8 | 63 | CF | 7D |

**4. AddRoundKey K1**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | 5F | 0E | 8D | 5A |
| 1 | 72 | FC | 9F | 06 |
| 2 | 64 | C5 | 3A | C6 |
| 3 | 15 | 99 | 3E | 83 |

**5. Inverse MixColumns**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | 63 | 59 | E5 | 75 |
| 1 | 53 | A8 | DA | 6E |
| 2 | E0 | D5 | 7E | DB |
| 3 | 8C | 8A | 57 | D9 |

**6. Inverse ShiftRows**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | 63 | 59 | E5 | 75 |
| 1 | 6E | 53 | A8 | DA |
| 2 | 7E | DB | E0 | D5 |
| 3 | 8A | 57 | D9 | 8C |

**7. Inverse SubBytes**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | 00 | 15 | 2A | 3F |
| 1 | 45 | 50 | 6F | 7A |
| 2 | 8A | 9F | A0 | B5 |
| 3 | CF | DA | E5 | F0 |

**8. AddRoundKey K0 = plaintext**

| Row | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 0 | 00 | 11 | 22 | 33 |
| 1 | 44 | 55 | 66 | 77 |
| 2 | 88 | 99 | AA | BB |
| 3 | CC | DD | EE | FF |

Worked example (inverse MixColumns, column 0 of step 5, input 5F 72 64 15): 63 53 E0 8C (= 63 53 E0 8C).

**Recovered plaintext state:**

```
00 11 22 33
44 55 66 77
88 99 AA BB
CC DD EE FF
```
= the Q5 input `00 11 22 33 / 44 55 66 77 / 88 99 AA BB / CC DD EE FF` ✓


## Part 3 — Block cipher modes of operation  (toy cipher E_K(x) = D_K(x) = x ⊕ K)

### Q7 — ECB: P = A5, 3C, A5; K = 6F
![Q7 snapshot](assets/task7/q07.png)

| Block | P | C = P ⊕ K | D = C ⊕ K |
|---|---|---|---|
| 1 | A5 | A5 ⊕ 6F = CA | CA ⊕ 6F = A5 |
| 2 | 3C | 3C ⊕ 6F = 53 | 53 ⊕ 6F = 3C |
| 3 | A5 | A5 ⊕ 6F = CA | CA ⊕ 6F = A5 |

**Ciphertext: CA 53 CA; decrypted: A5 3C A5.**

**Repeated blocks:** blocks 1 and 3 are identical (A5) and ECB encrypts each block independently with the same key, so they give identical ciphertext (CA = CA). An eavesdropper learns which plaintext blocks repeat without the key — ECB leaks patterns (the “ECB penguin”) and is unsuitable for structured data.

### Q8 — CBC: P = 35, A7, C2; K = 5A; IV = 1F
![Q8 snapshot](assets/task7/q08.png)

Encrypt: Cᵢ = E_K(Pᵢ ⊕ Cᵢ₋₁), C₀ = IV.

| i | Pᵢ ⊕ Cᵢ₋₁ | Cᵢ = E_K(·) |
|---|---|---|
| 1 | 35 ⊕ 1F = 2A | 2A ⊕ 5A = 70 |
| 2 | A7 ⊕ 70 = D7 | D7 ⊕ 5A = 8D |
| 3 | C2 ⊕ 8D = 4F | 4F ⊕ 5A = 15 |

**Ciphertext: 70 8D 15**

Decrypt: Pᵢ = D_K(Cᵢ) ⊕ Cᵢ₋₁.


| i | D_K(Cᵢ) | Pᵢ |
|---|---|---|
| 1 | 70 ⊕ 5A = 2A | 2A ⊕ 1F = 35 |
| 2 | 8D ⊕ 5A = D7 | D7 ⊕ 70 = A7 |
| 3 | 15 ⊕ 5A = 4F | 4F ⊕ 8D = C2 |

**Recovered: 35 A7 C2 ✓**

### Q9 — CFB and OFB (8-bit feedback): P = 35, A7; K = 5A; IV = 1F
![Q9 snapshot](assets/task7/q09.png)

**CFB:** Cᵢ = Pᵢ ⊕ E_K(Cᵢ₋₁), C₀ = IV. The *ciphertext* is fed back.

| i | keystream E_K(Cᵢ₋₁) | Cᵢ |
|---|---|---|
| 1 | E_K(1F) = 45 | 35 ⊕ 45 = 70 |
| 2 | E_K(70) = 2A | A7 ⊕ 2A = 8D |

**CFB ciphertext: 70 8D**

**OFB:** Oᵢ = E_K(Oᵢ₋₁), O₀ = IV, Cᵢ = Pᵢ ⊕ Oᵢ. The *cipher output* is fed back, independent of the plaintext.

| i | Oᵢ | Cᵢ |
|---|---|---|
| 1 | E_K(1F) = 45 | 35 ⊕ 45 = 70 |
| 2 | E_K(45) = 1F | A7 ⊕ 1F = B8 |

**OFB ciphertext: 70 B8**

**Feedback explained.** In CFB, block 2's keystream depends on C₁ (error/plaintext changes propagate to following blocks, self-synchronizing). In OFB the keystream O₁, O₂, … depends only on key and IV, so identical (K, IV) always gives the same keystream (never reuse an IV) and a bit flip in a ciphertext bit flips only the same plaintext bit.

### Q10 — CTR: P = 4A, B3, 9C; K = 6D; counters 01, 02, 03
![Q10 snapshot](assets/task7/q10.png)

Cᵢ = Pᵢ ⊕ E_K(counterᵢ); decryption applies the identical operation.

| i | counter | keystream E_K(ctr) | Pᵢ | Cᵢ |
|---|---|---|---|---|
| 1 | 01 | 01 ⊕ 6D = 6C | 4A | 4A ⊕ 6C = 26 |
| 2 | 02 | 02 ⊕ 6D = 6F | B3 | B3 ⊕ 6F = DC |
| 3 | 03 | 03 ⊕ 6D = 6E | 9C | 9C ⊕ 6E = F2 |

**Ciphertext: 26 DC F2**

Decrypt: 26 ⊕ 6C = 4A, DC ⊕ 6F = B3, F2 ⊕ 6E = 9C → **4A B3 9C ✓**

**Counter reuse.** If the same (key, counter) is used for two messages, the keystreams are identical, so C ⊕ C′ = P ⊕ P′ — the keystream cancels and the attacker learns the XOR of the plaintexts (crib-dragging recovers both). The counter/nonce must be unique per block for a given key.


## Part 4 — Stream ciphers & RC4

### Q11 — XOR stream cipher
![Q11 snapshot](assets/task7/q11.png)

| Byte | Plaintext | Keystream | Ciphertext = P ⊕ K | Decrypt C ⊕ K |
|---|---|---|---|---|
| 1 | 10110110 | 11001010 | 01111100 | 10110110 |
| 2 | 01101100 | 10100101 | 11001001 | 01101100 |

**Ciphertext: 01111100 11001001** (= 7C C9); XOR with the same keystream returns 10110110 01101100 ✓ (X ⊕ K ⊕ K = X).

### Q12 — Toy RC4 (N = 8), K = [2,5,3], plaintext [1,4,6,3]
![Q12 snapshot](assets/task7/q12.png)

**KSA** (S = [0..7], j = (j + S[i] + K[i mod 3]) mod 8, swap S[i], S[j]):

| i | j update | swap | S after |
|---|---|---|---|
| 0 | (0 + 0 + K[0]=2) mod 8 = 2 | S[0] ↔ S[2] | [2,1,0,3,4,5,6,7] |
| 1 | (2 + 1 + K[1]=5) mod 8 = 0 | S[1] ↔ S[0] | [1,2,0,3,4,5,6,7] |
| 2 | (0 + 0 + K[2]=3) mod 8 = 3 | S[2] ↔ S[3] | [1,2,3,0,4,5,6,7] |
| 3 | (3 + 0 + K[0]=2) mod 8 = 5 | S[3] ↔ S[5] | [1,2,3,5,4,0,6,7] |
| 4 | (5 + 4 + K[1]=5) mod 8 = 6 | S[4] ↔ S[6] | [1,2,3,5,6,0,4,7] |
| 5 | (6 + 0 + K[2]=3) mod 8 = 1 | S[5] ↔ S[1] | [1,0,3,5,6,2,4,7] |
| 6 | (1 + 4 + K[0]=2) mod 8 = 7 | S[6] ↔ S[7] | [1,0,3,5,6,2,7,4] |
| 7 | (7 + 4 + K[1]=5) mod 8 = 0 | S[7] ↔ S[0] | [4,0,3,5,6,2,7,1] |


**PRGA** (i = j = 0 reset; i = i+1, j = j + S[i], swap, output S[(S[i]+S[j]) mod 8]):

| step | i | j | S after swap | index t | z |
|---|---|---|---|---|---|
| 1 | 1 | (0 + 0) mod 8 = 0 | [0,4,3,5,6,2,7,1] | (S[1]+S[0]) mod 8 = 4 | 6 |
| 2 | 2 | (0 + 3) mod 8 = 3 | [0,4,5,3,6,2,7,1] | (S[2]+S[3]) mod 8 = 0 | 0 |
| 3 | 3 | (3 + 3) mod 8 = 6 | [0,4,5,7,6,2,3,1] | (S[3]+S[6]) mod 8 = 2 | 5 |
| 4 | 4 | (6 + 6) mod 8 = 4 | [0,4,5,7,6,2,3,1] | (S[4]+S[4]) mod 8 = 4 | 6 |

Keystream z = **[6, 0, 5, 6]**.


| Symbol | P | z | C = P ⊕ z | C ⊕ z |
|---|---|---|---|---|
| 1 | 1 (001) | 6 (110) | 7 (111) | 1 |
| 2 | 4 (100) | 0 (000) | 4 (100) | 4 |
| 3 | 6 (110) | 5 (101) | 3 (011) | 6 |
| 4 | 3 (011) | 6 (110) | 5 (101) | 3 |

**Ciphertext = [7, 4, 3, 5]; decryption (XOR with the same keystream) gives [1, 4, 6, 3] ✓**


## Part 5 — RSA cryptosystem

### Q13 — RSA: p = 13, q = 19, e = 5, M = 42
![Q13 snapshot](assets/task7/q13.png)

- n = p·q = 13·19 = **247**
- φ(n) = (p−1)(q−1) = 12·18 = **216**
- gcd(e, φ) = gcd(5, 216) = 1 ✓
- d = e⁻¹ mod 216: 216 = 43·5 + 1 → 1 = 216 − 43·5 → d ≡ −43 ≡ **173** (check 5·173 = 865 = 4·216 + 1 ✓)
- **Public key (e, n) = (5, 247)**; **private key (d, n) = (173, 247)**

Encrypt C = M^e mod n = 42⁵ mod 247: 42² = 1764 = 7·247 + 35 → 35; 42⁴ ≡ 35² = 1225 = 4·247 + 237 → 237 (≡ −10); 42⁵ = 42⁴·42 ≡ 237·42 = 9954 = 40·247 + 74 → **74**.

**C = 74**

### Q14 — RSA decryption: C = 74 (d = 173, n = 247)
![Q14 snapshot](assets/task7/q14.png)

173 = 10101101₂ = 128 + 32 + 8 + 4 + 1. Repeated squaring of 74 mod 247:

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 74^(2ᵏ) mod 247 | 74 | 42 | 35 | 237 | 100 | 120 | 74 | 42 |
| bit of 173 (2ᵏ) | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |

M = 74¹²⁸ · 74³² · 74⁸ · 74⁴ · 74¹ = 42 · 120 · 237 · 35 · 74 (mod 247)


| Multiply | Running product mod 247 |
|---|---|
| × 74^(2^0) = 74 | 74 |
| × 74^(2^2) = 35 | 120 |
| × 74^(2^3) = 237 | 35 |
| × 74^(2^5) = 120 | 1 |
| × 74^(2^7) = 42 | 42 |

**M = 42** (recovers the Q13 plaintext 42 ✓)


## Part 6 — Diffie–Hellman key exchange

### Q15 — DH: p = 29, g = 2, a = 5, b = 9
![Q15 snapshot](assets/task7/q15.png)

- Alice: A = gᵃ mod p = 2⁵ = 32 ≡ **3**
- Bob: B = gᵇ mod p = 2⁹ = 512 = 17·29 + 19 ≡ **19**
- Alice's secret: Bᵃ = 19⁵ mod 29: 19² = 361 = 12·29 + 13 → 13; 19⁴ ≡ 13² = 169 = 5·29 + 24 → 24; 19⁵ ≡ 24·19 = 456 = 15·29 + 21 → **21**
- Bob's secret: Aᵇ = 3⁹ mod 29: 3³ = 27 ≡ −2; 3⁹ = (3³)³ ≡ (−2)³ = −8 ≡ **21**

**Public values A = 3, B = 19; shared secret = 21 for both** (= 2⁴⁵ mod 29).

### Q16 — Man-in-the-middle on unauthenticated DH
![Q16 snapshot](assets/task7/q16.png)

Mallory replaces Bob's value by g⁴ toward Alice and Alice's value by g⁷ toward Bob.

- g⁴ = 16, g⁷ = 128 mod 29 = 12.
- Alice computes (g⁴)ᵃ = 16⁵ = 2²⁰ mod 29 = **23**
- Bob computes (g⁷)ᵇ = 12⁹ = 2⁶³ mod 29 = **12**
- Mallory, knowing her exponents 4 and 7 and the real public values, derives both keys: Aᵐ⁴ = 3⁴ = 81 mod 29 = 23 (shared with Alice) and Bᵐ⁷ = 19⁷ mod 29 = 12 (shared with Bob).

Alice and Bob now hold **different secrets (23 ≠ 12)**, each shared with Mallory, who can decrypt, read, modify and re-encrypt all traffic while both sides believe they talk to each other.

**Why authentication is required.** Plain DH only protects against *passive* eavesdroppers: nothing proves whose public value A or B is. The exchange must be authenticated — digital signatures on the DH values (verified with certificates from a trusted CA), a MAC under a pre-shared key, or a password-authenticated protocol (as in TLS, IKE, SSH) — so that a substituted value is detected.


## Part 7 — Cryptographic hash functions

### Q17 — SHA-256 padding of a 56-character message
![Q17 snapshot](assets/task7/q17.png)

- Message length L = 56 chars × 8 = **448 bits**
- Padding rule: L + 1 + k ≡ 448 (mod 512) → 448 + 1 + k ≡ 448 → k ≡ −1 ≡ **511 zero bits** (after the single `1` bit)
- Length field: **64 bits** (value 448 = 0x1C0)
- Total padded length = 448 + 1 + 511 + 64 = **1024 bits** (128 bytes)
- Blocks = 1024 / 512 = **2 blocks**

Note: 448 bits already fill the first block up to the length field position, so the padding spills into a second block.

### Q18 — SHA-256(cat) vs SHA-256(bat): avalanche
![Q18 snapshot](assets/task7/q18.png)

(Both digests were reproduced with `hashlib.sha256` ✓.)

```
cat : 77af778b51abd4a3c51c5ddd97204a9c3ae614ebccb75a606c3b6865aed6744e
bat : ca5bcec12f716f44d9745d349cc80422f0d14cbab09329caf533bef7c2d952eb
XOR : bdf4b94a7edabbe71c6800e90be84ebeca3758517c2473aa9908d6926c0f26a5
```
- Hamming distance = number of 1-bits in the XOR = **129** of 256
- Avalanche = 129/256 × 100 = **50.39 %** (ideal ≈ 50 % = 128 bits) — one changed input letter flips about half of the output.
- Ideal complexities for an n = 256-bit hash: **preimage / second-preimage ≈ 2²⁵⁶** evaluations; **collision ≈ 2¹²⁸** (birthday bound, 2ⁿ/²).


## Part 8 — MAC & HMAC (HMAC-SHA-256, block size 64 bytes)

### Q19 — Key A1B2C3D4E5F6: normalize and compute pads
![Q19 snapshot](assets/task7/q19.png)

The key (6 bytes) is shorter than the 64-byte block, so it is right-padded with zero bytes (no hashing needed): K₀ = K ‖ 00…00 (58 zero bytes).

```
K0         = A1B2C3D4E5F6 + 58×00
ipad       = 36 × 64
opad       = 5C × 64
```
| Byte | K₀ | ⊕ 36 (ipad) | ⊕ 5C (opad) |
|---|---|---|---|
| 0 | A1 | 97 | FD |
| 1 | B2 | 84 | EE |
| 2 | C3 | F5 | 9F |
| 3 | D4 | E2 | 88 |
| 4 | E5 | D3 | B9 |
| 5 | F6 | C0 | AA |
| 6–63 | 00 | 36 | 5C |

**K₀ ⊕ ipad** = `9784f5e2d3c036363636363636363636363636363636363636363636363636363636363636363636363636363636363636363636363636363636363636363636`

**K₀ ⊕ opad** = `fdee9f88b9aa5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c`

HMAC(K, M) = H((K₀ ⊕ opad) ‖ H((K₀ ⊕ ipad) ‖ M)).

### Q20 — HMAC verification for OK and NO
![Q20 snapshot](assets/task7/q20.png)

**Inputs.**

- Inner input (OK) = (K₀ ⊕ ipad) ‖ 4F4B = `9784f5e2d3c0363636363636363636363636363636363636363636363636363636363636363636363636363636363636363636363636363636363636363636364f4b` (66 bytes) → SHA-256 = `afc8c330972192d81b0ad5f472b07cff4f15798bfff43381fd5e1bb46b225a76` (the supplied inner digest ✓ re-derived)
- Outer input (OK) = (K₀ ⊕ opad) ‖ inner digest = `fdee9f88b9aa5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5c5cafc8c330972192d81b0ad5f472b07cff4f15798bfff43381fd5e1bb46b225a76` (96 bytes) → SHA-256 = `fffeadc67e72ec5ce7f666939ca5c86afc8e81a98b13c7100d91d377bcd2ea04`
- Inner input (NO) = (K₀ ⊕ ipad) ‖ 4E4F → inner digest (NO) `79f3ef5953c75d804ff64e5b8256fdf585eb1a5f7696a9e001b3dbf4b5812f31`; outer input (NO) = (K₀ ⊕ opad) ‖ inner digest (NO) → `ec7b6acc1eb4ce861fa08200f4b90fbc512935ea5a961970b8b4b15a7b9555c6`

**Decision.** The transmitted tag is the HMAC of OK, i.e. the *outer* digest `fffe…ea04` (the inner digest is only an intermediate value and is never sent).

| Received message | Recomputed HMAC | Equals received tag fffe…ea04? | Decision |
|---|---|---|---|
| OK (4F4B) | fffeadc6…ea04 | yes | **ACCEPT** — authentic and unmodified |
| NO (4E4F) | ec7b6acc…55c6 | no | **REJECT** — message altered or forged |

Any change in the message changes the inner digest and (by the avalanche effect) the whole tag; without K an attacker cannot compute a matching tag. In practice compare tags in constant time.


## Part 9 — Digital signatures (textbook RSA)

### Q21 — p = 11, q = 23, e = 3, hash h = 17
![Q21 snapshot](assets/task7/q21.png)

- n = 11·23 = **253**; φ(n) = 10·22 = **220**; gcd(3,220) = 1 ✓
- d = 3⁻¹ mod 220: 220 = 73·3 + 1 → d ≡ −73 ≡ **147** (3·147 = 441 = 2·220 + 1 ✓)
- Public key (e, n) = (3, 253); private key (d, n) = (147, 253)
- Signature S = h^d mod n = 17¹⁴⁷ mod 253 = **107** (square-and-multiply; checked by `pow(17,147,253)`)

**S = 107**

### Q22 — Verify S = 107 for h = 17 and h = 21
![Q22 snapshot](assets/task7/q22.png)

Verification: V = Sᵉ mod n = 107³ mod 253: 107² = 11449 = 45·253 + 64 → 64; 107³ ≡ 64·107 = 6848 = 27·253 + 17 → **17**.

| Claimed hash | V = 107³ mod 253 | V = h? | Result |
|---|---|---|---|
| 17 | 17 | yes | **valid** |
| 21 | 17 | no (17 ≠ 21) | **invalid** — signature does not match this message |

So 107 is a valid signature only for the message whose hash is 17; for the message with hash 21 it is rejected, showing integrity protection.


## Part 10 — Key establishment & PKI

### Q23 — Hybrid toy encryption
![Q23 snapshot](assets/task7/q23.png)

RSA public (e, n) = (7, 187), private (d, n) = (23, 187) [187 = 11·17, φ = 160, 7·23 = 161 ≡ 1 ✓]. Session key k = 25, message m = 73.

1. **Encrypt the key with RSA:** C_k = 25⁷ mod 187: 25² = 625 = 3·187 + 64 → 64; 25⁴ ≡ 64² = 4096 = 21·187 + 169 → 169; 25⁷ = 25⁴·25²·25 ≡ 169·64·25: 169·64 = 10816 ≡ 10816 − 57·187 (= 10659) = 157; 157·25 = 3925 = 20·187 + 185 → **185**.
2. **Encrypt the message with XOR:** C_m = 73 ⊕ 25 = 0100 1001 ⊕ 0001 1001 = 0101 0000 = **80** (0x50).
3. **Transmit** (C_k, C_m) = (185, 80).

Recovery:

- k = C_k^d mod n = 185²³ mod 187 = **25** (185 ≡ −2 mod 187, so (−2)²³ = −2²³ = −8388608 ≡ 25 ✓)
- m = C_m ⊕ k = 80 ⊕ 25 = 0101 0000 ⊕ 0001 1001 = 0100 1001 = **73**

**Recovered key 25 and message 73 ✓.** Rationale: RSA (slow, asymmetric) only transports a short session key; the bulk data uses a fast symmetric cipher.

### Q24 — Certificate validation: A, B, C
![Q24 snapshot](assets/task7/q24.png)

| Cert | Trusted CA | Dates | Hostname | Revoked | Signature / constraints | Decision |
|---|---|---|---|---|---|---|
| A | yes | valid | match | no | valid | **ACCEPT** |
| B | yes | **expired** | match | no | valid | **REJECT** |
| C | **no (untrusted)** | valid | match | no | valid | **REJECT** |

- **A — accept.** Every check of the path-validation procedure (RFC 5280) passes: chain to a trusted root, signature verifies, validity period includes now, subject/SAN matches the host, not revoked (CRL/OCSP), and key-usage/basic-constraints are respected.
- **B — reject.** The certificate is outside its notBefore/notAfter window. An expired certificate can no longer be assumed to be monitored for revocation, and its key may have been compromised; the validity period bounds the risk exposure, so the client must refuse it even though everything else is fine.
- **C — reject.** The issuing CA is not in the client's trust store, so the signature cannot be anchored to a trusted root. Anyone can create a CA; trust must originate from a root the relying party already trusts. (Only an out-of-band decision to trust that CA, e.g. importing its root, would change this.)

A certificate is accepted only if **all** checks succeed; a single failure is enough to reject.
