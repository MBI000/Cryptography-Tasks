"""Educational DES helpers for Task 6 (tables copied from the tutorial appendices).
Bit positions are 1-based, counted from the left."""
E_TABLE = [32,1,2,3,4,5, 4,5,6,7,8,9, 8,9,10,11,12,13, 12,13,14,15,16,17,
           16,17,18,19,20,21, 20,21,22,23,24,25, 24,25,26,27,28,29, 28,29,30,31,32,1]
S1 = [[14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],
      [0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],
      [4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],
      [15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13]]
P_STD = [16,7,20,21,29,12,28,17, 1,15,23,26,5,18,31,10, 2,8,24,14,32,27,3,9, 19,13,30,6,22,11,4,25]
P_CUSTOM = [6,3,2,31,5,1,7,8, 9,10,11,12,13,14,15,16, 17,28,19,20,21,22,23,24, 25,26,27,18,29,30,4,32]
PC1 = [57,49,41,33,25,17,9, 1,58,50,42,34,26,18, 10,2,59,51,43,35,27, 19,11,3,60,52,44,36,
       63,55,47,39,31,23,15, 7,62,54,46,38,30,22, 14,6,61,53,45,37,29, 21,13,5,28,20,12,4]
PC2 = [14,17,11,24,1,5, 3,28,15,6,21,10, 23,19,12,4,26,8, 16,7,27,20,13,2,
       41,52,31,37,47,55, 30,40,51,45,33,48, 44,49,39,56,34,53, 46,42,50,36,29,32]
SHIFTS = [1,1,2,2,2,2,2,2,1,2,2,2,2,2,2,1]

hb = lambda h, n=None: bin(int(h, 16))[2:].zfill(n or 4 * len(h))
bh = lambda b: format(int(b, 2), "X").zfill(len(b) // 4)
xor = lambda a, b: "".join("1" if x != y else "0" for x, y in zip(a, b))
perm = lambda bits, table: "".join(bits[i - 1] for i in table)
grp = lambda b, n=6: [b[i:i + n] for i in range(0, len(b), n)]
sp = lambda b, n=4: " ".join(grp(b, n))

def sbox(six):
    row = int(six[0] + six[5], 2); col = int(six[1:5], 2)
    return row, col, format(S1[row][col], "04b")

def f_round(R32, K48, ptable):
    """Return dict with every intermediate value of F(R,K) = P(S(E(R) xor K))."""
    ex = perm(R32, E_TABLE); x = xor(ex, K48); groups = grp(x)
    lookups = [sbox(g) for g in groups]
    s_out = "".join(l[2] for l in lookups)
    return dict(E=ex, X=x, groups=groups, lookups=lookups, S=s_out, P=perm(s_out, ptable))

def key_schedule(master_hex, nrounds=2):
    k56 = perm(hb(master_hex, 64), PC1); C, D = k56[:28], k56[28:]
    out = [dict(C0=C, D0=D)]
    for r in range(nrounds):
        s = SHIFTS[r]; C, D = C[s:] + C[:s], D[s:] + D[:s]
        out.append(dict(C=C, D=D, K=perm(C + D, PC2)))
    return k56, out

def feistel4(L, R, keys, ptable=P_CUSTOM, decrypt=False):
    """Modified 4-round model. Encrypt: Li=R(i-1), Ri=L(i-1)^F(R(i-1),Ki).
    Decrypt (given L4,R4): R(i-1)=Li, L(i-1)=Ri^F(Li,Ki) with keys reversed."""
    trace = []
    if not decrypt:
        for i, K in enumerate(keys, 1):
            f = f_round(R, K, ptable); newR = xor(L, f["P"])
            trace.append(dict(round=i, L_in=L, R_in=R, K=K, **f, L_out=R, R_out=newR)); L, R = R, newR
        return L, R, trace
    for i, K in zip(range(len(keys), 0, -1), reversed(keys)):
        f = f_round(L, K, ptable); newL = xor(R, f["P"])
        trace.append(dict(round=i, L_in=L, R_in=R, K=K, **f, L_out=newL, R_out=L)); R, L = L, newL
    return L, R, trace
