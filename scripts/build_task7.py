import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
import hashlib, hmac
from common import *
from aes_edu import *

o = [header(7, "Modern Cryptographic Algorithms", "Tutorial 7 · 24 numerical, analytical and encryption/decryption exercises", "CSS301_Tutorial7_No_Answers.pdf",
            "\n**Conventions.** AES states are 4×4 matrices written row by row exactly as on the sheet. The reduced two-round AES, toy XOR block cipher (E_K(x) = D_K(x) = x ⊕ K) and toy RC4/RSA examples are educational only. Computations use `scripts/aes_edu.py` and Python's `pow`, `hashlib`, `hmac`; the AES decryption returns the Q5 plaintext, and the SHA-256/HMAC digests supplied by the sheet were re-derived independently and match.\n")]
def sec(t): o.append(f"\n## {t}\n")
def q(n, t): o.append(f"### Q{n} — {t}\n{img(7, n)}\n")
def st(S): return "```\n" + "\n".join(" ".join(f"{v:02X}" for v in r) for r in S) + "\n```"
hx = lambda v: f"{v:02X}"

# ---------------- Part 1 ----------------
sec("Part 1 — Polynomial arithmetic & Galois fields")
def clmul(a, b):
    r = 0
    for i in range(b.bit_length()):
        if b >> i & 1: r ^= a << i
    return r
def poly(v):
    t = [("x^%d" % i if i > 1 else "x" if i == 1 else "1") for i in range(v.bit_length() - 1, -1, -1) if v >> i & 1]
    return " + ".join(t) or "0"
q(1, "A(x) = x⁴+x³+x+1, B(x) = x³+x²+1 over GF(2)")
A_, B_ = 0b11011, 0b01101; add = A_ ^ B_; mul = clmul(A_, B_)
o.append(f"Coefficients mod 2 → A = `{A_:05b}`, B = `{B_:05b}`.\n\n- **A + B** = XOR = `{add:05b}` = **{poly(add)}**\n- **A − B** = A + B in GF(2) (−1 = 1) = **{poly(add)}** (`{add:05b}`)\n- **A × B**: partial products by each term of B (x³, x², 1):\n\n```\nA·x³ = {A_<<3:08b}\nA·x² = {A_<<2:08b}\nA·1  = {A_:08b}\n-----------\nXOR  = {mul:08b}\n```\n\n**A × B = {poly(mul)}** (`{mul:b}`, degree 7, no reduction needed over plain GF(2)[x]).\n")
q(2, "(x³+x+1)(x²+1) in GF(2⁴), m = x⁴+x+1")
A_, B_, M = 0b1011, 0b0101, 0b10011; p = clmul(A_, B_)
o.append(f"Product (before reduction): (x³+x+1)(x²+1) = x⁵ + x³ + x³ + x + x² + 1 → x³ terms cancel → **x⁵ + x² + x + 1** (`{p:b}`).\n\nReduce mod x⁴ + x + 1 (x⁴ ≡ x + 1): x⁵ = x·x⁴ ≡ x(x+1) = x² + x.\n\nx⁵ + x² + x + 1 ≡ (x² + x) + x² + x + 1 = **1**.\n\nSo the product is **1** (`0001`): A and B are multiplicative inverses in GF(2⁴).\n")
assert p == 0b100111

# ---------------- Part 2 ----------------
sec("Part 2 — AES encryption & decryption")
S = parse("19 A0 9A E9 / 3D F4 C6 F8 / E3 E2 8D 48 / BE 2B 2A 08")
q(3, "SubBytes then ShiftRows")
sb = sub(S); sr = shift(sb)
sbtab = table(["Row", "Input → S-box"], [(r, "  ".join(f"{a:02X}→{b:02X}" for a, b in zip(S[r], sb[r]))) for r in range(4)])
o.append("S-box lookup: high nibble = row, low nibble = column of Appendix A.\n\n" + sbtab + "\n\n**After SubBytes**\n\n" + st(sb) + "\n**ShiftRows** (row r rotated left by r bytes)\n\n" + st(sr) + "\n")
q(4, "MixColumns on [D4 BF 5D 30], then AddRoundKey with [A0 FA FE 17]")
col = [0xD4, 0xBF, 0x5D, 0x30]; key = [0xA0, 0xFA, 0xFE, 0x17]
o.append("First the needed multiples in GF(2⁸) (reduce with 1B when the top bit overflows):\n\n" +
         table(["a", "01·a", "02·a", "03·a = 02·a ⊕ a"], [(hx(a), hx(a), hx(xtime(a)), hx(xtime(a) ^ a)) for a in col]) + "\n\n")
res = mix_col(col)
for r, row in enumerate(MIX):
    terms = " ⊕ ".join(f"{hx(gmul(x, c))}" for c, x in zip(row, col))
    o.append(f"- s'{r} = {' · '.join(f'{c:02X}·{hx(x)}' for c, x in zip(row, col))} = {terms} = **{hx(res[r])}**")
o.append(f"\nMixColumns output: **[{' '.join(hx(v) for v in res)}]**\n\nAddRoundKey (XOR): " + ", ".join(f"{hx(a)} ⊕ {hx(b)} = {hx(a^b)}" for a, b in zip(res, key)) + f"\n\n**Result column: [{' '.join(hx(a ^ b) for a, b in zip(res, key))}]**\n")

inp = parse("00 11 22 33 / 44 55 66 77 / 88 99 AA BB / CC DD EE FF")
K0 = parse("00 04 08 0C / 01 05 09 0D / 02 06 0A 0E / 03 07 0B 0F"); K1 = parse("D6 D2 DA D6 / AA AF A6 AB / 74 72 78 76 / FD FA F1 FE"); K2 = parse("B6 64 BE 68 / 92 3D 9B 30 / CF BD C5 B3 / 0B F1 00 FE")
q(5, "Reduced two-round AES encryption")
o.append("Input state:\n\n" + st(inp) + "\nKeys K0, K1, K2 as printed on the sheet.\n")
s0 = addk(inp, K0); s1 = sub(s0); s2 = shift(s1); s3 = mix(s2); s4 = addk(s3, K1); s5 = sub(s4); s6 = shift(s5); s7 = addk(s6, K2)
steps = [("1. Initial AddRoundKey (⊕ K0)", s0), ("2. Round 1 SubBytes", s1), ("3. Round 1 ShiftRows", s2), ("4. Round 1 MixColumns", s3), ("5. Round 1 AddRoundKey (⊕ K1)", s4),
         ("6. Round 2 SubBytes", s5), ("7. Round 2 ShiftRows", s6), ("8. Round 2 AddRoundKey (⊕ K2) = ciphertext", s7)]
for name, M_ in steps:
    o.append(f"**{name}**\n\n" + table(["Row", "C0", "C1", "C2", "C3"], [(r, *[hx(v) for v in M_[r]]) for r in range(4)]) + "\n")
o.append("Spot check of MixColumns column 0 of step 4 (input 63 53 E0 8C): " + " ".join(hx(v) for v in mix_col([0x63, 0x53, 0xE0, 0x8C])) + " → 5F 72 64 15 ✓.\n")
o.append(f"**Ciphertext state:**\n\n" + st(s7) + "\n")
assert fmt(s7) == "11 E2 E5 0C / 7F 2F 0E 51 / E3 5A 0F 1A / F4 6A FB 74"
q(6, "Reduced two-round AES decryption")
ct = parse("11 E2 E5 0C / 7F 2F 0E 51 / E3 5A 0F 1A / F4 6A FB 74")
d1 = addk(ct, K2); d2 = shift(d1, True); d3 = sub(d2, INV); d4 = addk(d3, K1); d5 = mix(d4, IMIX); d6 = shift(d5, True); d7 = sub(d6, INV); d8 = addk(d7, K0)
o.append("Input ciphertext (it equals the Q5 output):\n\n" + st(ct) + "\nInverse MixColumns uses the matrix [0E 0B 0D 09 / 09 0E 0B 0D / 0D 09 0E 0B / 0B 0D 09 0E]; inverse S-box from Appendix B; inverse ShiftRows rotates row r right by r.\n")
for name, M_ in [("1. AddRoundKey K2", d1), ("2. Inverse ShiftRows", d2), ("3. Inverse SubBytes", d3), ("4. AddRoundKey K1", d4), ("5. Inverse MixColumns", d5), ("6. Inverse ShiftRows", d6), ("7. Inverse SubBytes", d7), ("8. AddRoundKey K0 = plaintext", d8)]:
    o.append(f"**{name}**\n\n" + table(["Row", "C0", "C1", "C2", "C3"], [(r, *[hx(v) for v in M_[r]]) for r in range(4)]) + "\n")
o.append("Worked example (inverse MixColumns, column 0 of step 5, input 5F 72 64 15): " + " ".join(hx(v) for v in mix_col([0x5F, 0x72, 0x64, 0x15], IMIX)) + " (= 63 53 E0 8C).\n")
o.append("**Recovered plaintext state:**\n\n" + st(d8) + "\n= the Q5 input `00 11 22 33 / 44 55 66 77 / 88 99 AA BB / CC DD EE FF` ✓\n")
assert fmt(d8) == fmt(inp)

# ---------------- Part 3 ----------------
sec("Part 3 — Block cipher modes of operation  (toy cipher E_K(x) = D_K(x) = x ⊕ K)")
q(7, "ECB: P = A5, 3C, A5; K = 6F")
Pp = [0xA5, 0x3C, 0xA5]; Kk = 0x6F; C_ = [p ^ Kk for p in Pp]
o.append(table(["Block", "P", "C = P ⊕ K", "D = C ⊕ K"], [(i+1, hx(p), f"{hx(p)} ⊕ 6F = {hx(c)}", f"{hx(c)} ⊕ 6F = {hx(c ^ Kk)}") for i, (p, c) in enumerate(zip(Pp, C_))]) +
         f"\n\n**Ciphertext: {' '.join(hx(c) for c in C_)}; decrypted: A5 3C A5.**\n\n**Repeated blocks:** blocks 1 and 3 are identical (A5) and ECB encrypts each block independently with the same key, so they give identical ciphertext (CA = CA). An eavesdropper learns which plaintext blocks repeat without the key — ECB leaks patterns (the “ECB penguin”) and is unsuitable for structured data.\n")
q(8, "CBC: P = 35, A7, C2; K = 5A; IV = 1F")
Pp = [0x35, 0xA7, 0xC2]; Kk = 0x5A; prev = 0x1F; C_ = []; rows = []
for i, p in enumerate(Pp):
    xr = p ^ prev; c = xr ^ Kk; C_.append(c); rows.append((i+1, f"{hx(p)} ⊕ {hx(prev)} = {hx(xr)}", f"{hx(xr)} ⊕ 5A = {hx(c)}")); prev = c
o.append("Encrypt: Cᵢ = E_K(Pᵢ ⊕ Cᵢ₋₁), C₀ = IV.\n\n" + table(["i", "Pᵢ ⊕ Cᵢ₋₁", "Cᵢ = E_K(·)"], rows) + f"\n\n**Ciphertext: {' '.join(hx(c) for c in C_)}**\n\nDecrypt: Pᵢ = D_K(Cᵢ) ⊕ Cᵢ₋₁.\n\n")
prev = 0x1F; rows = []
for i, c in enumerate(C_):
    d = c ^ Kk; p = d ^ prev; rows.append((i+1, f"{hx(c)} ⊕ 5A = {hx(d)}", f"{hx(d)} ⊕ {hx(prev)} = {hx(p)}")); prev = c
o.append(table(["i", "D_K(Cᵢ)", "Pᵢ"], rows) + "\n\n**Recovered: 35 A7 C2 ✓**\n")
q(9, "CFB and OFB (8-bit feedback): P = 35, A7; K = 5A; IV = 1F")
Pp = [0x35, 0xA7]; prev = 0x1F; rows = []; Cc = []
for i, p in enumerate(Pp):
    e = prev ^ Kk; c = p ^ e; Cc.append(c); rows.append((i+1, f"E_K({hx(prev)}) = {hx(e)}", f"{hx(p)} ⊕ {hx(e)} = {hx(c)}")); prev = c
o.append("**CFB:** Cᵢ = Pᵢ ⊕ E_K(Cᵢ₋₁), C₀ = IV. The *ciphertext* is fed back.\n\n" + table(["i", "keystream E_K(Cᵢ₋₁)", "Cᵢ"], rows) + f"\n\n**CFB ciphertext: {' '.join(hx(c) for c in Cc)}**\n")
O = 0x1F; rows = []; Co = []
for i, p in enumerate(Pp):
    Oprev = O; O = O ^ Kk; c = p ^ O; Co.append(c); rows.append((i+1, f"E_K({hx(Oprev)}) = {hx(O)}", f"{hx(p)} ⊕ {hx(O)} = {hx(c)}"))
o.append("**OFB:** Oᵢ = E_K(Oᵢ₋₁), O₀ = IV, Cᵢ = Pᵢ ⊕ Oᵢ. The *cipher output* is fed back, independent of the plaintext.\n\n" + table(["i", "Oᵢ", "Cᵢ"], rows) + f"\n\n**OFB ciphertext: {' '.join(hx(c) for c in Co)}**\n\n**Feedback explained.** In CFB, block 2's keystream depends on C₁ (error/plaintext changes propagate to following blocks, self-synchronizing). In OFB the keystream O₁, O₂, … depends only on key and IV, so identical (K, IV) always gives the same keystream (never reuse an IV) and a bit flip in a ciphertext bit flips only the same plaintext bit.\n")
q(10, "CTR: P = 4A, B3, 9C; K = 6D; counters 01, 02, 03")
Pp = [0x4A, 0xB3, 0x9C]; Kk = 0x6D; ctr = [1, 2, 3]
rows = [(i+1, hx(c), f"{hx(c)} ⊕ 6D = {hx(c ^ Kk)}", hx(p), f"{hx(p)} ⊕ {hx(c ^ Kk)} = {hx(p ^ c ^ Kk)}") for i, (p, c) in enumerate(zip(Pp, ctr))]
Cc = [p ^ c ^ Kk for p, c in zip(Pp, ctr)]
o.append("Cᵢ = Pᵢ ⊕ E_K(counterᵢ); decryption applies the identical operation.\n\n" + table(["i", "counter", "keystream E_K(ctr)", "Pᵢ", "Cᵢ"], rows) +
         f"\n\n**Ciphertext: {' '.join(hx(c) for c in Cc)}**\n\nDecrypt: " + ", ".join(f"{hx(c)} ⊕ {hx(k ^ Kk)} = {hx(c ^ k ^ Kk)}" for c, k in zip(Cc, ctr)) + " → **4A B3 9C ✓**\n\n**Counter reuse.** If the same (key, counter) is used for two messages, the keystreams are identical, so C ⊕ C′ = P ⊕ P′ — the keystream cancels and the attacker learns the XOR of the plaintexts (crib-dragging recovers both). The counter/nonce must be unique per block for a given key.\n")

# ---------------- Part 4 ----------------
sec("Part 4 — Stream ciphers & RC4")
q(11, "XOR stream cipher")
P1, P2, K1_, K2_ = 0b10110110, 0b01101100, 0b11001010, 0b10100101
o.append(table(["Byte", "Plaintext", "Keystream", "Ciphertext = P ⊕ K", "Decrypt C ⊕ K"], [(1, f"{P1:08b}", f"{K1_:08b}", f"{P1^K1_:08b}", f"{P1:08b}"), (2, f"{P2:08b}", f"{K2_:08b}", f"{P2^K2_:08b}", f"{P2:08b}")]) +
         f"\n\n**Ciphertext: {P1^K1_:08b} {P2^K2_:08b}** (= {P1^K1_:02X} {P2^K2_:02X}); XOR with the same keystream returns 10110110 01101100 ✓ (X ⊕ K ⊕ K = X).\n")
q(12, "Toy RC4 (N = 8), K = [2,5,3], plaintext [1,4,6,3]")
Sx = list(range(8)); Kx = [2, 5, 3]; j = 0; ksa = []
for i in range(8):
    j0 = j; j = (j + Sx[i] + Kx[i % 3]) % 8; Sx[i], Sx[j] = Sx[j], Sx[i]
    ksa.append((i, f"({j0} + S[{i}]={Sx[j] if False else ''}".replace("(", "(") , j, Sx[:]))
# redo KSA with explicit arithmetic
Sx = list(range(8)); j = 0; rows = []
for i in range(8):
    si = Sx[i]; j0 = j; j = (j + si + Kx[i % 3]) % 8; Sx[i], Sx[j] = Sx[j], Sx[i]
    rows.append((i, f"({j0} + {si} + K[{i%3}]={Kx[i%3]}) mod 8 = {j}", f"S[{i}] ↔ S[{j}]", "[" + ",".join(map(str, Sx)) + "]"))
o.append("**KSA** (S = [0..7], j = (j + S[i] + K[i mod 3]) mod 8, swap S[i], S[j]):\n\n" + table(["i", "j update", "swap", "S after"], rows) + "\n\n")
Skey = Sx[:]; i = j = 0; z = []; rows = []
for n_ in range(1, 5):
    i = (i + 1) % 8; si = Sx[i]; j0 = j; j = (j + Sx[i]) % 8; Sx[i], Sx[j] = Sx[j], Sx[i]; t = (Sx[i] + Sx[j]) % 8; z.append(Sx[t])
    rows.append((n_, i, f"({j0} + {si}) mod 8 = {j}", "[" + ",".join(map(str, Sx)) + "]", f"(S[{i}]+S[{j}]) mod 8 = {t}", Sx[t]))
o.append("**PRGA** (i = j = 0 reset; i = i+1, j = j + S[i], swap, output S[(S[i]+S[j]) mod 8]):\n\n" + table(["step", "i", "j", "S after swap", "index t", "z"], rows) + f"\n\nKeystream z = **{z}**.\n\n")
Pp = [1, 4, 6, 3]; Cc = [p ^ k for p, k in zip(Pp, z)]
o.append(table(["Symbol", "P", "z", "C = P ⊕ z", "C ⊕ z"], [(n_+1, f"{p} ({p:03b})", f"{k} ({k:03b})", f"{c} ({c:03b})", c ^ k) for n_, (p, k, c) in enumerate(zip(Pp, z, Cc))]) + f"\n\n**Ciphertext = {Cc}; decryption (XOR with the same keystream) gives [1, 4, 6, 3] ✓**\n")
assert z == [6, 0, 5, 6] and Cc == [7, 4, 3, 5]

# ---------------- Part 5 ----------------
sec("Part 5 — RSA cryptosystem")
q(13, "RSA: p = 13, q = 19, e = 5, M = 42")
n = 13 * 19; phi = 12 * 18; d = pow(5, -1, phi)
o.append(f"- n = p·q = 13·19 = **{n}**\n- φ(n) = (p−1)(q−1) = 12·18 = **{phi}**\n- gcd(e, φ) = gcd(5, 216) = 1 ✓\n- d = e⁻¹ mod 216: 216 = 43·5 + 1 → 1 = 216 − 43·5 → d ≡ −43 ≡ **173** (check 5·173 = 865 = 4·216 + 1 ✓)\n- **Public key (e, n) = (5, 247)**; **private key (d, n) = (173, 247)**\n\n" +
         f"Encrypt C = M^e mod n = 42⁵ mod 247: 42² = 1764 = 7·247 + 35 → 35; 42⁴ ≡ 35² = 1225 = 4·247 + 237 → 237 (≡ −10); 42⁵ = 42⁴·42 ≡ 237·42 = 9954 = 40·247 + 74 → **74**.\n\n**C = 74**\n")
q(14, "RSA decryption: C = 74 (d = 173, n = 247)")
rows = []; pw = 74
sq = [74]
for _ in range(7): sq.append(sq[-1] ** 2 % 247)
bits_ = bin(173)[2:]
o.append(f"173 = 10101101₂ = 128 + 32 + 8 + 4 + 1. Repeated squaring of 74 mod 247:\n\n" + table(["k", 0, 1, 2, 3, 4, 5, 6, 7], [("74^(2ᵏ) mod 247", *sq), ("bit of 173 (2ᵏ)", *[(173 >> k) & 1 for k in range(8)])]) +
         f"\n\nM = 74¹²⁸ · 74³² · 74⁸ · 74⁴ · 74¹ = {sq[7]} · {sq[5]} · {sq[3]} · {sq[2]} · {sq[0]} (mod 247)\n\n")
acc = 1; rows = []
for k in (0, 2, 3, 5, 7):
    acc = acc * sq[k] % 247; rows.append((f"× 74^(2^{k}) = {sq[k]}", acc))
o.append(table(["Multiply", "Running product mod 247"], rows) + f"\n\n**M = {acc}** (recovers the Q13 plaintext 42 ✓)\n")
assert acc == 42

# ---------------- Part 6 ----------------
sec("Part 6 — Diffie–Hellman key exchange")
q(15, "DH: p = 29, g = 2, a = 5, b = 9")
Apub = pow(2, 5, 29); Bpub = pow(2, 9, 29)
o.append(f"- Alice: A = gᵃ mod p = 2⁵ = 32 ≡ **{Apub}**\n- Bob: B = gᵇ mod p = 2⁹ = 512 = 17·29 + 19 ≡ **{Bpub}**\n- Alice's secret: Bᵃ = 19⁵ mod 29: 19² = 361 = 12·29 + 13 → 13; 19⁴ ≡ 13² = 169 = 5·29 + 24 → 24; 19⁵ ≡ 24·19 = 456 = 15·29 + 21 → **{pow(Bpub, 5, 29)}**\n- Bob's secret: Aᵇ = 3⁹ mod 29: 3³ = 27 ≡ −2; 3⁹ = (3³)³ ≡ (−2)³ = −8 ≡ **{pow(Apub, 9, 29)}**\n\n**Public values A = 3, B = 19; shared secret = 21 for both** (= 2⁴⁵ mod 29).\n")
q(16, "Man-in-the-middle on unauthenticated DH")
o.append(f"Mallory replaces Bob's value by g⁴ toward Alice and Alice's value by g⁷ toward Bob.\n\n- g⁴ = 16, g⁷ = 128 mod 29 = 12.\n- Alice computes (g⁴)ᵃ = 16⁵ = 2²⁰ mod 29 = **{pow(16, 5, 29)}**\n- Bob computes (g⁷)ᵇ = 12⁹ = 2⁶³ mod 29 = **{pow(12, 9, 29)}**\n- Mallory, knowing her exponents 4 and 7 and the real public values, derives both keys: Aᵐ⁴ = 3⁴ = 81 mod 29 = {pow(3, 4, 29)} (shared with Alice) and Bᵐ⁷ = 19⁷ mod 29 = {pow(19, 7, 29)} (shared with Bob).\n\nAlice and Bob now hold **different secrets (23 ≠ 12)**, each shared with Mallory, who can decrypt, read, modify and re-encrypt all traffic while both sides believe they talk to each other.\n\n**Why authentication is required.** Plain DH only protects against *passive* eavesdroppers: nothing proves whose public value A or B is. The exchange must be authenticated — digital signatures on the DH values (verified with certificates from a trusted CA), a MAC under a pre-shared key, or a password-authenticated protocol (as in TLS, IKE, SSH) — so that a substituted value is detected.\n")
assert (pow(16, 5, 29), pow(12, 9, 29)) == (23, 12) and pow(3, 4, 29) == 23 and pow(19, 7, 29) == 12

# ---------------- Part 7 ----------------
sec("Part 7 — Cryptographic hash functions")
q(17, "SHA-256 padding of a 56-character message")
o.append("- Message length L = 56 chars × 8 = **448 bits**\n- Padding rule: L + 1 + k ≡ 448 (mod 512) → 448 + 1 + k ≡ 448 → k ≡ −1 ≡ **511 zero bits** (after the single `1` bit)\n- Length field: **64 bits** (value 448 = 0x1C0)\n- Total padded length = 448 + 1 + 511 + 64 = **1024 bits** (128 bytes)\n- Blocks = 1024 / 512 = **2 blocks**\n\nNote: 448 bits already fill the first block up to the length field position, so the padding spills into a second block.\n")
q(18, "SHA-256(cat) vs SHA-256(bat): avalanche")
c = bytes.fromhex("77af778b51abd4a3c51c5ddd97204a9c3ae614ebccb75a606c3b6865aed6744e"); b = bytes.fromhex("ca5bcec12f716f44d9745d349cc80422f0d14cbab09329caf533bef7c2d952eb"); x = bytes(u ^ v for u, v in zip(c, b)); hd = sum(bin(v).count("1") for v in x)
assert hashlib.sha256(b"cat").digest() == c and hashlib.sha256(b"bat").digest() == b
o.append(f"(Both digests were reproduced with `hashlib.sha256` ✓.)\n\n```\ncat : {c.hex()}\nbat : {b.hex()}\nXOR : {x.hex()}\n```\n- Hamming distance = number of 1-bits in the XOR = **{hd}** of 256\n- Avalanche = {hd}/256 × 100 = **{hd/256*100:.2f} %** (ideal ≈ 50 % = 128 bits) — one changed input letter flips about half of the output.\n- Ideal complexities for an n = 256-bit hash: **preimage / second-preimage ≈ 2²⁵⁶** evaluations; **collision ≈ 2¹²⁸** (birthday bound, 2ⁿ/²).\n")

# ---------------- Part 8 ----------------
sec("Part 8 — MAC & HMAC (HMAC-SHA-256, block size 64 bytes)")
key = bytes.fromhex("A1B2C3D4E5F6"); K0b = key.ljust(64, b"\0"); ip = bytes(k ^ 0x36 for k in K0b); op = bytes(k ^ 0x5C for k in K0b)
q(19, "Key A1B2C3D4E5F6: normalize and compute pads")
o.append("The key (6 bytes) is shorter than the 64-byte block, so it is right-padded with zero bytes (no hashing needed): K₀ = K ‖ 00…00 (58 zero bytes).\n\n```\nK0         = A1B2C3D4E5F6 + 58×00\nipad       = 36 × 64\nopad       = 5C × 64\n```\n" +
         table(["Byte", "K₀", "⊕ 36 (ipad)", "⊕ 5C (opad)"], [("0", "A1", "97", "FD"), ("1", "B2", "84", "EE"), ("2", "C3", "F5", "9F"), ("3", "D4", "E2", "88"), ("4", "E5", "D3", "B9"), ("5", "F6", "C0", "AA"), ("6–63", "00", "36", "5C")]) +
         f"\n\n**K₀ ⊕ ipad** = `{ip.hex()}`\n\n**K₀ ⊕ opad** = `{op.hex()}`\n\nHMAC(K, M) = H((K₀ ⊕ opad) ‖ H((K₀ ⊕ ipad) ‖ M)).\n")
assert ip.hex().startswith("9784f5e2d3c0") and op.hex().startswith("fdee9f88b9aa")
q(20, "HMAC verification for OK and NO")
inner_ok = hashlib.sha256(ip + b"OK").hexdigest(); outer_ok = hmac.new(key, b"OK", "sha256").hexdigest(); outer_no = hmac.new(key, b"NO", "sha256").hexdigest()
assert inner_ok == "afc8c330972192d81b0ad5f472b07cff4f15798bfff43381fd5e1bb46b225a76"
assert outer_ok == "fffeadc67e72ec5ce7f666939ca5c86afc8e81a98b13c7100d91d377bcd2ea04" and outer_no == "ec7b6acc1eb4ce861fa08200f4b90fbc512935ea5a961970b8b4b15a7b9555c6"
o.append(f"**Inputs.**\n\n- Inner input (OK) = (K₀ ⊕ ipad) ‖ 4F4B = `{ip.hex()}4f4b` (66 bytes) → SHA-256 = `{inner_ok}` (the supplied inner digest ✓ re-derived)\n- Outer input (OK) = (K₀ ⊕ opad) ‖ inner digest = `{op.hex()}{inner_ok}` (96 bytes) → SHA-256 = `{outer_ok}`\n- Inner input (NO) = (K₀ ⊕ ipad) ‖ 4E4F → inner digest (NO) `{hashlib.sha256(ip + b'NO').hexdigest()}`; outer input (NO) = (K₀ ⊕ opad) ‖ inner digest (NO) → `{outer_no}`\n\n**Decision.** The transmitted tag is the HMAC of OK, i.e. the *outer* digest `fffe…ea04` (the inner digest is only an intermediate value and is never sent).\n\n" +
         table(["Received message", "Recomputed HMAC", "Equals received tag fffe…ea04?", "Decision"], [("OK (4F4B)", "fffeadc6…ea04", "yes", "**ACCEPT** — authentic and unmodified"), ("NO (4E4F)", "ec7b6acc…55c6", "no", "**REJECT** — message altered or forged")]) +
         "\n\nAny change in the message changes the inner digest and (by the avalanche effect) the whole tag; without K an attacker cannot compute a matching tag. In practice compare tags in constant time.\n")

# ---------------- Part 9 ----------------
sec("Part 9 — Digital signatures (textbook RSA)")
q(21, "p = 11, q = 23, e = 3, hash h = 17")
n = 253; phi = 220; d = pow(3, -1, phi); S_ = pow(17, d, n)
o.append(f"- n = 11·23 = **253**; φ(n) = 10·22 = **220**; gcd(3,220) = 1 ✓\n- d = 3⁻¹ mod 220: 220 = 73·3 + 1 → d ≡ −73 ≡ **147** (3·147 = 441 = 2·220 + 1 ✓)\n- Public key (e, n) = (3, 253); private key (d, n) = (147, 253)\n- Signature S = h^d mod n = 17¹⁴⁷ mod 253 = **{S_}** (square-and-multiply; checked by `pow(17,147,253)`)\n\n**S = 107**\n")
q(22, "Verify S = 107 for h = 17 and h = 21")
v = pow(107, 3, 253)
o.append(f"Verification: V = Sᵉ mod n = 107³ mod 253: 107² = 11449 = 45·253 + 64 → 64; 107³ ≡ 64·107 = 6848 = 27·253 + 17 → **{v}**.\n\n" + table(["Claimed hash", "V = 107³ mod 253", "V = h?", "Result"], [(17, v, "yes", "**valid**"), (21, v, "no (17 ≠ 21)", "**invalid** — signature does not match this message")]) + "\n\nSo 107 is a valid signature only for the message whose hash is 17; for the message with hash 21 it is rejected, showing integrity protection.\n")
assert v == 17 and S_ == 107

# ---------------- Part 10 ----------------
sec("Part 10 — Key establishment & PKI")
q(23, "Hybrid toy encryption")
Ck = pow(25, 7, 187); Cm = 73 ^ 25
o.append(f"RSA public (e, n) = (7, 187), private (d, n) = (23, 187) [187 = 11·17, φ = 160, 7·23 = 161 ≡ 1 ✓]. Session key k = 25, message m = 73.\n\n1. **Encrypt the key with RSA:** C_k = 25⁷ mod 187: 25² = 625 = 3·187 + 64 → 64; 25⁴ ≡ 64² = 4096 = 21·187 + 169 → 169; 25⁷ = 25⁴·25²·25 ≡ 169·64·25: 169·64 = 10816 ≡ 10816 − 57·187 (= 10659) = 157; 157·25 = 3925 = 20·187 + 185 → **{Ck}**.\n2. **Encrypt the message with XOR:** C_m = 73 ⊕ 25 = 0100 1001 ⊕ 0001 1001 = 0101 0000 = **{Cm}** (0x{Cm:02X}).\n3. **Transmit** (C_k, C_m) = ({Ck}, {Cm}).\n\nRecovery:\n\n- k = C_k^d mod n = 185²³ mod 187 = **{pow(Ck, 23, 187)}** (185 ≡ −2 mod 187, so (−2)²³ = −2²³ = −8388608 ≡ 25 ✓)\n- m = C_m ⊕ k = {Cm} ⊕ 25 = 0101 0000 ⊕ 0001 1001 = 0100 1001 = **{Cm ^ 25}**\n\n**Recovered key 25 and message 73 ✓.** Rationale: RSA (slow, asymmetric) only transports a short session key; the bulk data uses a fast symmetric cipher.\n")
assert Ck == 185 and pow(Ck, 23, 187) == 25 and Cm == 80 and (157 * 25) % 187 == 185 and (169 * 64) % 187 == 157
q(24, "Certificate validation: A, B, C")
o.append(table(["Cert", "Trusted CA", "Dates", "Hostname", "Revoked", "Signature / constraints", "Decision"], [
    ("A", "yes", "valid", "match", "no", "valid", "**ACCEPT**"), ("B", "yes", "**expired**", "match", "no", "valid", "**REJECT**"), ("C", "**no (untrusted)**", "valid", "match", "no", "valid", "**REJECT**")]) +
         "\n\n- **A — accept.** Every check of the path-validation procedure (RFC 5280) passes: chain to a trusted root, signature verifies, validity period includes now, subject/SAN matches the host, not revoked (CRL/OCSP), and key-usage/basic-constraints are respected.\n- **B — reject.** The certificate is outside its notBefore/notAfter window. An expired certificate can no longer be assumed to be monitored for revocation, and its key may have been compromised; the validity period bounds the risk exposure, so the client must refuse it even though everything else is fine.\n- **C — reject.** The issuing CA is not in the client's trust store, so the signature cannot be anchored to a trusted root. Anyone can create a CA; trust must originate from a root the relying party already trusts. (Only an out-of-band decision to trust that CA, e.g. importing its root, would change this.)\n\nA certificate is accepted only if **all** checks succeed; a single failure is enough to reject.\n")
write(7, "\n".join(o))
