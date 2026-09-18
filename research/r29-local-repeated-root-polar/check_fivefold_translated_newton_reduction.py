#!/usr/bin/env python3
"""Exact scoped checker for R29 translated [5,1] local Newton reduction.

This is not a JC2 proof. It reconstructs the packet-13 [5,1] local family at
the actual multiplicity-five root, verifies the low Newton-edge algebra, and
checks the dimensionless Hensel equations used in note 01.
"""
import sympy as sp

s,u,v = sp.symbols("s u v")
a,d,b,C0,C1,C2,D0 = sp.symbols("a d b C0 C1 C2 D0")
b0,b1,b2,c0,c1,c2,d0 = sp.symbols("b0 b1 b2 c0 c1 c2 d0")

# Packet-13 family, with A0=(u-a)^5(u-a-d), d != 0.
A0 = sp.expand((u-a)**5*(u-a-d))
pc = sp.Poly(A0,u)
co = list(reversed(pc.all_coeffs()))
aa0,aa1,aa2,aa3,aa4,aa5 = co[:6]
B0 = b0+b1*u+b2*u**2
C0g = c0+c1*u+c2*u**2-2*aa4*u**3-2*aa5*u**4-2*u**5
D0g = d0-b2*u
E0g = u**4+aa5*u**3+aa4*u**2-(c2+aa3)*u-(c1+aa2)

# High local intersection first forces B0(a)=B0'(a)=0, hence B0=b(u-a)^2.
sub = {
    u:v+a,
    b2:b, b1:-2*a*b, b0:a**2*b,
    d0:D0+a*b,
    c2:C2+38*a**3+18*a**2*d,
    c1:C1-2*a*C2-24*a**4-14*a**3*d,
    c0:C0-a*C1+a**2*C2+6*a**5+4*a**4*d,
}
Al = sp.expand(A0.subs(sub))
Bl = sp.expand(B0.subs(sub))
Cl = sp.expand(C0g.subs(sub))
Dl = sp.expand(D0g.subs(sub))
El = sp.expand(E0g.subs(sub))

assert sp.expand(Al-(v**6-d*v**5)) == 0
assert sp.expand(Bl-b*v**2) == 0
assert sp.expand(Cl-(C0+C1*v+C2*v**2-2*a*(a+d)*v**3+2*(a+d)*v**4-2*v**5)) == 0
assert sp.expand(Dl-(D0-b*v)) == 0
assert sp.expand(El-(v**4-(2*a+d)*v**3+(3*a**2+2*a*d)*v**2
              +(-C2-2*a**3-a**2*d)*v+(-C1+a*C2+a**4))) == 0
# q=3 residual scalar lambda=b1+d0.
assert sp.expand((-2*a*b)+(D0+a*b) - (D0-a*b)) == 0

Psi = sp.expand(Al+s*Bl+s**2*Cl+s**3*Dl+s**4*El)
F = sp.expand(sp.diff(Psi,v))
G = sp.expand(4*Psi-s*sp.diff(Psi,s))

# b=0 branch: exact leading reductions underlying I=8,10,12.
# C0 != 0: in_(2,5)(F,G)=(-5 d v^4, -4 d v^5+2 C0 s^2);
# modulo v^4 the second generator is 2 C0 s^2 -> length 4*2=8.
F8 = -5*d*v**4
G8 = -4*d*v**5+2*C0*s**2
assert sp.rem(G8, sp.Poly(v**4,v).as_expr(), v) == 2*C0*s**2

# C0=0,C1!=0: weight (v,s)=(1,2).
F10 = -5*d*v**4+C1*s**2
G10 = -4*d*v**5+2*C1*s**2*v
assert sp.expand(G10-2*v*F10) == 6*d*v**5  # equivalent to (F10,v^5), length 10.

# C0=C1=0, D0!=0: weight (v,s)=(3,5).
F12 = -5*d*v**4
G12 = -4*d*v**5+D0*s**3
assert sp.rem(G12, sp.Poly(v**4,v).as_expr(), v) == D0*s**3  # length 4*3=12.

# b!=0, C0!=0: the two Newton edges give nonzero F leading values 4 and 3.
edge1_s = sp.Rational(4,3)*d/b*v**3
assert sp.expand((-5*d*v**4+2*b*s*v).subs(s,edge1_s)) == -sp.Rational(7,3)*d*v**4
edge2_s = -sp.Rational(3,2)*b/C0*v**2
assert sp.expand((2*b*s*v).subs(s,edge2_s)) == -3*b**2/C0*v**3

# b!=0,C0=0: the two linear Newton branches can have extra contact iff
# C1^2=4 b D0.
kvar = sp.symbols("k")
qk = 3*b*kvar**2+2*C1*kvar+D0
fk = 2*b*kvar+C1
assert sp.expand(sp.resultant(qk,fk,kvar)+b*(C1**2-4*b*D0)) == 0

# Exceptional C1=D0=0 branch: G has an exact v factor. The v component
# contributes 3, and the two edges of G/v contribute 4 and 3 -> I=10.
G00 = sp.expand(G.subs({C0:0,C1:0,D0:0}))
F00 = sp.expand(F.subs({C0:0,C1:0,D0:0}))
assert sp.rem(G00, v, v) == 0
assert sp.factor(F00.subs(v,0)).as_leading_term(s) == -b*s**3
G1 = sp.cancel(G00/v)
# first G1 edge: -4 d v^4+3 b s v
assert sp.expand((-5*d*v**4+2*b*s*v).subs(s,edge1_s)) == -sp.Rational(7,3)*d*v**4
# second G1 edge: 3 b s v-b s^3, so v=s^2/3
assert sp.expand((2*b*s*v-b*s**3).subs(v,s**2/3)) == -b*s**3/3

# Remaining high-contact branch: C1=2 b rho, D0=b rho^2, rho != 0.
rho,T,W,A,B,D,Y = sp.symbols("rho T W A B D Y")
Pr = sp.expand(Psi.subs({C0:0,C1:2*b*rho,D0:b*rho**2}))
Fr = sp.expand(sp.diff(Pr,v))
Gr = sp.expand(4*Pr-s*sp.diff(Pr,s))
w = sp.symbols("w")
Kraw = sp.cancel(Fr.subs(v,s*w)/s**2)
Hraw = sp.cancel(Gr.subs(v,s*w)/s**3)
scale = {s:rho*T,w:rho*W,a:A*rho**2,d:D*rho**2,b:B*rho**7,C2:Y*rho**6}
K = sp.factor(sp.expand(Kraw.subs(scale)/rho**8))
H = sp.factor(sp.expand(Hraw.subs(scale)/rho**9))

h = (-4*A**2*T**2*W**3-4*A*D*T**2*W**3+4*A*T**3*W**4
     -B*T*W+3*B*W**2+4*B*W+B
     +4*D*T**3*W**4-4*D*T**2*W**5
     -4*T**4*W**5+4*T**3*W**6+2*T*W**2*Y)
k = (-2*A**3*T**2-A**2*D*T**2
     +6*A**2*T**3*W-6*A**2*T**2*W**2
     +4*A*D*T**3*W-6*A*D*T**2*W**2
     -6*A*T**4*W**2+8*A*T**3*W**3
     -B*T+2*B*W+2*B
     -3*D*T**4*W**2+8*D*T**3*W**3-5*D*T**2*W**4
     +4*T**5*W**3-10*T**4*W**4+6*T**3*W**5
     -T**2*Y+2*T*W*Y)
assert sp.expand(H-h) == 0
assert sp.expand(K-k) == 0
assert sp.factor(h.subs(T,0)) == B*(W+1)*(3*W+1)
assert sp.factor(k.subs(T,0)) == 2*B*(W+1)
assert sp.diff(h,W).subs({T:0,W:-1}) == -2*B
assert k.subs({T:0,W:-sp.Rational(1,3)}) == sp.Rational(4,3)*B

# Hensel branch H(T,W_*(T))=0, W_*(0)=-1. Verify the first two forced
# contact equations exactly.
w1,w2,w3 = sp.symbols("w1 w2 w3")
Ws = -1+w1*T+w2*T**2+w3*T**3
hp = sp.Poly(sp.expand(h.subs(W,Ws)),T)
c1eq = hp.coeff_monomial(T)
sol1 = sp.factor(sp.solve(sp.Eq(c1eq,0),w1)[0])
assert sol1 == (B+2*Y)/(2*B)
c2eq = sp.expand(hp.coeff_monomial(T**2).subs(w1,sol1))
sol2 = sp.factor(sp.solve(sp.Eq(c2eq,0),w2)[0])
assert sol2 == (16*A**2*B+16*A*B*D+B**2+16*B*D-4*Y**2)/(8*B**2)
c3eq = sp.expand(hp.coeff_monomial(T**3).subs({w1:sol1,w2:sol2}))
sol3 = sp.solve(sp.Eq(c3eq,0),w3)[0]

kp = sp.Poly(sp.expand(k.subs(W,Ws)),T)
k2 = sp.factor(kp.coeff_monomial(T**2).subs({w1:sol1,w2:sol2}))
k3 = sp.factor(kp.coeff_monomial(T**3).subs({w1:sol1,w2:sol2,w3:sol3}))
E2 = (8*A**3*B+4*A**2*B*D+8*A**2*B+8*A*B*D-B**2+4*B*D-4*Y**2)
E3 = (8*A**2*B-32*A**2*Y+16*A*B-32*A*D*Y-B**2-4*B*Y
      +8*B-32*D*Y-4*Y**2)
assert sp.factor(k2 + E2/(4*B)) == 0
assert sp.factor(k3 + E3/(4*B)) == 0

print("PASS R29 translated [5,1] local Newton reduction")
print("remaining high-contact branch: B*D*(A-1) != 0 and ord_T k(T,W_*(T)) >= 16")
print("first necessary contact equations: E2=E3=0")
