# 2nd Task — Classical Encryption Techniques (Lecture 2 MCQs)

> **CSS301 — Cryptography** · Tutorial Sheet — Lecture 2: Classical Encryption Techniques · 103 multiple-choice questions
> Source sheet: `CSS301_Lecture2_Tutorial_MCQs_No_Answers.pdf`


Each question is shown as a snapshot, followed by the correct option and the reasoning. Items that need a calculation (Q29, Q30, Q62, Q69, Q82) were recomputed with `scripts/classical.py`.

## Answer key

- **Q1-10:** `A` `B` `A` `B` `C` `A` `B` `A` `B` `A`
- **Q11-20:** `A` `B` `B` `C` `B` `B` `A` `C` `A` `B`
- **Q21-30:** `B` `A` `A` `A` `C` `A` `B` `C` `A` `B`
- **Q31-40:** `B` `B` `C` `A` `C` `A` `A` `C` `A` `A`
- **Q41-50:** `A` `A` `A` `A` `A` `A` `A` `B` `C` `A`
- **Q51-60:** `B` `B` `A` `A` `A` `B` `B` `A` `A` `A`
- **Q61-70:** `A` `A` `B` `A` `A` `A` `A` `A` `A` `A`
- **Q71-80:** `A` `A` `A` `A` `B` `A` `A` `A` `A` `A`
- **Q81-90:** `A` `A` `A` `A` `A` `A` `A` `A` `A` `A`
- **Q91-100:** `A` `A` `A` `C` `A` `A` `A` `A` `A` `A`
- **Q101-103:** `A` `A` `A`

## Part 1 Classical to Modern Security

### Q1
![Q1 snapshot](assets/task2/q01.png)

**Answer: A** — Classical ciphers worked directly on alphabet characters.

### Q2
![Q2 snapshot](assets/task2/q02.png)

**Answer: B** — Confusion obscures the relationship between plaintext/key and ciphertext (substitution); diffusion spreads plaintext statistics (permutation). *Wording note:* Q3-Q4 pair substitution with confusion and transposition with diffusion, so the lecture treats confusion as the 'obscuring' primitive.

### Q3
![Q3 snapshot](assets/task2/q03.png)

**Answer: A** — Substitution -> confusion.

### Q4
![Q4 snapshot](assets/task2/q04.png)

**Answer: B** — Transposition -> diffusion (spreads plaintext structure).

### Q5
![Q5 snapshot](assets/task2/q05.png)

**Answer: C** — Kerckhoffs: everything may be public except the secret key.

### Q6
![Q6 snapshot](assets/task2/q06.png)

**Answer: A** — DES/AES inherit substitution and transposition (S-boxes and permutations/diffusion layers).


## Part 2 Symmetric Cipher Model

### Q7
![Q7 snapshot](assets/task2/q07.png)

**Answer: B** — A symmetric cipher uses one shared secret key.

### Q8
![Q8 snapshot](assets/task2/q08.png)

**Answer: A** — Plaintext X = the original intelligible message.

### Q9
![Q9 snapshot](assets/task2/q09.png)

**Answer: B** — Ciphertext Y = scrambled output sent over an insecure channel.

### Q10
![Q10 snapshot](assets/task2/q10.png)

**Answer: A** — Encryption: Y = E_K(X).

### Q11
![Q11 snapshot](assets/task2/q11.png)

**Answer: A** — Decryption: X = D_K(Y).

### Q12
![Q12 snapshot](assets/task2/q12.png)

**Answer: B** — A strong cipher stays secure even if the algorithm and ciphertext are known (only K is secret).

### Q13
![Q13 snapshot](assets/task2/q13.png)

**Answer: B** — The model needs secure key generation and distribution.

### Q14
![Q14 snapshot](assets/task2/q14.png)

**Answer: C** — Eve is the eavesdropper who intercepts the ciphertext.

### Q15
![Q15 snapshot](assets/task2/q15.png)

**Answer: B** — Bob computes X = D_K(Y).


## Part 3 Cryptanalysis, Brute Force & Attack Models

### Q16
![Q16 snapshot](assets/task2/q16.png)

**Answer: B** — Cryptanalysis exploits structure, mathematics and statistical non-randomness.

### Q17
![Q17 snapshot](assets/task2/q17.png)

**Answer: A** — Brute force tries every candidate key.

### Q18
![Q18 snapshot](assets/task2/q18.png)

**Answer: C** — On average half of the keyspace is searched.

### Q19
![Q19 snapshot](assets/task2/q19.png)

**Answer: A** — A sufficiently large keyspace defeats brute force.

### Q20
![Q20 snapshot](assets/task2/q20.png)

**Answer: B** — Ciphertext-only: attacker has the algorithm and intercepted ciphertext.

### Q21
![Q21 snapshot](assets/task2/q21.png)

**Answer: B** — Known-plaintext: one or more plaintext-ciphertext pairs.

### Q22
![Q22 snapshot](assets/task2/q22.png)

**Answer: A** — Chosen-plaintext: attacker picks plaintexts and obtains their ciphertexts.

### Q23
![Q23 snapshot](assets/task2/q23.png)

**Answer: A** — Chosen-ciphertext: attacker submits chosen ciphertexts to a decryption oracle.


## Part 4 Caesar Cipher & Modular Shift

### Q24
![Q24 snapshot](assets/task2/q24.png)

**Answer: A** — A = 0 in the lecture mapping (A..Z = 0..25).

### Q25
![Q25 snapshot](assets/task2/q25.png)

**Answer: C** — Z = 25.

### Q26
![Q26 snapshot](assets/task2/q26.png)

**Answer: A** — Caesar encryption: c = (p + k) mod 26.

### Q27
![Q27 snapshot](assets/task2/q27.png)

**Answer: B** — Caesar decryption: p = (c - k) mod 26.

### Q28
![Q28 snapshot](assets/task2/q28.png)

**Answer: C** — Caesar historically used k = 3.

### Q29
![Q29 snapshot](assets/task2/q29.png)

**Answer: A** — S E C U R E = 18 4 2 20 17 4; +3 -> 21 7 5 23 20 7 = V H F X U H.

### Q30
![Q30 snapshot](assets/task2/q30.png)

**Answer: B** — Subtract 3: V H F X U H -> S E C U R E.

### Q31
![Q31 snapshot](assets/task2/q31.png)

**Answer: B** — Add 26 to a negative residue to get the equivalent value in 0..25.

### Q32
![Q32 snapshot](assets/task2/q32.png)

**Answer: B** — 26 keys (0..25) minus identity k = 0 leaves 25 non-trivial keys.

### Q33
![Q33 snapshot](assets/task2/q33.png)

**Answer: C** — KHOOR - 3 = HELLO, so k = 3.


## Part 5 Monoalphabetic Substitution & Frequency Analysis

### Q34
![Q34 snapshot](assets/task2/q34.png)

**Answer: A** — A monoalphabetic key is an arbitrary permutation of the 26 letters.

### Q35
![Q35 snapshot](assets/task2/q35.png)

**Answer: C** — The keyspace is 26! (about 4 x 10^26).

### Q36
![Q36 snapshot](assets/task2/q36.png)

**Answer: A** — A 1-to-1 mapping preserves language frequency patterns, so frequency analysis works.

### Q37
![Q37 snapshot](assets/task2/q37.png)

**Answer: A** — Letter frequencies are preserved exactly (only relabelled).

### Q38
![Q38 snapshot](assets/task2/q38.png)

**Answer: C** — E is the most frequent English letter.

### Q39
![Q39 snapshot](assets/task2/q39.png)

**Answer: A** — Common digraphs: TH, HE, IN, ER, AN.

### Q40
![Q40 snapshot](assets/task2/q40.png)

**Answer: A** — THE is the most common trigraph.

### Q41
![Q41 snapshot](assets/task2/q41.png)

**Answer: A** — One-letter English words are usually A or I.

### Q42
![Q42 snapshot](assets/task2/q42.png)

**Answer: A** — Frequency analysis starts by counting ciphertext character occurrences.

### Q43
![Q43 snapshot](assets/task2/q43.png)

**Answer: A** — Frequent three-letter ciphertext groups are tested against THE and AND.


## Part 6 Affine Cipher

### Q44
![Q44 snapshot](assets/task2/q44.png)

**Answer: A** — Affine: c = (a*p + b) mod 26.

### Q45
![Q45 snapshot](assets/task2/q45.png)

**Answer: A** — The key is the pair (a, b).

### Q46
![Q46 snapshot](assets/task2/q46.png)

**Answer: A** — a must satisfy gcd(a, 26) = 1.

### Q47
![Q47 snapshot](assets/task2/q47.png)

**Answer: A** — Only then does a have a modular inverse, making decryption possible.

### Q48
![Q48 snapshot](assets/task2/q48.png)

**Answer: B** — phi(26) = 12 valid multipliers: 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25.

### Q49
![Q49 snapshot](assets/task2/q49.png)

**Answer: C** — 12 x 26 = 312 keys.

### Q50
![Q50 snapshot](assets/task2/q50.png)

**Answer: A** — Brute-force 312 keys or solve two linear equations from two known letter pairs.


## Part 7 Playfair Cipher

### Q51
![Q51 snapshot](assets/task2/q51.png)

**Answer: B** — Playfair encrypts digraphs (letter pairs).

### Q52
![Q52 snapshot](assets/task2/q52.png)

**Answer: B** — 5 x 5 matrix.

### Q53
![Q53 snapshot](assets/task2/q53.png)

**Answer: A** — I/J are merged so 25 cells hold the alphabet.

### Q54
![Q54 snapshot](assets/task2/q54.png)

**Answer: A** — The matrix is filled first with the keyword (duplicates removed).

### Q55
![Q55 snapshot](assets/task2/q55.png)

**Answer: A** — Then the unused alphabet letters in order.

### Q56
![Q56 snapshot](assets/task2/q56.png)

**Answer: B** — J is replaced by I.

### Q57
![Q57 snapshot](assets/task2/q57.png)

**Answer: B** — Identical letters in a pair are separated by a filler X.

### Q58
![Q58 snapshot](assets/task2/q58.png)

**Answer: A** — An odd final letter is padded with X.

### Q59
![Q59 snapshot](assets/task2/q59.png)

**Answer: A** — Same row: each letter -> the letter to its right (wrap-around).

### Q60
![Q60 snapshot](assets/task2/q60.png)

**Answer: A** — Same column: each letter -> the letter below (wrap-around).

### Q61
![Q61 snapshot](assets/task2/q61.png)

**Answer: A** — Rectangle: each letter -> same row, other letter's column.

### Q62
![Q62 snapshot](assets/task2/q62.png)

**Answer: A** — IN ST RU ME NT -> GA TL MZ CL RQ = GATLMZCLRQ (matches Task 3, Q15).


## Part 8 Vigenere Cipher & Cryptanalysis

### Q63
![Q63 snapshot](assets/task2/q63.png)

**Answer: B** — Vigenere is polyalphabetic.

### Q64
![Q64 snapshot](assets/task2/q64.png)

**Answer: A** — The keyword period is m (its length).

### Q65
![Q65 snapshot](assets/task2/q65.png)

**Answer: A** — c_i = (p_i + k_(i mod m)) mod 26.

### Q66
![Q66 snapshot](assets/task2/q66.png)

**Answer: A** — p_i = (c_i - k_(i mod m)) mod 26.

### Q67
![Q67 snapshot](assets/task2/q67.png)

**Answer: A** — The same plaintext letter can map to different ciphertext letters by position.

### Q68
![Q68 snapshot](assets/task2/q68.png)

**Answer: A** — Frequencies are flattened toward a uniform distribution.

### Q69
![Q69 snapshot](assets/task2/q69.png)

**Answer: A** — C+L=N, R+U=L, Y+C=A, P+K=Z, T+L=E, O+U=I -> NLAZEI.

### Q70
![Q70 snapshot](assets/task2/q70.png)

**Answer: A** — Kasiski starts by locating repeated ciphertext strings.

### Q71
![Q71 snapshot](assets/task2/q71.png)

**Answer: A** — Distances between repeats tend to be multiples of the key length, so m divides them.

### Q72
![Q72 snapshot](assets/task2/q72.png)

**Answer: A** — With key length m the text splits into m Caesar-like (monoalphabetic) streams.

### Q73
![Q73 snapshot](assets/task2/q73.png)

**Answer: A** — IC = probability that two randomly chosen characters are identical.

### Q74
![Q74 snapshot](assets/task2/q74.png)

**Answer: A** — IC(English) ~ 0.0667.

### Q75
![Q75 snapshot](assets/task2/q75.png)

**Answer: B** — IC(uniform) = 1/26 ~ 0.0385.

### Q76
![Q76 snapshot](assets/task2/q76.png)

**Answer: A** — Friedman's test estimates the Vigenere key length.


## Part 9 Transposition Ciphers

### Q77
![Q77 snapshot](assets/task2/q77.png)

**Answer: A** — Transposition permutes positions without changing letter identities.

### Q78
![Q78 snapshot](assets/task2/q78.png)

**Answer: A** — Single-letter frequencies are preserved exactly.

### Q79
![Q79 snapshot](assets/task2/q79.png)

**Answer: A** — It disperses higher-order n-gram (digraph/trigraph) patterns.

### Q80
![Q80 snapshot](assets/task2/q80.png)

**Answer: A** — Rail fence writes the plaintext diagonally across alternating rails (zig-zag).

### Q81
![Q81 snapshot](assets/task2/q81.png)

**Answer: A** — The ciphertext is read off rail by rail.

### Q82
![Q82 snapshot](assets/task2/q82.png)

**Answer: A** — DEFENDTHEEASTWALL on 3 rails gives DNETL / EEDHESWL / FTAA, read rail by rail = DNETLEEDHESWLFTAA.

### Q83
![Q83 snapshot](assets/task2/q83.png)

**Answer: A** — Row transposition writes the plaintext row-wise into a matrix.

### Q84
![Q84 snapshot](assets/task2/q84.png)

**Answer: A** — Columns are read in the order given by the key permutation.

### Q85
![Q85 snapshot](assets/task2/q85.png)

**Answer: A** — By elimination: VHFXU (Caesar), NLAZE (Vigenere) and GATLM (Playfair) are the outputs of other examples, leaving KELRA as the STRIPE example (the same family as the 'KELRAAATOY' option in Q62).

### Q86
![Q86 snapshot](assets/task2/q86.png)

**Answer: A** — Transposition keeps the letters but changes their positions.


## Part 10 Product Ciphers, Rotor Machines & Enigma

### Q87
![Q87 snapshot](assets/task2/q87.png)

**Answer: A** — A single rectangular transposition leaves predictable periodic spacing of letters.

### Q88
![Q88 snapshot](assets/task2/q88.png)

**Answer: A** — Attackers factor the ciphertext length to guess the matrix dimensions.

### Q89
![Q89 snapshot](assets/task2/q89.png)

**Answer: A** — Double transposition applies two independent permutations in sequence.

### Q90
![Q90 snapshot](assets/task2/q90.png)

**Answer: A** — Double transposition underlies the WWI German ADFGVX cipher.

### Q91
![Q91 snapshot](assets/task2/q91.png)

**Answer: A** — Enigma = polyalphabetic substitution with dynamic physical transpositions (rotors).

### Q92
![Q92 snapshot](assets/task2/q92.png)

**Answer: A** — Each rotor is a 26-element permutation.

### Q93
![Q93 snapshot](assets/task2/q93.png)

**Answer: A** — The fast rotor steps with every keypress (odometer).

### Q94
![Q94 snapshot](assets/task2/q94.png)

**Answer: C** — 26^3 = 17,576 positions before the rotor pattern repeats.

### Q95
![Q95 snapshot](assets/task2/q95.png)

**Answer: A** — The reflector makes the machine self-inverting (same setting encrypts and decrypts).

### Q96
![Q96 snapshot](assets/task2/q96.png)

**Answer: A** — It guarantees no letter encrypts to itself.


## Part 11 Comparison & Final Review

### Q97
![Q97 snapshot](assets/task2/q97.png)

**Answer: A** — Monoalphabetic substitution preserves raw one-letter frequencies.

### Q98
![Q98 snapshot](assets/task2/q98.png)

**Answer: A** — Kasiski and Friedman analysis attack Vigenere.

### Q99
![Q99 snapshot](assets/task2/q99.png)

**Answer: A** — Transposition keeps 1-gram frequencies but disrupts digraphs/trigraphs.

### Q100
![Q100 snapshot](assets/task2/q100.png)

**Answer: A** — Natural-language frequency analysis.

### Q101
![Q101 snapshot](assets/task2/q101.png)

**Answer: A** — Kasiski examination and the Index of Coincidence.

### Q102
![Q102 snapshot](assets/task2/q102.png)

**Answer: A** — Substitution changes character identities.

### Q103
![Q103 snapshot](assets/task2/q103.png)

**Answer: A** — Transposition changes character positions.
