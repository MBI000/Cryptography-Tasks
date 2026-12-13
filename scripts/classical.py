"""Classical ciphers used in Tasks 2-3 (Caesar, keyword mono-alphabetic, affine,
Playfair, Vigenere, Rail Fence, row & double transposition)."""
import string
A = string.ascii_uppercase
idx = lambda c: A.index(c)

# ---------- Caesar ----------
def caesar(text, k, decrypt=False):
    k = -k if decrypt else k
    return "".join(A[(idx(c) + k) % 26] for c in text)

# ---------- keyword mono-alphabetic ----------
def keyword_alphabet(key):
    seen = []
    for c in key.upper() + A:
        if c not in seen: seen.append(c)
    return "".join(seen)

def mono(text, key, decrypt=False):
    cip = keyword_alphabet(key)
    src, dst = (cip, A) if decrypt else (A, cip)
    return "".join(dst[src.index(c)] for c in text)

# ---------- affine ----------
def affine(text, a, b, decrypt=False):
    if not decrypt:
        return "".join(A[(a * idx(c) + b) % 26] for c in text)
    ai = pow(a, -1, 26)
    return "".join(A[(ai * (idx(c) - b)) % 26] for c in text)

# ---------- Playfair ----------
def pf_matrix(key):
    seen = []
    for c in (key.upper() + A).replace("J", "I"):
        if c not in seen: seen.append(c)
    return [seen[r * 5:(r + 1) * 5] for r in range(5)]

def pf_pos(M, c):
    for r in range(5):
        if c in M[r]: return r, M[r].index(c)

def pf_digraphs(text):
    t = text.upper().replace("J", "I"); out = []; i = 0
    while i < len(t):
        a = t[i]; b = t[i + 1] if i + 1 < len(t) else "X"
        if a == b: out.append(a + "X"); i += 1
        else: out.append(a + b); i += 2
    return out

def pf_step(M, d, enc=True):
    s = 1 if enc else -1
    (r1, c1), (r2, c2) = pf_pos(M, d[0]), pf_pos(M, d[1])
    if r1 == r2: return M[r1][(c1 + s) % 5] + M[r2][(c2 + s) % 5], "row"
    if c1 == c2: return M[(r1 + s) % 5][c1] + M[(r2 + s) % 5][c2], "column"
    return M[r1][c2] + M[r2][c1], "rectangle"

# ---------- Vigenere ----------
def vigenere(text, key, decrypt=False):
    s = -1 if decrypt else 1
    return "".join(A[(idx(c) + s * idx(key[i % len(key)])) % 26] for i, c in enumerate(text))

# ---------- Rail fence ----------
def rail_pattern(n, d):
    if d == 1: return [0] * n
    p, r, step = [], 0, 1
    for _ in range(n):
        p.append(r)
        if r == 0: step = 1
        elif r == d - 1: step = -1
        r += step
    return p

def rail_encrypt(text, d):
    pat = rail_pattern(len(text), d)
    return "".join("".join(c for c, r in zip(text, pat) if r == k) for k in range(d))

def rail_decrypt(ct, d):
    pat = rail_pattern(len(ct), d)
    order = sorted(range(len(ct)), key=lambda i: (pat[i], i))
    out = [""] * len(ct)
    for pos, ch in zip(order, ct): out[pos] = ch
    return "".join(out)

# ---------- row transposition ----------
def key_order(key):
    """0-based column indices in the order they are read (alphabetical, ties left->right)."""
    return sorted(range(len(key)), key=lambda i: (key[i], i))

def key_ranks(key):
    o = key_order(key); r = [0] * len(key)
    for n, i in enumerate(o): r[i] = n + 1
    return r

def row_encrypt(text, key, pad="X"):
    k = len(key); text += pad * (-len(text) % k)
    rows = [text[i:i + k] for i in range(0, len(text), k)]
    return "".join("".join(r[c] for r in rows) for c in key_order(key)), rows

def row_decrypt(ct, key):
    k = len(key); n = len(ct) // k
    cols = {c: ct[j * n:(j + 1) * n] for j, c in enumerate(key_order(key))}
    rows = ["".join(cols[c][r] for c in range(k)) for r in range(n)]
    return "".join(rows), rows
