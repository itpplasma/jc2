"""Mutation controls M3, M4, M5 of 02-result.md section 7 (M1, M2, M6 are in run_verify.py / cascade.py)."""
import sys
from sympy import symbols, expand, diff, Poly, S, Rational, factor
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from verify_member import build_B, u, Z, X, Y

def J(A, B):
    return expand(diff(A, Z) * diff(B, u) - diff(A, u) * diff(B, Z))

ok = True
# M3: gcd(d,N) = 2 weighted pair, both powers of H = Z^2 + u^2: J = 0, B0^2 = A0^3, A0 not a cube
H = Z**2 + u**2
A0, B0 = expand(H**2), expand(H**3)
m3 = J(A0, B0) == 0 and expand(B0**2 - A0**3) == 0
print("[M3] (A0,B0) = (H^2,H^3), H = Z^2+u^2: J =", J(A0, B0), "; B0^2 - A0^3 =", expand(B0**2 - A0**3),
      "; Lemma A's UFD step yields only A0 = H^2 (no contradiction) -> coprimality load-bearing:", m3)
ok &= m3
# M4: non-depressed cube top face: J((Z+u)^3, (Z+u)^5) = 0
A0, B0 = expand((Z + u)**3), expand((Z + u)**5)
m4 = J(A0, B0) == 0
print("[M4] J((Z+u)^3, (Z+u)^5) =", J(A0, B0), "-> zero Z^2-coefficient (depression) load-bearing:", m4)
ok &= m4
# M5: exotic line member (N = 8, c7 = 1, e = 3, delta = 2) with c1 perturbed by +1
ev, dv = S(3), S(2)
c8 = {7: 1, 1: 7*(-320*dv + 19683*ev**3)/(25920*ev), 2: (-512000*dv + 12597120*ev**3 - 750141*ev**2)/(2073600*ev),
      4: -7*(34560*ev - 343)/51200, 5: -(8640*ev - 343)/1600}
aN, aN1 = Rational(40, 81), Rational(7, 81)
t = u; f0 = 1
f = aN*t + f0; g = (ev - aN1*f0)/aN - aN1*t
A = Z**3 + f*Z + g
B, Rv = build_B(8, f, g, c8)
J0 = J(A, B)
c8m = dict(c8); c8m[1] = c8[1] + 1
Bm, Rvm = build_B(8, f, g, c8m)
Jm = J(A, Bm)
m5 = Poly(J0, Z).degree() == 0 and J0 != 0 and Poly(Rv, u).degree() <= 0 and Poly(Jm, Z).degree() > 0 and Poly(Rvm, u).degree() > 0
print("[M5] exotic line member: R_8 =", Rv, " J =", factor(J0))
print("     c1 -> c1 + 1: R_8 - delta =", expand(Rvm - Rv), " J Z-degree =", Poly(Jm, Z).degree(), "->", m5)
ok &= m5
print("CONTROLS M3-M5 OK" if ok else "FAILURE")
