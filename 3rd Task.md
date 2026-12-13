# 3rd Task — Applied Classical Encryption Techniques

> **CSS301 — Cryptography** · Tutorial 3 · 32 worked encryption/decryption exercises
> Source sheet: `CSS301_Tutorial3_No_Answers.pdf`

**Conventions.** A=0 … Z=25, all arithmetic mod 26. Whenever a block cipher needs padding the filler is `X` (the sheet's own ciphertexts in Q28/Q31 contain padding X's). Every result was produced by `scripts/classical.py`; all decryptions come out as readable English, which confirms the keys.



## Part 1 — Caesar cipher  (c = p + k, p = c − k  mod 26)

### Q1 — Encrypt “NETWORK”, k = 5
![Q1 snapshot](assets/task3/q01.png)

| Letter | Value | Encrypt (mod 26) | Result |
|---|---|---|---|
| N | 13 | 13 + 5 = 18 | S |
| E | 4 | 4 + 5 = 9 | J |
| T | 19 | 19 + 5 = 24 | Y |
| W | 22 | 22 + 5 = 27 → 1 | B |
| O | 14 | 14 + 5 = 19 | T |
| R | 17 | 17 + 5 = 22 | W |
| K | 10 | 10 + 5 = 15 | P |

**Ciphertext: `SJYBTWP`**

### Q2 — Encrypt “SECURITY”, k = 11
![Q2 snapshot](assets/task3/q02.png)

| Letter | Value | Encrypt (mod 26) | Result |
|---|---|---|---|
| S | 18 | 18 + 11 = 29 → 3 | D |
| E | 4 | 4 + 11 = 15 | P |
| C | 2 | 2 + 11 = 13 | N |
| U | 20 | 20 + 11 = 31 → 5 | F |
| R | 17 | 17 + 11 = 28 → 2 | C |
| I | 8 | 8 + 11 = 19 | T |
| T | 19 | 19 + 11 = 30 → 4 | E |
| Y | 24 | 24 + 11 = 35 → 9 | J |

**Ciphertext: `DPNFCTEJ`**

### Q3 — Decrypt “KHOORZRUOG”, k = 3
![Q3 snapshot](assets/task3/q03.png)

| Letter | Value | Decrypt (mod 26) | Result |
|---|---|---|---|
| K | 10 | 10 − 3 = 7 | H |
| H | 7 | 7 − 3 = 4 | E |
| O | 14 | 14 − 3 = 11 | L |
| O | 14 | 14 − 3 = 11 | L |
| R | 17 | 17 − 3 = 14 | O |
| Z | 25 | 25 − 3 = 22 | W |
| R | 17 | 17 − 3 = 14 | O |
| U | 20 | 20 − 3 = 17 | R |
| O | 14 | 14 − 3 = 11 | L |
| G | 6 | 6 − 3 = 3 | D |

**Plaintext: `HELLOWORLD`**

### Q4 — Decrypt “HEXEIRGVCTXMSR”, k = 4
![Q4 snapshot](assets/task3/q04.png)

| Letter | Value | Decrypt (mod 26) | Result |
|---|---|---|---|
| H | 7 | 7 − 4 = 3 | D |
| E | 4 | 4 − 4 = 0 | A |
| X | 23 | 23 − 4 = 19 | T |
| E | 4 | 4 − 4 = 0 | A |
| I | 8 | 8 − 4 = 4 | E |
| R | 17 | 17 − 4 = 13 | N |
| G | 6 | 6 − 4 = 2 | C |
| V | 21 | 21 − 4 = 17 | R |
| C | 2 | 2 − 4 = -2 → 24 | Y |
| T | 19 | 19 − 4 = 15 | P |
| X | 23 | 23 − 4 = 19 | T |
| M | 12 | 12 − 4 = 8 | I |
| S | 18 | 18 − 4 = 14 | O |
| R | 17 | 17 − 4 = 13 | N |

**Plaintext: `DATAENCRYPTION`**


## Part 2 — Monoalphabetic substitution (keyword alphabet)

Cipher alphabet = keyword (repeated letters removed) followed by the unused letters in order. Encryption maps the top row to the bottom row; decryption maps bottom → top.

### Q5 — Encrypt “COMPUTER”, keyword CIPHER
![Q5 snapshot](assets/task3/q05.png)

```
Plain : ABCDEFGHIJKLMNOPQRSTUVWXYZ
Cipher: CIPHERABDFGJKLMNOQSTUVWXYZ
```
| Input | Output |
|---|---|
| C | P |
| O | M |
| M | K |
| P | N |
| U | U |
| T | T |
| E | E |
| R | Q |

**Ciphertext: `PMKNUTEQ`**

### Q6 — Encrypt “FIREWALL”, keyword SECURITY
![Q6 snapshot](assets/task3/q06.png)

```
Plain : ABCDEFGHIJKLMNOPQRSTUVWXYZ
Cipher: SECURITYABDFGHJKLMNOPQVWXZ
```
| Input | Output |
|---|---|
| F | I |
| I | A |
| R | M |
| E | R |
| W | V |
| A | S |
| L | F |
| L | F |

**Ciphertext: `IAMRVSFF`**

### Q7 — Decrypt “LKPPUJNW”, keyword KEYWORD
![Q7 snapshot](assets/task3/q07.png)

```
Plain : ABCDEFGHIJKLMNOPQRSTUVWXYZ
Cipher: KEYWORDABCFGHIJLMNPQSTUVXZ
```
| Input | Output |
|---|---|
| L | P |
| K | A |
| P | S |
| P | S |
| U | W |
| J | O |
| N | R |
| W | D |

**Plaintext: `PASSWORD`**

### Q8 — Decrypt “JIQVKOFPITSODQY”, keyword MATRIX
![Q8 snapshot](assets/task3/q08.png)

```
Plain : ABCDEFGHIJKLMNOPQRSTUVWXYZ
Cipher: MATRIXBCDEFGHJKLNOPQSUVWYZ
```
| Input | Output |
|---|---|
| J | N |
| I | E |
| Q | T |
| V | W |
| K | O |
| O | R |
| F | K |
| P | S |
| I | E |
| T | C |
| S | U |
| O | R |
| D | I |
| Q | T |
| Y | Y |

**Plaintext: `NETWORKSECURITY`**


## Part 3 — Affine cipher  (c = a·p + b,  p = a⁻¹(c − b)  mod 26)

### Q9 — Encrypt “DEFEND”, a = 5, b = 8
![Q9 snapshot](assets/task3/q09.png)

gcd(5,26) = 1, so the key is valid.

| p | x | a·x + b | mod 26 | c |
|---|---|---|---|---|
| D | 3 | 5·3 + 8 = 23 | 23 | X |
| E | 4 | 5·4 + 8 = 28 | 2 | C |
| F | 5 | 5·5 + 8 = 33 | 7 | H |
| E | 4 | 5·4 + 8 = 28 | 2 | C |
| N | 13 | 5·13 + 8 = 73 | 21 | V |
| D | 3 | 5·3 + 8 = 23 | 23 | X |

**Ciphertext: `XCHCVX`**

### Q10 — Encrypt “CRYPTO”, a = 7, b = 3
![Q10 snapshot](assets/task3/q10.png)

gcd(7,26) = 1, so the key is valid.

| p | x | a·x + b | mod 26 | c |
|---|---|---|---|---|
| C | 2 | 7·2 + 3 = 17 | 17 | R |
| R | 17 | 7·17 + 3 = 122 | 18 | S |
| Y | 24 | 7·24 + 3 = 171 | 15 | P |
| P | 15 | 7·15 + 3 = 108 | 4 | E |
| T | 19 | 7·19 + 3 = 136 | 6 | G |
| O | 14 | 7·14 + 3 = 101 | 23 | X |

**Ciphertext: `RSPEGX`**

### Q11 — Decrypt “RCLLA”, a = 5, b = 8
![Q11 snapshot](assets/task3/q11.png)

gcd(5,26) = 1 and 5·21 = 105 = 4·26 + 1, so **a⁻¹ = 21**.

| c | y | a⁻¹(y − b) | mod 26 | p |
|---|---|---|---|---|
| R | 17 | 21·(17 − 8) = 189 | 7 | H |
| C | 2 | 21·(2 − 8) = -126 | 4 | E |
| L | 11 | 21·(11 − 8) = 63 | 11 | L |
| L | 11 | 21·(11 − 8) = 63 | 11 | L |
| A | 0 | 21·(0 − 8) = -168 | 14 | O |

**Plaintext: `HELLO`**

### Q12 — Decrypt “WYCLYHIYWWGUY”, a = 11, b = 6
![Q12 snapshot](assets/task3/q12.png)

gcd(11,26) = 1 and 11·19 = 209 = 8·26 + 1, so **a⁻¹ = 19**.

| c | y | a⁻¹(y − b) | mod 26 | p |
|---|---|---|---|---|
| W | 22 | 19·(22 − 6) = 304 | 18 | S |
| Y | 24 | 19·(24 − 6) = 342 | 4 | E |
| C | 2 | 19·(2 − 6) = -76 | 2 | C |
| L | 11 | 19·(11 − 6) = 95 | 17 | R |
| Y | 24 | 19·(24 − 6) = 342 | 4 | E |
| H | 7 | 19·(7 − 6) = 19 | 19 | T |
| I | 8 | 19·(8 − 6) = 38 | 12 | M |
| Y | 24 | 19·(24 − 6) = 342 | 4 | E |
| W | 22 | 19·(22 − 6) = 304 | 18 | S |
| W | 22 | 19·(22 − 6) = 304 | 18 | S |
| G | 6 | 19·(6 − 6) = 0 | 0 | A |
| U | 20 | 19·(20 − 6) = 266 | 6 | G |
| Y | 24 | 19·(24 − 6) = 342 | 4 | E |

**Plaintext: `SECRETMESSAGE`**


## Part 4 — Playfair cipher

Rules: I/J share a cell; identical letters in a pair are split with `X`; odd length is padded with `X`. Same row → letter to the right, same column → letter below, otherwise rectangle corners (same row, other column). Decryption reverses the shifts.

### Q13 — Encrypt “HIDEGOLD”, keyword MONARCHY
![Q13 snapshot](assets/task3/q13.png)

```
M O N A R
C H Y B D
E F G I K
L P Q S T
U V W X Z
```

Digraphs: `HI DE GO LD`

| Pair | Rule | Result |
|---|---|---|
| HI | rectangle | BF |
| DE | rectangle | CK |
| GO | rectangle | FN |
| LD | rectangle | TC |

**Ciphertext: `BFCKFNTC`**

### Q14 — Encrypt “BALLOON”, keyword SECURITY
![Q14 snapshot](assets/task3/q14.png)

```
S E C U R
I T Y A B
D F G H K
L M N O P
Q V W X Z
```

Digraphs: `BA LX LO ON`

| Pair | Rule | Result |
|---|---|---|
| BA | row | IB |
| LX | rectangle | OQ |
| LO | row | MP |
| ON | row | PO |

**Ciphertext: `IBOQMPPO`**

### Q15 — Decrypt “GATLMZCLRQ”, keyword MONARCHY
![Q15 snapshot](assets/task3/q15.png)

```
M O N A R
C H Y B D
E F G I K
L P Q S T
U V W X Z
```

| Pair | Rule | Result |
|---|---|---|
| GA | rectangle | IN |
| TL | row | ST |
| MZ | rectangle | RU |
| CL | column | ME |
| RQ | rectangle | NT |

Plaintext (with fillers): `INSTRUMENT` → **INSTRUMENT**

**Plaintext: `INSTRUMENT`**

### Q16 — Decrypt “EBIMQMGHVRCZ”, keyword PLAYFAIR
![Q16 snapshot](assets/task3/q16.png)

```
P L A Y F
I R B C D
E G H K M
N O Q S T
U V W X Z
```

| Pair | Rule | Result |
|---|---|---|
| EB | rectangle | HI |
| IM | rectangle | DE |
| QM | rectangle | TH |
| GH | row | EG |
| VR | column | OL |
| CZ | rectangle | DX |

Plaintext (with fillers): `HIDETHEGOLDX` → **HIDE THE GOLD** (trailing `X` is padding)

**Plaintext: `HIDETHEGOLD`**


## Part 5 — Vigenère cipher  (c = p + k, p = c − k, key repeated)

### Q17 — Encrypt “COMPUTER”, keyword KEY
![Q17 snapshot](assets/task3/q17.png)

| In | x | Key | k | Calc (mod 26) | Out |
|---|---|---|---|---|---|
| C | 2 | K | 10 | 2 + 10 = 12 | M |
| O | 14 | E | 4 | 14 + 4 = 18 | S |
| M | 12 | Y | 24 | 12 + 24 = 36 | K |
| P | 15 | K | 10 | 15 + 10 = 25 | Z |
| U | 20 | E | 4 | 20 + 4 = 24 | Y |
| T | 19 | Y | 24 | 19 + 24 = 43 | R |
| E | 4 | K | 10 | 4 + 10 = 14 | O |
| R | 17 | E | 4 | 17 + 4 = 21 | V |

**Ciphertext: `MSKZYROV`**

### Q18 — Encrypt “SECUREDATA”, keyword LOCK
![Q18 snapshot](assets/task3/q18.png)

| In | x | Key | k | Calc (mod 26) | Out |
|---|---|---|---|---|---|
| S | 18 | L | 11 | 18 + 11 = 29 | D |
| E | 4 | O | 14 | 4 + 14 = 18 | S |
| C | 2 | C | 2 | 2 + 2 = 4 | E |
| U | 20 | K | 10 | 20 + 10 = 30 | E |
| R | 17 | L | 11 | 17 + 11 = 28 | C |
| E | 4 | O | 14 | 4 + 14 = 18 | S |
| D | 3 | C | 2 | 3 + 2 = 5 | F |
| A | 0 | K | 10 | 0 + 10 = 10 | K |
| T | 19 | L | 11 | 19 + 11 = 30 | E |
| A | 0 | O | 14 | 0 + 14 = 14 | O |

**Ciphertext: `DSEECSFKEO`**

### Q19 — Decrypt “LXFOPVEFRNHR”, keyword LEMON
![Q19 snapshot](assets/task3/q19.png)

| In | x | Key | k | Calc (mod 26) | Out |
|---|---|---|---|---|---|
| L | 11 | L | 11 | 11 − 11 = 0 | A |
| X | 23 | E | 4 | 23 − 4 = 19 | T |
| F | 5 | M | 12 | 5 − 12 = -7 | T |
| O | 14 | O | 14 | 14 − 14 = 0 | A |
| P | 15 | N | 13 | 15 − 13 = 2 | C |
| V | 21 | L | 11 | 21 − 11 = 10 | K |
| E | 4 | E | 4 | 4 − 4 = 0 | A |
| F | 5 | M | 12 | 5 − 12 = -7 | T |
| R | 17 | O | 14 | 17 − 14 = 3 | D |
| N | 13 | N | 13 | 13 − 13 = 0 | A |
| H | 7 | L | 11 | 7 − 11 = -4 | W |
| R | 17 | E | 4 | 17 − 4 = 13 | N |

**Plaintext: `ATTACKATDAWN`**

### Q20 — Decrypt “MSKZYROVLOXUYVI”, keyword KEY
![Q20 snapshot](assets/task3/q20.png)

| In | x | Key | k | Calc (mod 26) | Out |
|---|---|---|---|---|---|
| M | 12 | K | 10 | 12 − 10 = 2 | C |
| S | 18 | E | 4 | 18 − 4 = 14 | O |
| K | 10 | Y | 24 | 10 − 24 = -14 | M |
| Z | 25 | K | 10 | 25 − 10 = 15 | P |
| Y | 24 | E | 4 | 24 − 4 = 20 | U |
| R | 17 | Y | 24 | 17 − 24 = -7 | T |
| O | 14 | K | 10 | 14 − 10 = 4 | E |
| V | 21 | E | 4 | 21 − 4 = 17 | R |
| L | 11 | Y | 24 | 11 − 24 = -13 | N |
| O | 14 | K | 10 | 14 − 10 = 4 | E |
| X | 23 | E | 4 | 23 − 4 = 19 | T |
| U | 20 | Y | 24 | 20 − 24 = -4 | W |
| Y | 24 | K | 10 | 24 − 10 = 14 | O |
| V | 21 | E | 4 | 21 − 4 = 17 | R |
| I | 8 | Y | 24 | 8 − 24 = -16 | K |

**Plaintext: `COMPUTERNETWORK`**


## Part 6 — Rail Fence cipher

### Q21 — Encrypt “DEFENDTHEWALL”, depth 3
![Q21 snapshot](assets/task3/q21.png)

```
D...N...E...L
.E.E.D.H.W.L.
..F...T...A..
```
Rails read top to bottom: `DNEL` + `EEDHWL` + `FTA`

**Ciphertext: `DNELEEDHWLFTA`**

### Q22 — Encrypt “ENCRYPTMESSAGE”, depth 4
![Q22 snapshot](assets/task3/q22.png)

```
E.....T.....G.
.N...P.M...A.E
..C.Y...E.S...
...R.....S....
```
Rails read top to bottom: `ETG` + `NPMAE` + `CYES` + `RS`

**Ciphertext: `ETGNPMAECYESRS`**

### Q23 — Decrypt “WECRERDSOEEAIVD”, depth 3
![Q23 snapshot](assets/task3/q23.png)

Rail lengths from the zig-zag pattern: [4, 7, 4] → rails `WECR | ERDSOEE | AIVD`. Refill the zig-zag:

```
W...E...C...R..
.E.R.D.S.O.E.E.
..A...I...V...D
```
Reading along the zig-zag: `WEAREDISCOVERED`

**Plaintext: `WEAREDISCOVERED`** (“WE ARE DISCOVERED”)

### Q24 — Decrypt “ECYTOIFNNRPINSU”, depth 2
![Q24 snapshot](assets/task3/q24.png)

Rail lengths from the zig-zag pattern: [8, 7] → rails `ECYTOIFN | NRPINSU`. Refill the zig-zag:

```
E.C.Y.T.O.I.F.N
.N.R.P.I.N.S.U.
```
Reading along the zig-zag: `ENCRYPTIONISFUN`

**Plaintext: `ENCRYPTIONISFUN`** (“ENCRYPTION IS FUN”)


## Part 7 — Row transposition cipher

Write the text row-wise under the keyword, number the columns by the alphabetical rank of the key letters, and read the columns in rank order 1, 2, 3 … (padding the last row with `X`).

### Q25 — Encrypt “SECURECOMMUNICATION”, keyword ZEBRAS
![Q25 snapshot](assets/task3/q25.png)

```
Z E B R A S
6 3 2 4 1 5
S E C U R E
C O M M U N
I C A T I O
N X X X X X
```
Columns in rank order: col5=`RUIX` + col3=`CMAX` + col2=`EOCX` + col4=`UMTX` + col6=`ENOX` + col1=`SCIN`

**Ciphertext: `RUIXCMAXEOCXUMTXENOXSCIN`**

### Q26 — Encrypt “ATTACKATDAWN”, keyword CARGO
![Q26 snapshot](assets/task3/q26.png)

```
C A R G O
2 1 5 3 4
A T T A C
K A T D A
W N X X X
```
Columns in rank order: col2=`TAN` + col1=`AKW` + col4=`ADX` + col5=`CAX` + col3=`TTX`

**Ciphertext: `TANAKWADXCAXTTX`**

### Q27 — Decrypt “ENTOMOENMAET”, keyword STRIPE
![Q27 snapshot](assets/task3/q27.png)

12 letters / 6 columns = 2 rows. Split into columns, assign them to ranks 1…6: rank 1 (col 6) = `EN`, rank 2 (col 4) = `TO`, rank 3 (col 5) = `MO`, rank 4 (col 3) = `EN`, rank 5 (col 1) = `MA`, rank 6 (col 2) = `ET`.

```
S T R I P E
5 6 4 2 3 1
M E E T M E
A T N O O N
```
Reading row by row: `MEETMEATNOON` → **MEET ME AT NOON**

**Plaintext: `MEETMEATNOON`**

### Q28 — Decrypt “ETSLDDALEEWXNEAXFHTX”, keyword CARGO
![Q28 snapshot](assets/task3/q28.png)

20 letters / 5 columns = 4 rows. Split into columns, assign them to ranks 1…5: rank 1 (col 2) = `ETSL`, rank 2 (col 1) = `DDAL`, rank 3 (col 4) = `EEWX`, rank 4 (col 5) = `NEAX`, rank 5 (col 3) = `FHTX`.

```
C A R G O
2 1 5 3 4
D E F E N
D T H E E
A S T W A
L L X X X
```
Reading row by row: `DEFENDTHEEASTWALLXXX` → **DEFEND THE EAST WALL** (+ padding `XXX`)

**Plaintext: `DEFENDTHEEASTWALLXXX`**


## Part 8 — Double transposition (apply K1 then K2; decrypt with K2⁻¹ then K1⁻¹)

### Q29 — Encrypt “ATTACKATDAWN”, K1 = ZEBRAS, K2 = STRIPE
![Q29 snapshot](assets/task3/q29.png)

**Stage 1 — ZEBRAS**

```
Z E B R A S
6 3 2 4 1 5
A T T A C K
A T D A W N
```
Result: `CWTDTTAAKNAA`

**Stage 2 — STRIPE** applied to `CWTDTTAAKNAA`

```
S T R I P E
5 6 4 2 3 1
C W T D T T
A A K N A A
```
**Ciphertext: `TADNTATKCAWA`**

### Q30 — Encrypt “SENDREINFORCEMENTS”, K1 = STRIPE, K2 = ZEBRAS
![Q30 snapshot](assets/task3/q30.png)

**Stage 1 — STRIPE**

```
S T R I P E
5 6 4 2 3 1
S E N D R E
I N F O R C
E M E N T S
```
Result: `ECSDONRRTNFESIEENM`

**Stage 2 — ZEBRAS** applied to `ECSDONRRTNFESIEENM`

```
Z E B R A S
6 3 2 4 1 5
E C S D O N
R R T N F E
S I E E N M
```
**Ciphertext: `OFNSTECRIDNENEMERS`**

### Q31 — Decrypt “GEHXXETATUCEXXXERS”, K1 = STRIPE, K2 = ZEBRAS
![Q31 snapshot](assets/task3/q31.png)

**Undo stage 2 (ZEBRAS)** — 3 rows × 6 columns

```
Z E B R A S
6 3 2 4 1 5
E T X U G X
R A X C E X
S T E E H X
```
Intermediate: `ETXUGXRAXCEXSTEEHX`

**Undo stage 1 (STRIPE)**

```
S T R I P E
5 6 4 2 3 1
S E C U R E
T H E G A T
E X X X X X
```
**Plaintext: `SECURETHEGATEXXXXX`** (“SECURE THE GATE” + padding)

### Q32 — Decrypt “HTITAAMIAXGXCTKDTN”, K1 = ZEBRAS, K2 = STRIPE
![Q32 snapshot](assets/task3/q32.png)

**Undo stage 2 (STRIPE)** — 3 rows × 6 columns

```
S T R I P E
5 6 4 2 3 1
C D X T M H
T T G A I T
K N X A A I
```
Intermediate: `CDXTMHTTGAITKNXAAI`

**Undo stage 1 (ZEBRAS)**

```
Z E B R A S
6 3 2 4 1 5
A T T A C K
A T M I D N
I G H T X X
```
**Plaintext: `ATTACKATMIDNIGHTXX`** (“ATTACK AT MIDNIGHT” + padding)
