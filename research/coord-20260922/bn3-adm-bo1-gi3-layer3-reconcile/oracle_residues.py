import sympy as sp

B, w = sp.symbols('B w')

a = B**6*(B-1)**4
b = -B**3*(B-1)**3*(B+sp.Integer(3))/2
c2 = B**2*(B-1)**2   # j=1

p1 = b/a
p2 = c2/a

u = B*w**2   # a^(1/6), since a = B^6 (B-1)^4 = B^6 w^12, u^6=B^6 w^12 -> u=B w^2

def residues_at_B0(v3_expr, label):
    omega3 = sp.together(v3_expr/B)
    Bw = w**3+1
    omega3_w = sp.simplify(omega3.subs(B, Bw)) * 3*w**2
    omega3_w = sp.together(sp.simplify(omega3_w))
    roots = sp.roots(w**3+1, w)
    print(f"--- {label} ---")
    total = 0
    for rt in roots:
        res = sp.simplify(sp.residue(omega3_w, w, rt))
        print(f"  residue at w={rt}: {res}")
        total += res
    return

# GI3-correct reversion coefficient (independently re-derived)
v3_correct = u**3*(p2/6 - p1**2/24)
residues_at_B0(sp.simplify(v3_correct), "CORRECT Lagrange-reversion v3 (matches GI3 packet)")

# bo1's formula (direct-series Taylor coefficient, mislabeled v_3)
v3_bo1 = u*(p2/6 - sp.Rational(5,72)*p1**2)
residues_at_B0(sp.simplify(v3_bo1), "bo1's v3 (= coeff of t^1 in Z(t), NOT the reversion)")
