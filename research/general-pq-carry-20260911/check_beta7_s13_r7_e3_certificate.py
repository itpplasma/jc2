#!/usr/bin/env python3
"""Exact self-check for beta=7,s=13,r=7 Cantor e=3 exclusion."""
import sympy as sp

t=sp.symbols('t')
v3,v4,u,p14,c7=sp.symbols('v3 v4 u p14 c7', nonzero=True)
A,X,Y,P=sp.symbols('A X Y P')
k=sp.symbols('k0:8')

V=v4*t**4+v3*t**3+1
R=c7*t**7+1
U=sp.factor((R-V**2)/(-v4**2*t**3))
assert sp.Poly(U,t)==sp.Poly(
    t**5+(-c7+2*v3*v4)/v4**2*t**4+v3**2/v4**2*t**3
    +2/v4*t+2*v3/v4**2,t)

K=u*t**8+sum(k[i]*t**i for i in range(8))
H=sp.expand((K**2*U+2*K*V+v4**2*t**3)/u**2)
Hp=sp.Poly(H,t)
sol={}
for deg,var in zip(range(20,12,-1),[k[7],k[6],k[5],k[4],k[3],k[2],k[1],k[0]]):
    target=p14 if deg==14 else 0
    expr=sp.factor(Hp.coeff_monomial(t**deg).subs(sol)-target)
    coeff=sp.factor(sp.diff(expr,var))
    assert coeff==2/u
    sol[var]=sp.factor(-expr.subs(var,0)/coeff)
H=sp.expand(H.subs(sol)); Hp=sp.Poly(H,t)
H12=sp.factor(sp.together(Hp.coeff_monomial(t**12)).as_numer_denom()[0])

N=sp.expand(K.subs(sol)*U+V); Np=sp.Poly(N,t)
n=[sp.factor(Np.coeff_monomial(t**(13-i))) for i in range(14)]
def C(j):
    return sp.factor(sum(n[a]*n[b]*n[j-a-b]
        for a in range(j+1) for b in range(j-a+1)))
raw=[]
for j in [0,1,2,3]:
    e=sp.factor(C(j)+2*c7*Hp.coeff_monomial(t**(11-j)))
    raw.append(sp.factor(sp.together(e).as_numer_denom()[0]))

# A=v3^4/v4^3, X=v3*v4/c7, Y=u*v4^2.
v=sp.symbols('v', nonzero=True)
subs={v3:v,v4:X*c7/v,u:Y*v**2/(X**2*c7**2),p14:P}
v7=A*X**3*c7**3

def inv_reduce(expr):
    ex=sp.expand(sp.together(expr.subs(subs)))
    terms=sp.Add.make_args(ex); parsed=[]; residues=set()
    for term in terms:
        pd=term.as_powers_dict(); e=int(pd.get(v,0))
        coeff=sp.simplify(term/v**e)
        parsed.append((e,coeff)); residues.add(e%7)
    assert len(residues)==1
    r=residues.pop(); out=0
    for e,coeff in parsed:
        out += coeff*v7**((e-r)//7)
    num,den=sp.fraction(sp.factor(sp.together(out)))
    return sp.factor(num),sp.factor(den)

rows=[]
for expr in raw:
    num,_=inv_reduce(expr)
    poly=sp.Poly(sp.expand(num),Y,P)
    D=poly.coeff_monomial(1)
    a=poly.coeff_monomial(Y)
    c=poly.coeff_monomial(Y*P)
    b=poly.coeff_monomial(Y**4)
    assert sp.expand(num-(D+a*Y+c*Y*P+b*Y**4))==0
    rows.append([D,a,c,b])

# Common c7 powers are nonzero and may be stripped.
expected=[c7**6,c7**7,c7**8,c7**9]
for i,row in enumerate(rows):
    g=sp.Poly(row[0],A,X,c7)
    for entry in row[1:]:
        g=sp.gcd(g,sp.Poly(entry,A,X,c7))
    assert sp.factor(g.as_expr())==expected[i]
    rows[i]=[sp.factor(x/expected[i]) for x in row]

M=sp.Matrix([[r[1],r[2],r[3],-r[0]] for r in rows])
det=sp.factor(M.det())
F=sp.factor(det/(2**43*A*X**28*c7**13))
Fp=sp.Poly(F,A,X,domain=sp.QQ)
assert Fp.degree(A)==4 and Fp.degree(X)==19 and len(Fp.terms())==55

# Forbidden row, also linear in Y,W=YP and with no Y^4 term.
hnum,_=inv_reduce(H12)
hp=sp.Poly(sp.expand(hnum),Y,P)
hrow=[hp.coeff_monomial(1),hp.coeff_monomial(Y),hp.coeff_monomial(Y*P),sp.Integer(0)]
assert sp.expand(hnum-(hrow[0]+hrow[1]*Y+hrow[2]*Y*P))==0
g=sp.Poly(hrow[0],A,X,c7)
for entry in hrow[1:3]:
    g=sp.gcd(g,sp.Poly(entry,A,X,c7))
assert sp.factor(g.as_expr())==c7**7
hrow=[sp.factor(x/c7**7) for x in hrow]

M2=sp.Matrix([[hrow[1],hrow[2],hrow[3],-hrow[0]]]
    +[[r[1],r[2],r[3],-r[0]] for r in rows[:3]])
det2=sp.factor(M2.det())
G=sp.factor(det2/(-2**43*A*X**28*c7**10))
Gp=sp.Poly(G,A,X,domain=sp.QQ)
assert Gp.degree(A)==4 and Gp.degree(X)==16 and len(Gp.terms())==42

assert sp.gcd(Fp,Gp).total_degree()==0

print('beta7 s13 r7 Cantor e3 exact certificate: PASS')
print('F degrees/terms: (4,19)/55')
print('G degrees/terms: (4,16)/42')
print('gcd_Q[A,X] = 1')
