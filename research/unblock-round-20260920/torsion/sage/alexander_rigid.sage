# Alexander polynomials (Fox calculus, abelianization Z) of the exported rigid candidate groups: Delta != 1 proves G' != 1 (nonabelian).
import re
def load(name):
    txt = open(f"G_{name}_full.g").read(); n = int(re.search(r"FreeGroup\((\d+)\)", txt).group(1))
    F = FreeGroup(n); rels = re.search(r"rels := \[(.*)\];;", txt, re.S).group(1)
    words = [w.strip().replace("F.", "x").replace("^", "**") for w in rels.split(",")]
    G = F / [F(eval(re.sub(r"x(\d+)", lambda m: f"F.gen({int(m.group(1))-1})", w))) for w in words if w]
    return G
for name in ["rigid_3_5_11_12", "rigid_3_7_2_4", "rigid_3_7_11_04", "rigid_3_7_11_13", "rigid_3_7_11_22", "rigid_3_7_11_31"]:
    G = load(name)
    try:
        M = G.alexander_matrix()   # over the group ring; abelianize: every generator -> t (all meridians map to 1 in H_1 = Z)
        R.<t> = LaurentPolynomialRing(QQ)
        A = matrix(R, [[sum(c * t^(sum(e for _, e in mon.syllables())) for mon, c in entry) if entry != 0 else R(0) for entry in row] for row in M])
        n = G.ngens(); minors = A.minors(n - 1)
        I = R.ideal([m for m in minors if m != 0]); g = gcd([R(m) for m in minors if m != 0]) if any(m != 0 for m in minors) else R(0)
        print(f"{name}: gens {n}, Alexander polynomial (gcd of (n-1)-minors, up to units): {g.factor() if g != 0 else 0}")
    except Exception as e:
        print(f"{name}: alexander computation failed: {e}")
