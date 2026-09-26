# Cross-check of hurwitz_b.py: raw transitive-triple count (GAP: 44928) and,
# for the unique orbit containing a U=5 cusp pair, the sigma1*sigma2 period
# on actual tuples (the infinity braid is (sigma1 sigma2)^d with 3 not | d).
from hurwitz_b import a, C4, transitive, moves, canon, pairtype, orbits
print("raw transitive triples with g1=(0123):", sum(1 for g2 in C4 for g3 in C4 if transitive((a, g2, g3))))
orb1 = [o for o in orbits if 'cusp5o5' in o[2]]
print("orbits containing a U=5 cusp pair:", len(orb1), [(o[0], o[1]) for o in orb1])
T0 = orb1[0][3]
def s12(T):  # sigma1 then sigma2 (first move of each in hurwitz_b.moves)
    T = moves(T)[0]; return moves(T)[2]
pers = set(); st = [T0]; seen = {canon(T0)}
while st:
    T = st.pop()
    U, p = T, 0
    while True:
        U = s12(U); p += 1
        if U == T: break
    pers.add(p)
    for M in moves(T):
        c = canon(M)
        if c not in seen: seen.add(c); st.append(c)
print("sigma1*sigma2 periods on the U=5 orbit:", sorted(pers))
