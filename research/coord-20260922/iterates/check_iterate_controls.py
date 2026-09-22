"""Controls for the iteration dictionary (proof.md). Independent of the proof text:
(a) Henon H(x,y)=(y,y^2-x): Jac(H^n)=1, deg H^n=2^n, H^n has explicit inverse (mu=1).
(b) C* x C map E(z,w)=(z^2, w/(2z)): Jac(E^n)=1 w.r.t. dz^dw, field degree 2^n,
    and E^n is finite: w is recovered from (z^(2^n), E^n_2) once z is fixed (no missing curve).
"""
import sympy as sp
x, y, z, w = sp.symbols('x y z w')

def comp(F, G, v):  # F o G
    return [sp.expand(f.subs({v[0]: G[0], v[1]: G[1]}, simultaneous=True)) for f in F]

H = [y, y**2 - x]; Hinv = [x**2 - y, x]
Hn, Hin = [x, y], [x, y]
for n in range(1, 4):
    Hn = comp(H, Hn, (x, y)); Hin = comp(Hin, Hinv, (x, y))
    J = sp.expand(sp.Matrix(Hn).jacobian([x, y]).det())
    ident = [sp.expand(e) for e in comp(Hin, Hn, (x, y))]
    print('Henon n=%d Jac=%s deg=%d inverse_ok=%s' % (n, J, sp.Poly(Hn[1], x, y).total_degree(), ident == [x, y]))

E = [z**2, w/(2*z)]
En = [z, w]
for n in range(1, 4):
    En = comp(E, En, (z, w))
    J = sp.simplify(sp.Matrix(En).jacobian([z, w]).det())
    # fibre over generic target (a,b): z^(2^n)=a gives 2^n values, w linear in b for each
    print('CxC n=%d Jac=%s E^n=%s' % (n, J, [sp.simplify(e) for e in En]))
