import sympy as sp
x,y,Z,c = sp.symbols('x y Z c')

def jac(P,Q,a=x,b=y):
    return sp.diff(P,a)*sp.diff(Q,b)-sp.diff(P,b)*sp.diff(Q,a)

# Fresh instance, different from the note's P=x+x^2*y^2: cubic analogue P=x+x^3*y^3.
P = x + x**3*y**3
Px, Py = sp.diff(P,x), sp.diff(P,y)
G = sp.groebner([Px,Py], x, y, order='lex')
assert list(G) == [sp.Integer(1)]   # nonsingular submersion, independent Groebner witness

Zc = x*y
delta_Z = sp.cancel(jac(P,Zc))
assert delta_Z - x == 0

# On P=c: x = c - Z^3 (from x + Z^3 = c), so delta(Z) = x = c - Z^3.
eta = sp.cancel(1/(c - Z**3))
roots = sp.solve(sp.Eq(c - Z**3, 0), Z)
assert len(roots) == 3
total = sp.Integer(0)
nz = 0
for r in roots:
    res = sp.residue(eta, Z, r)
    res = sp.simplify(res)
    if res != 0:
        nz += 1
    total += res
    print("root", sp.simplify(r), "residue", res)
total = sp.simplify(total)
print("sum of residues:", total)
assert total == 0
assert nz == 3
print("PASS: cubic analogue P=x+x^3*y^3 is a nonsingular submersion with eta_P=dZ/(c-Z^3), "
      "three simple nonzero residues summing to zero -> not rationally exact -> no rational time, "
      "no polynomial mate. Independent of the note's quadratic P=x+x^2*y^2 example.")
