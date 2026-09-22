# Reviewer's exact word oracle for T(2,5) x T(2,5), independent of check_words.py (which uses a Z2*Z5 normal form).
# T25 = <a,b | ababa = babab> embeds in (T25/centre) x Z = (Z2*Z5) x Z  (centre = <(ab)^5>, exponent sum 10 != 0).
# Z2*Z5 -> PSL2(Q(z10)(t)) with x -> [[0,-1],[1,0]], y -> U diag(z,z^-1) U^-1, U = [[1,t],[0,1]] is faithful at
# large real t (elliptic axes far apart: ping-pong), so a word is trivial iff its matrix is +-I identically in t.
# a = y^-2 x, b = x^-1 y^3 (x = ababa, y = ab).  Usage: python3 wordcheck.py L_<name>.txt A1 A2 B1 B2 (gen numbers)
import sys, ast
from sage.all import CyclotomicField, PolynomialRing, matrix, identity_matrix
K = CyclotomicField(10); z = K.gen(); Rt = PolynomialRing(K, 't'); t = Rt.gen()
U = matrix(Rt, [[1, t], [0, 1]]); Ui = matrix(Rt, [[1, -t], [0, 1]])
X = matrix(Rt, [[0, -1], [1, 0]]); Y = U * matrix(Rt, [[z, 0], [0, z**-1]]) * Ui
Yi = U * matrix(Rt, [[z**-1, 0], [0, z]]) * Ui; Xi = -X
Am = Yi * Yi * X; Bm = Xi * Y * Y * Y
Ami = Xi * Y * Y; Bmi = Yi * Yi * Yi * X
I2 = identity_matrix(Rt, 2)
def triv(word, a, b):   # word in letters +-g; only letters a, b are kept (projection to that factor)
    M = I2; e = 0
    for l in word:
        g = abs(l)
        if g not in (a, b): continue
        s = 1 if l > 0 else -1; e += s
        M = M * ({(a, 1): Am, (a, -1): Ami, (b, 1): Bm, (b, -1): Bmi}[(g, s)])
    return e == 0 and (M == I2 or M == -I2)
assert triv([1, 2, 1, 2, 1, -2, -1, -2, -1, -2], 1, 2) and not triv([1, 2, -1, -2], 1, 2)
assert not triv([1, 2] * 5, 1, 2) and triv([1, 2, 1, 2, 1, -2, -1, -2, -1, -2], 2, 1)
txt = open(sys.argv[1]).read().replace('\\\n', '')
parts = [p for p in txt.strip().split('\n') if p.strip()]
blocks = []; cur = ''
for line in parts:
    cur += line
    try: blocks.append(ast.literal_eval(cur.replace('"', "'"))); cur = ''
    except Exception: pass
rels, imgs, names, comp = blocks
A1, A2, B1, B2 = map(int, sys.argv[2:6])
for i, r in enumerate(rels):
    print('relator', i + 1, 'len', len(r), 'trivial in A x B:', triv(r, A1, A2) and triv(r, B1, B2))
for i, w in enumerate(imgs):
    inA = triv(w, B1, B2); inB = triv(w, A1, A2)
    print('strand', i + 1, 'comp', comp[i], 'image in A:', inA, 'in B:', inB)
