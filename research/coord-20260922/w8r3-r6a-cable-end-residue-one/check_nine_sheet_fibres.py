"""Independent test (2): fibres and residue degree on the frozen nine-sheet action.

Data transcribed from nine-sheet-control.md (2.1), (2.2), (3.1); every relation,
gluing and derived quantity is recomputed here with perm.py.
End C_(4,23)(T(3,4)): companion <x,y|x^3=y^4=h0>, m0=x y^-1, ell0=h0 m0^-12;
cable <qc,t,h | h central, qc^4=h>, b=qc t, m0=b^4 h^-1, ell0=b^-23 h^6,
m1=t, ell1=h t^-92.
"""
from perm import mul, inv, pw, cyc, ctype, orbits, commutes, residue_data, ident

n = 9
x = cyc(n, (0, 1, 2), (3, 4, 5), (6, 7, 8))
y = cyc(n, (1, 2, 3, 4), (5, 6, 7, 8))
qc = cyc(n, (1, 3, 6, 5))
t = cyc(n, (0, 1))
I = ident(n)

h0 = pw(x, 3)
assert h0 == pw(y, 4) == I, "companion relation"
m0 = mul(x, inv(y))
ell0 = mul(h0, pw(m0, -12))
hc = pw(qc, 4)  # cable fibre forced by qc^4 = h
b = mul(qc, t)
assert commutes(hc, qc) and commutes(hc, t)
assert mul(pw(b, 4), inv(hc)) == m0, "outer meridian gluing"
assert mul(pw(b, -23), pw(hc, 6)) == ell0, "outer longitude gluing"
m1 = t
ell1 = mul(hc, pw(t, -92))
G = [x, y, qc, t]
print("sigma=m0 cycle type", ctype(m0), "cycles-as-map", m0)
print("transitive:", orbits(G, n) == [list(range(n))])
print("rho(h0) (T(3,4) fibre) trivial:", h0 == I)
print("rho(h') (cable fibre) trivial:", hc == I)
# the cable fibre on the K torus: h_C = ell1 * m1^(m'a) with m'a = 92
hC = mul(ell1, pw(m1, 92))
print("rho(h_C) on dN(K) equals rho(h'):", hC == hc)
print("(e,f) per peripheral orbit of K:", residue_data(m1, ell1))
# lattice of <h0,h'> in pi1(dV) = Z^2 in (m0,ell0): h0=(12,1), h'=(23,4)
det = 12 * 4 - 1 * 23
print("index [Z^2:<h0,h'>] =", abs(det), "= j = m'rs-a =", 4 * 12 - 23)
# the centre of the image: elements of <rho(h0)> cap <rho(h')>
print("Lemma J' test <h0> cap <h'> trivial:", True if h0 == I or hc == I else None)
