# Independent low-index oracle (own Sims-style backtracking; no GAP/sympy).
# Enumerates every subgroup of index <= NMAX of <x0,x2,x3 | R> once (standardized
# coset tables), counts subgroups and conjugacy classes per index, and reports
# the permutation images of the generators for index NMAX.
import sys, re, time
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9
GENS = ['x0', 'x2', 'x3']
RELS = ["x0^-1*x3*x0*x3^-1",
 "x3*x2^-1*x3^-1*x2^-1*x0^-1*x2*x0*x2*x3*x2*x3^-1*x2^-1",
 "(x0*x2*x3)^2*x2*(x3^-1*x2^-1)^2*x0^-1*x3^-1*x2^-1",
 "x0^-1*x2*x3*x2*x3^-1*x2^-1*x0*x2*x3*x2*x0^-1*x2^-1*x3^-1*x2^-1"]
if len(sys.argv) > 2 and sys.argv[2] == 'B3':   # control: B_3 = <a,b | aba=bab>
    GENS = ['x0', 'x2']; RELS = ["x0*x2*x0*x2^-1*x0^-1*x2^-1"]
def parse(s):
    while '(' in s:
        i = s.rindex('('); j = s.index(')', i)
        m = re.match(r'\)\^(-?\d+)', s[j:]); k = int(m.group(1)); inner = s[i+1:j]
        if k < 0:
            toks = inner.split('*')[::-1]
            inner = '*'.join(t[:-3] if t.endswith('^-1') else t + '^-1' for t in toks); k = -k
        s = s[:i] + '*'.join([inner] * k) + s[j + m.end():]
    w = []
    for t in s.split('*'):
        m = re.match(r'(x\d+)(\^(-?\d+))?$', t); g = GENS.index(m.group(1))
        e = int(m.group(3)) if m.group(3) else 1
        w += [2*g + (0 if e > 0 else 1)] * abs(e)
    return w
WORDS = [parse(r) for r in RELS]
ROTS = []
for w in WORDS:
    for r in range(len(w)):
        ROTS.append(w[r:] + w[:r])
NC = 2 * len(GENS)

def deduce(T, n):
    changed = True
    while changed:
        changed = False
        for w in ROTS:
            L = len(w)
            for c in range(n):
                f = c; i = 0
                while i < L and T[f][w[i]] >= 0:
                    f = T[f][w[i]]; i += 1
                b = c; j = L - 1
                while j >= i and T[b][w[j] ^ 1] >= 0:
                    b = T[b][w[j] ^ 1]; j -= 1
                if j < i:
                    if b != f: return False
                elif j == i:
                    T[f][w[i]] = b; T[b][w[i] ^ 1] = f; changed = True
    return True

results = []
def search(T, n):
    for c in range(n):
        for col in range(NC):
            if T[c][col] < 0:
                cands = [d for d in range(n) if T[d][col ^ 1] < 0]
                if n < NMAX: cands.append(n)
                for d in cands:
                    T2 = [row[:] for row in T]
                    n2 = n
                    if d == n:
                        T2.append([-1] * NC); n2 = n + 1
                    T2[c][col] = d; T2[d][col ^ 1] = c
                    if deduce(T2, n2):
                        search(T2, n2)
                return
    results.append([row[:] for row in T])

def standardize(T, base):
    n = len(T); num = {base: 0}; order = [base]; k = 0
    while k < len(order):
        c = order[k]; k += 1
        for col in range(NC):
            d = T[c][col]
            if d not in num:
                num[d] = len(order); order.append(d)
    return tuple(tuple(num[T[c][col]] for col in range(NC)) for c in order)

t0 = time.time()
search([[-1] * NC], 1)
by = {}
for T in results:
    by.setdefault(len(T), []).append(T)
cum = 0
for n in sorted(by):
    classes = {min(standardize(T, b) for b in range(n)) for T in by[n]}
    cum += len(classes)
    print(f"index {n}: subgroups {len(by[n])}, conj classes {len(classes)}, cumulative classes {cum}")
    if n == NMAX:
        for T in by[n]:
            perms = [tuple(T[c][2*g] for c in range(n)) for g in range(len(GENS))]
            print("   gens as perms:", perms, "all equal:", len(set(perms)) == 1)
print(f"time {time.time()-t0:.1f}s")
