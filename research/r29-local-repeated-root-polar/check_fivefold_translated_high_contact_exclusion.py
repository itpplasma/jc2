#!/usr/bin/env python3
"""Exact scoped checker for exclusion of the translated [5,1] q=3 stratum.

Reconstructs the dimensionless Hensel branch from R29 note 01 and proves
that the legal high-contact branch cannot have ord_T k >= 16. In fact one of
K_2,...,K_6 is nonzero, so nu <= 6 and I(F,G)=8+nu <= 14 < 24.
"""
import sympy as sp

A,B,D,Y,T,W,y = sp.symbols('A B D Y T W y')

h = (
 -4*A**2*T**2*W**3-4*A*D*T**2*W**3+4*A*T**3*W**4
 -B*T*W+3*B*W**2+4*B*W+B
 +4*D*T**3*W**4-4*D*T**2*W**5
 -4*T**4*W**5+4*T**3*W**6+2*T*W**2*Y)

k = (
 -2*A**3*T**2-A**2*D*T**2
 +6*A**2*T**3*W-6*A**2*T**2*W**2
 +4*A*D*T**3*W-6*A*D*T**2*W**2
 -6*A*T**4*W**2+8*A*T**3*W**3
 -B*T+2*B*W+2*B
 -3*D*T**4*W**2+8*D*T**3*W**3-5*D*T**2*W**4
 +4*T**5*W**3-10*T**4*W**4+6*T**3*W**5
 -T**2*Y+2*T*W*Y)

# Hensel branch h(T,W_*(T))=0, W_*(0)=-1, through order six.
ws = sp.symbols('w1:7')
sol = {}
Wser = -1
K = {}
for n in range(1,7):
    Wser += ws[n-1]*T**n
    hn = sp.expand(h.subs(W,Wser)).coeff(T,n).subs(sol)
    wn = ws[n-1]
    # h_W(0,-1)=-2B, so each equation is linear in the new coefficient.
    den = sp.expand(hn).coeff(wn)
    num = sp.expand(hn).subs(wn,0)
    assert sp.factor(den + 2*B) == 0
    sol[wn] = sp.factor(-num/den)
    K[n] = sp.factor(sp.expand(k.subs(W,Wser)).coeff(T,n).subs(sol))

assert K[1] == 0
E2 = (8*A**3*B+4*A**2*B*D+8*A**2*B+8*A*B*D-B**2+4*B*D-4*Y**2)
E3 = (8*A**2*B-32*A**2*Y+16*A*B-32*A*D*Y-B**2-4*B*Y
      +8*B-32*D*Y-4*Y**2)
assert sp.factor(K[2] + E2/(4*B)) == 0
assert sp.factor(K[3] + E3/(4*B)) == 0

# --- Branch A=-1 ---------------------------------------------------------
# E2=E3=0 and B!=0 force B=-8 and Y^2=-16.
assert sp.factor(E2.subs(A,-1)) == -B**2-4*Y**2
assert sp.factor((E2-E3).subs(A,-1)) == 4*Y*(B+8)
modY = sp.Poly(Y**2+16,Y)

def rem_num_mod(expr, modulus, var):
    num, den = sp.fraction(sp.together(expr))
    rem = sp.rem(sp.Poly(sp.expand(num),var), modulus).as_expr()
    return sp.factor(rem), sp.factor(den)

r4a,den4a = rem_num_mod(K[4].subs({A:-1,B:-8}), modY, Y)
r5a,den5a = rem_num_mod(K[5].subs({A:-1,B:-8}), modY, Y)
assert den4a == 2048 and sp.factor(r4a-1536*(4*D+Y+8)) == 0
assert den5a == 8192 and sp.factor(r5a-2048*(3*D*Y+4*D-Y+44)) == 0
# K4=0 gives D=-(Y+8)/4; K5 then has numerator 48-8Y, coprime to Y^2+16.
last = sp.factor((3*D*Y+4*D-Y+44).subs(D,-(Y+8)/4))
assert sp.gcd(sp.Poly(sp.expand(last),Y), modY).degree() == 0

# --- Branch A!=-1 --------------------------------------------------------
# Put y=Y/B (B!=0). E2 solves for D and E3 becomes
# 8(A+1)S - B R = 0.
Dsimple = sp.factor((-8*A**3-8*A**2+4*B*y**2+B)/(4*(A+1)**2))
assert sp.factor(E2.subs({Y:B*y,D:Dsimple})) == 0
S = sp.expand(4*A**2*y+(A+1)**2)
R = sp.expand(4*A*y**2+4*A*y+A+32*y**3+4*y**2+12*y+1)
e3red = sp.factor(sp.together(E3.subs({Y:B*y,D:Dsimple})))
num_e3, den_e3 = sp.fraction(e3red)
assert sp.factor(num_e3 - B*(8*(A+1)*S-B*R)) == 0
assert den_e3 == A+1

# Helper: primitive numerator after a rational substitution.
def pnum(expr, *vars):
    num, den = sp.fraction(sp.cancel(expr))
    poly = sp.Poly(sp.expand(num), *vars, domain=sp.QQ)
    return sp.factor(poly.primitive()[1].as_expr())

# Generic subbranch R!=0. Since B!=0 and A!=-1, also S!=0 and
# B=8(A+1)S/R. Substitute this and D into K4,K5,K6.
Bexpr = sp.factor(8*(A+1)*S/R)
Dg = sp.factor(Dsimple.subs(B,Bexpr))
Rks = {}
for n in (4,5,6):
    expr = K[n].subs(Y,B*y).subs(D,Dsimple).subs(B,Bexpr)
    Rks[n] = pnum(expr,A,y)
R4,R5,R6 = Rks[4],Rks[5],Rks[6]

# Eliminate A twice. A common solution must lie over the gcd below.
r45 = sp.Poly(sp.resultant(R4,R5,A),y)
r46 = sp.Poly(sp.resultant(R4,R6,A),y)
g = sp.gcd(r45,r46).monic()
f6 = sp.Poly(1024*y**6+512*y**5+784*y**4+288*y**3+152*y**2+40*y+1,y)
expected = sp.Poly(y**4*(2*y+1)**4*(4*y**2+1)**2*f6.as_expr()**4,y).monic()
assert g == expected

# y=0 forces A=-1; y=-1/2 has no common A; 4y^2+1 also forces A=-1.
g0 = sp.groebner([sp.expand(R4.subs(y,0)),sp.expand(R5.subs(y,0)),sp.expand(R6.subs(y,0))],A,order='lex')
assert len(g0.polys)==1 and sp.factor(g0.polys[0].as_expr())==(A+1)**2
gm = sp.groebner([sp.expand(R4.subs(y,-sp.Rational(1,2))), sp.expand(R5.subs(y,-sp.Rational(1,2))), sp.expand(R6.subs(y,-sp.Rational(1,2)))], A, order='lex')
assert len(gm.polys)==1 and gm.polys[0].as_expr()==1
gq = sp.groebner([R4,R5,R6,4*y**2+1],A,y,order='lex')
assert [sp.factor(p.as_expr()) for p in gq.polys] == [A+1,4*y**2+1]

# On the sextic factor, the common zero scheme has R^2=0, hence every
# geometric point has R=0, contradicting the present R!=0 subbranch.
g6 = sp.groebner([R4,R5,R6,f6.as_expr()],A,y,order='lex')
assert sp.factor(g6.reduce(R**2)[1]) == 0

# Singular subbranch R=0. Then S=0. A cannot be 0, so
# y=-(A+1)^2/(4A^2). Substitution in R yields the sextic F(A)=0.
ys = sp.factor(-(A+1)**2/(4*A**2))
FA = sp.Poly(A**6-14*A**5-16*A**4-16*A**3-19*A**2-10*A-2,A)
numR,denR = sp.fraction(sp.factor(sp.together(R.subs(y,ys))))
assert sp.factor(numR - (A+1)*FA.as_expr()) == 0

Ds = sp.factor(Dsimple.subs(y,ys))
N4s = pnum(K[4].subs({Y:B*ys,D:Ds}),A,B)
N5s = pnum(K[5].subs({Y:B*ys,D:Ds}),A,B)
res_s = sp.Poly(sp.resultant(N4s,N5s,B),A)
assert sp.gcd(res_s,FA).degree() == 0

print('PASS translated [5,1] high-contact exclusion')
print('legal high-contact branch has nu<=6, hence I(F,G)=8+nu<=14<24')
