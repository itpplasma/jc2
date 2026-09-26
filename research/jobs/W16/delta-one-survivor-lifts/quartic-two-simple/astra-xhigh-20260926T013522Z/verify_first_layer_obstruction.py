"""Exact identity/control oracle; the universal argument is in result.md."""
import sympy as sp

d, h, k = sp.symbols("d h k", nonzero=True)
p, q = d*h, d*k
w = d*(h*k-h-k)+2
D = d*(h+k)-2
f, Z = sp.symbols("f Z")
# Independently extract the first two coefficients of
# B^(h-1) Xi = k*z*A_z*G - A*(D*G+z*G_z).
ratio = (D+1)/D*(Z+w/p*f)+(1-k/D)*f-(h-1)*k/h*f
assert sp.factor(ratio-(f/p+(D+1)/D*Z)) == 0

x, e = sp.symbols("x e")
F = x*x-1
A0, B0, G0 = x**16*F**4, x**40*F**10, x**28*F**7
fnew = 8/x**2+e/(x**4*F)
A1 = sp.cancel(A0*fnew)
B1 = sp.cancel(B0*sp.Rational(5, 2)*fnew)
G1 = sp.cancel(G0*(1/(2*x**3)+sp.Rational(7, 4)*fnew))
for v in (A1, B1, G1):
    assert sp.denom(v) == 1 or sp.denom(v).is_number
assert sp.factor(2*B0*B1-5*A0**4*A1) == 0
E1 = (13*sp.diff(A0,x)*G1-8*A0*sp.diff(G1,x)
      +14*sp.diff(A1,x)*G0-7*A1*sp.diff(G0,x))
assert sp.factor(E1+4*B0) == 0

xi0 = -26*x**4*F
xi1 = sp.cancel(xi0*(fnew/8+sp.Rational(27,26)/(2*x**3)))
assert sp.expand(xi1+26*x**2*F+sp.Rational(27,2)*x*F
                 +sp.Rational(13,4)*e) == 0
for root in (0, 1, -1):
    assert sp.expand(xi1.subs(x,root)+sp.Rational(13,4)*e) == 0
old = xi1.subs(e,0)
assert all(old.subs(x,v) == 0 for v in (0,1,-1))
assert sp.diff(old,x).subs(x,0)/(-2) == -sp.Rational(27,4)
assert all(sp.diff(xi0,x).subs(x,v) != 0 for v in (1,-1))

# Literal top membership, including a simple root at marked s=0 when a=1.
s = sp.symbols("s")
for a in (0, 2, 1):
    for n, C0, C1 in ((8,A0,A1),(20,B0,B1),(14,G0,G1)):
        top = sp.Poly(C0.subs(x,s-a),s)
        nextrow = sp.Poly(sp.expand((s*s*C1-n*C0).subs(x,s-a)),s)
        assert top.degree() <= 3*n
        assert nextrow.degree() <= 3*n-1

# Deliberate mutations: no correction, or poles only at the simple roots.
# The latter passes the simple-root test but still has the forbidden central
# derivative. Thus requiring simple poles alone is an insufficient repair.
fweak = 8/x**2+e/(x**2*F)
xiweak = sp.cancel(xi0*(fweak/8+sp.Rational(27,26)/(2*x**3)))
assert xiweak.subs(x,0) == 0
assert sp.diff(xiweak,x).subs(x,0)/(-2) == -sp.Rational(27,4)
assert xiweak.subs(x,1) != 0

# Independent actual Keller controls calibrate both signs in the content rule.
t = sp.symbols("t")
for P,Q,expected in ((s,t,2),(t,-s,5)):
    J=sp.diff(P,s)*sp.diff(Q,t)-sp.diff(P,t)*sp.diff(Q,s)
    b=(2*P*sp.diff(Q,t)-5*Q*sp.diff(P,t))/J
    assert J == 1 and sp.diff(b,s) == expected

# Closest full power/membership control: it must be rejected by kappa != 0.
X=s**3*(s-1)*t**2
P=X**2+1
Q=X**3+sp.Rational(3,2)*X
J=sp.diff(P,s)*sp.diff(Q,t)-sp.diff(P,t)*sp.diff(Q,s)
assert sp.expand(J) == 0
assert sp.expand(Q**2-P**3+sp.Rational(3,4)*X**2+1) == 0
print("PASS: universal Xi1 algebra; repaired R1/J1; three marked positions;")
print("old and weak repairs rejected; content signs and zero-J control checked.")
print("No complete array or universal exclusion of the quartic profile asserted.")
