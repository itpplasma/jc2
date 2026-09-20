"""Exact control for packet 04: both-polar leading-layer failure."""

import sympy as sp

x, y, z, w = sp.symbols("x y z w")

H = y**2 - x**3 - 2*x
W = y*H**2

def jac(f, g):
    return sp.expand(sp.diff(f, x)*sp.diff(g, y) - sp.diff(f, y)*sp.diff(g, x))

J = sp.factor(jac(H, W))

Htop = y**2 - x**3
Wtop = y*Htop**2
Jtop = sp.factor(jac(Htop, Wtop))
Jtop_expected = -3*x**2*(x**3-y**2)**2
Jtop_at_residue = sp.expand(Jtop.subs({x: 1, y: 1}))

sub = sp.expand(J.subs({x: z**-2, y: z**-3 + z + z**6*w}))
Hsub = sp.expand(H.subs({x: z**-2, y: z**-3 + z + z**6*w}))
Wsub = sp.expand(W.subs({x: z**-2, y: z**-3 + z + z**6*w}))
const = sp.expand(sub).coeff(z, 0)

def min_z_power(expr):
    terms = sp.Add.make_args(sp.expand(expr))
    return min(int(term.as_powers_dict().get(z, 0)) for term in terms)

H_min = min_z_power(Hsub)
W_min = min_z_power(Wsub)
J_min = min_z_power(sub)

print("PREDICTION: J(H,W)=-(3*x**2+2)*H**2")
print("PREDICTION: J(Htop,Wtop)=-3*x**2*(x**3-y**2)**2")
print("PREDICTION: Jtop at residue (1,1) is 0")
print("PREDICTION: substituted J has z^0 coefficient -3")
print("J =", J)
print("Jtop =", Jtop)
print("Jtop(1,1) =", Jtop_at_residue)
print("substitution valuations:", {"H": H_min, "W": W_min, "J": J_min})
print("constant =", const)

ok = (
    sp.expand(J + (3*x**2 + 2)*H**2) == 0
    and Jtop == Jtop_expected
    and Jtop_at_residue == 0
    and H_min == 2
    and W_min == 1
    and J_min == 0
    and sp.simplify(const + 3) == 0
)
print("PASS" if ok else "FAIL")
raise SystemExit(0 if ok else 1)
