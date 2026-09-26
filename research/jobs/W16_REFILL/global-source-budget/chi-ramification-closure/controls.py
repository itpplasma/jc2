"""Exact controls for (E), (G) and the adjunction/RH identity (A).
Toy etale quasi-finite maps X -> C^2 (X not C^2, so chi(X) replaces 1 in (G)),
and the triangular Keller maps (X, Y+X^n)."""
import sympy as sp
# toy data: (name, chi(X), mu, [(a,f,degGamma,chi(Gamma_i minus S))], [(mu-c_s)], chi(C_l) computed directly)
toys = [
 # inclusion C^2\{x=0}: C_l = line minus 1 point
 ("C2 minus line", 0, 1, [(1,1,1,1)], [], 0),
 # inclusion C^2\{xy=0}: C_l = line minus 2 points; S={0}, mu-c_0=1
 ("C2 minus axes", 0, 1, [(1,1,1,0),(1,1,1,0)], [1], -1),
 # C x C^* -> C^2, (a,s)->(a,s^2): C_l = {s^2=alpha a+beta, s!=0} ~ C^*
 ("(a,s^2) on CxC*", 0, 2, [(2,1,1,1)], [], 0),
 # C x C^* -> C^2, (a,s)->(a, s^3): C_l ~ C^*
 ("(a,s^3) on CxC*", 0, 3, [(3,1,1,1)], [], 0),
 # automorphism: no Gamma, C_l = A1
 ("automorphism", 1, 1, [], [], 1),
]
ok = True
for name, chiX, mu, G, S, chiC in toys:
    E = mu - sum(a*f*dg for a,f,dg,_ in G)
    Gv = mu - sum(a*f*c for a,f,_,c in G) - sum(S)
    print(f"{name:22s} (E): {E} vs chi(C_l)={chiC}   (G): {Gv} vs chi(X)={chiX}")
    ok &= (E == chiC) and (Gv == chiX)
# (A): for C_l of degree d with genus g, s places at infinity, sum of conductor
# degrees at infinity = d(d-3)+chi+s ; for (X,Y+X^n): g=0,s=1, chi=1, singular
# point [0:1:0] of y z^(n-1) + x^n with delta=(n-1)(n-2)/2.
x, z = sp.symbols('x z')
for n in range(2, 8):
    lhs = n*(n-3) + 1 + 1
    # delta of branch z^(n-1) = -x^n (unibranch, coprime exponents): (n-1-1)(n-1)/2
    delta = sp.Rational((n-2)*(n-1), 2)
    # ord of omega at the place: -(E+1) = -2 with E=mu=1; (d-3)*m - c with m=n
    ordw = (n-3)*n - 2*delta
    print(f"(X,Y+X^{n}): sum c={lhs}, 2delta={2*delta}, ord omega={ordw} (expect -2)")
    ok &= (lhs == 2*delta) and (ordw == -2)
print("ALL OK" if ok else "FAIL")
