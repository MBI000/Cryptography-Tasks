import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import *
from classical import *

o = [header(3, "Applied Classical Encryption Techniques", "Tutorial 3 · 32 worked encryption/decryption exercises",
            "CSS301_Tutorial3_No_Answers.pdf",
            "\n**Conventions.** A=0 … Z=25, all arithmetic mod 26. Whenever a block cipher needs padding the filler is `X` (the sheet's own ciphertexts in Q28/Q31 contain padding X's). Every result was produced by `scripts/classical.py`; all decryptions come out as readable English, which confirms the keys.\n")]

def sec(t): o.append(f"\n## {t}\n")
def q(n, title): o.append(f"### Q{n} — {title}\n{img(3, n)}\n")

# ---------- Caesar ----------
sec("Part 1 — Caesar cipher  (c = p + k, p = c − k  mod 26)")
def caesar_q(n, text, k, dec):
    res = caesar(text, k, dec)
    rows = []
    for a, b in zip(text, res):
        rows.append((a, idx(a), f"{idx(a)} {'−' if dec else '+'} {k} = {idx(a) + (-k if dec else k)}" + ("" if 0 <= idx(a) + (-k if dec else k) < 26 else f" → {(idx(a) + (-k if dec else k)) % 26}"), b))
    return res, table(["Letter", "Value", f"{'Decrypt' if dec else 'Encrypt'} (mod 26)", "Result"], rows)
for n, text, k, dec, kind in [(1,"NETWORK",5,False,"Encrypt"),(2,"SECURITY",11,False,"Encrypt"),(3,"KHOORZRUOG",3,True,"Decrypt"),(4,"HEXEIRGVCTXMSR",4,True,"Decrypt")]:
    q(n, f"{kind} “{text}”, k = {k}")
    res, t = caesar_q(n, text, k, dec); o.append(t + f"\n\n**{'Plaintext' if dec else 'Ciphertext'}: `{res}`**\n")

# ---------- Mono ----------
sec("Part 2 — Monoalphabetic substitution (keyword alphabet)")
o.append("Cipher alphabet = keyword (repeated letters removed) followed by the unused letters in order. Encryption maps the top row to the bottom row; decryption maps bottom → top.\n")
for n, text, key, dec in [(5,"COMPUTER","CIPHER",False),(6,"FIREWALL","SECURITY",False),(7,"LKPPUJNW","KEYWORD",True),(8,"JIQVKOFPITSODQY","MATRIX",True)]:
    q(n, f"{'Decrypt' if dec else 'Encrypt'} “{text}”, keyword {key}")
    cip = keyword_alphabet(key); res = mono(text, key, dec)
    o.append(f"```\nPlain : {A}\nCipher: {cip}\n```")
    o.append(table(["Input", "Output"], [(a, b) for a, b in zip(text, res)]))
    o.append(f"\n**{'Plaintext' if dec else 'Ciphertext'}: `{res}`**\n")

# ---------- Affine ----------
sec("Part 3 — Affine cipher  (c = a·p + b,  p = a⁻¹(c − b)  mod 26)")
for n, text, a, b, dec in [(9,"DEFEND",5,8,False),(10,"CRYPTO",7,3,False),(11,"RCLLA",5,8,True),(12,"WYCLYHIYWWGUY",11,6,True)]:
    q(n, f"{'Decrypt' if dec else 'Encrypt'} “{text}”, a = {a}, b = {b}")
    res = affine(text, a, b, dec)
    if not dec:
        o.append(f"gcd({a},26) = 1, so the key is valid.\n")
        rows = [(ch, idx(ch), f"{a}·{idx(ch)} + {b} = {a*idx(ch)+b}", (a*idx(ch)+b) % 26, r) for ch, r in zip(text, res)]
        o.append(table(["p", "x", "a·x + b", "mod 26", "c"], rows))
    else:
        ai = pow(a, -1, 26)
        o.append(f"gcd({a},26) = 1 and {a}·{ai} = {a*ai} = {a*ai//26}·26 + 1, so **a⁻¹ = {ai}**.\n")
        rows = [(ch, idx(ch), f"{ai}·({idx(ch)} − {b}) = {ai*(idx(ch)-b)}", (ai*(idx(ch)-b)) % 26, r) for ch, r in zip(text, res)]
        o.append(table(["c", "y", "a⁻¹(y − b)", "mod 26", "p"], rows))
    o.append(f"\n**{'Plaintext' if dec else 'Ciphertext'}: `{res}`**\n")

# ---------- Playfair ----------
sec("Part 4 — Playfair cipher")
o.append("Rules: I/J share a cell; identical letters in a pair are split with `X`; odd length is padded with `X`. Same row → letter to the right, same column → letter below, otherwise rectangle corners (same row, other column). Decryption reverses the shifts.\n")
for n, text, key, dec in [(13,"HIDEGOLD","MONARCHY",False),(14,"BALLOON","SECURITY",False),(15,"GATLMZCLRQ","MONARCHY",True),(16,"EBIMQMGHVRCZ","PLAYFAIR",True)]:
    q(n, f"{'Decrypt' if dec else 'Encrypt'} “{text}”, keyword {key}")
    M = pf_matrix(key)
    o.append("```\n" + "\n".join(" ".join(r) for r in M) + "\n```\n")
    d = [text[i:i+2] for i in range(0, len(text), 2)] if dec else pf_digraphs(text)
    if not dec: o.append(f"Digraphs: `{' '.join(d)}`\n")
    rows = []; out = ""
    for dg in d:
        r, rule = pf_step(M, dg, not dec); rows.append((dg, rule, r)); out += r
    o.append(table(["Pair", "Rule", "Result"], rows))
    if dec:
        o.append(f"\nPlaintext (with fillers): `{out}`" + (" → **HIDE THE GOLD** (trailing `X` is padding)" if n == 16 else " → **INSTRUMENT**"))
        o.append(f"\n**Plaintext: `{out.rstrip('X') if n == 16 else out}`**\n")
    else:
        o.append(f"\n**Ciphertext: `{out}`**\n")

# ---------- Vigenere ----------
sec("Part 5 — Vigenère cipher  (c = p + k, p = c − k, key repeated)")
for n, text, key, dec in [(17,"COMPUTER","KEY",False),(18,"SECUREDATA","LOCK",False),(19,"LXFOPVEFRNHR","LEMON",True),(20,"MSKZYROVLOXUYVI","KEY",True)]:
    q(n, f"{'Decrypt' if dec else 'Encrypt'} “{text}”, keyword {key}")
    res = vigenere(text, key, dec); rows = []
    for i, (a, b) in enumerate(zip(text, res)):
        kk = key[i % len(key)]
        rows.append((a, idx(a), kk, idx(kk), f"{idx(a)} {'−' if dec else '+'} {idx(kk)} = {idx(a) + (-idx(kk) if dec else idx(kk))}", b))
    o.append(table(["In", "x", "Key", "k", "Calc (mod 26)", "Out"], rows))
    o.append(f"\n**{'Plaintext' if dec else 'Ciphertext'}: `{res}`**\n")

# ---------- Rail fence ----------
sec("Part 6 — Rail Fence cipher")
def rail_draw(text, d):
    pat = rail_pattern(len(text), d)
    return "\n".join("".join(c if r == k else "." for c, r in zip(text, pat)) for k in range(d))
for n, text, d, dec in [(21,"DEFENDTHEWALL",3,False),(22,"ENCRYPTMESSAGE",4,False),(23,"WECRERDSOEEAIVD",3,True),(24,"ECYTOIFNNRPINSU",2,True)]:
    q(n, f"{'Decrypt' if dec else 'Encrypt'} “{text}”, depth {d}")
    if not dec:
        res = rail_encrypt(text, d); pat = rail_pattern(len(text), d)
        o.append("```\n" + rail_draw(text, d) + "\n```")
        o.append("Rails read top to bottom: " + " + ".join(f"`{''.join(c for c, r in zip(text, pat) if r == k)}`" for k in range(d)) + f"\n\n**Ciphertext: `{res}`**\n")
    else:
        res = rail_decrypt(text, d); pat = rail_pattern(len(text), d)
        sizes = [pat.count(k) for k in range(d)]; pos = 0; parts = []
        for k, s in enumerate(sizes): parts.append(text[pos:pos+s]); pos += s
        o.append(f"Rail lengths from the zig-zag pattern: {sizes} → rails `{' | '.join(parts)}`. Refill the zig-zag:\n")
        o.append("```\n" + rail_draw(res, d) + "\n```")
        o.append(f"Reading along the zig-zag: `{res}`\n\n**Plaintext: `{res}`**" + (" (“WE ARE DISCOVERED”)" if n == 23 else " (“ENCRYPTION IS FUN”)") + "\n")

# ---------- Row transposition ----------
sec("Part 7 — Row transposition cipher")
o.append("Write the text row-wise under the keyword, number the columns by the alphabetical rank of the key letters, and read the columns in rank order 1, 2, 3 … (padding the last row with `X`).\n")
def rt_enc(n, text, key):
    ct, rows = row_encrypt(text, key); r = key_ranks(key)
    g = f"```\n{' '.join(key)}\n{' '.join(str(x) for x in r)}\n" + "\n".join(" ".join(rw) for rw in rows) + "\n```"
    reads = " + ".join(f"col{c+1}=`{''.join(rw[c] for rw in rows)}`" for c in key_order(key))
    return ct, g, reads
def rt_dec(ct, key):
    pt, rows = row_decrypt(ct, key); r = key_ranks(key); nrow = len(ct) // len(key)
    chunks = [ct[i*nrow:(i+1)*nrow] for i in range(len(key))]
    g = f"```\n{' '.join(key)}\n{' '.join(str(x) for x in r)}\n" + "\n".join(" ".join(rw) for rw in rows) + "\n```"
    return pt, g, chunks
for n, text, key, dec in [(25,"SECURECOMMUNICATION","ZEBRAS",False),(26,"ATTACKATDAWN","CARGO",False)]:
    q(n, f"Encrypt “{text}”, keyword {key}")
    ct, g, reads = rt_enc(n, text, key)
    o.append(g); o.append(f"Columns in rank order: {reads}\n\n**Ciphertext: `{ct}`**\n")
for n, text, key in [(27,"ENTOMOENMAET","STRIPE"),(28,"ETSLDDALEEWXNEAXFHTX","CARGO")]:
    q(n, f"Decrypt “{text}”, keyword {key}")
    pt, g, chunks = rt_dec(text, key); order = key_order(key)
    o.append(f"{len(text)} letters / {len(key)} columns = {len(text)//len(key)} rows. Split into columns, assign them to ranks 1…{len(key)}: " + ", ".join(f"rank {i+1} (col {c+1}) = `{chunks[i]}`" for i, c in enumerate(order)) + ".\n")
    o.append(g)
    o.append(f"Reading row by row: `{pt}`" + (" → **MEET ME AT NOON**" if n == 27 else " → **DEFEND THE EAST WALL** (+ padding `XXX`)") + "\n")
    o.append(f"**Plaintext: `{pt}`**\n")

# ---------- Double transposition ----------
sec("Part 8 — Double transposition (apply K1 then K2; decrypt with K2⁻¹ then K1⁻¹)")
for n, text, k1, k2 in [(29,"ATTACKATDAWN","ZEBRAS","STRIPE"),(30,"SENDREINFORCEMENTS","STRIPE","ZEBRAS")]:
    q(n, f"Encrypt “{text}”, K1 = {k1}, K2 = {k2}")
    c1, g1, r1 = rt_enc(n, text, k1); c2, g2, r2 = rt_enc(n, c1, k2)
    o.append(f"**Stage 1 — {k1}**\n\n{g1}\nResult: `{c1}`\n\n**Stage 2 — {k2}** applied to `{c1}`\n\n{g2}\n**Ciphertext: `{c2}`**\n")
for n, text, k1, k2 in [(31,"GEHXXETATUCEXXXERS","STRIPE","ZEBRAS"),(32,"HTITAAMIAXGXCTKDTN","ZEBRAS","STRIPE")]:
    q(n, f"Decrypt “{text}”, K1 = {k1}, K2 = {k2}")
    p2, g2, ch2 = rt_dec(text, k2); p1, g1, ch1 = rt_dec(p2, k1)
    o.append(f"**Undo stage 2 ({k2})** — {len(text)//6} rows × 6 columns\n\n{g2}\nIntermediate: `{p2}`\n\n**Undo stage 1 ({k1})**\n\n{g1}\n**Plaintext: `{p1}`**" + (" (“SECURE THE GATE” + padding)" if n == 31 else " (“ATTACK AT MIDNIGHT” + padding)") + "\n")

# self-check
assert rail_decrypt(rail_encrypt("DEFENDTHEWALL",3),3) == "DEFENDTHEWALL"
assert row_decrypt(row_encrypt("ATTACKATDAWN","CARGO")[0],"CARGO")[0].startswith("ATTACKATDAWN")
write(3, "\n".join(o))
