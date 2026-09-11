#!/usr/bin/env python3
"""Exact self-check for beta=7,s=13,r=7 Cantor e=2 exclusion."""
import sympy as sp


t=sp.symbols('t')
v2,v3,u,p14,c7=sp.symbols('v2 v3 u p14 c7', nonzero=True)
A,X,Y,P,Z=sp.symbols('A X Y P Z')
k=sp.symbols('k0:8')

# Constant normalization v0=1. Cantor e=2 gives lambda=c7.
V=v3*t**3+v2*t**2+1
R=c7*t**7+1
U=sp.expand((R-V**2)/(c7*t**2))
assert sp.Poly(U,t)==sp.Poly(
    t**5-v3**2/c7*t**4-2*v2*v3/c7*t**3-v2**2/c7*t**2
    -2*v3/c7*t-2*v2/c7,t)

K=u*t**8+sum(k[i]*t**i for i in range(8))
H=sp.expand((K**2*U+2*K*V-c7*t**2)/u**2)
Hp=sp.Poly(H,t)

# Solve degrees 20,...,13; only degree 14 has target p14.
sol={}
for deg,var in zip(range(20,12,-1),[k[7],k[6],k[5],k[4],k[3],k[2],k[1],k[0]]):
    target=p14 if deg==14 else 0
    expr=sp.factor(Hp.coeff_monomial(t**deg).subs(sol)-target)
    coeff=sp.factor(sp.diff(expr,var))
    assert coeff==2/u
    sol[var]=sp.factor(-expr.subs(var,0)/coeff)

H=sp.expand(H.subs(sol)); Hp=sp.Poly(H,t)
for deg in [20,19,18,17,16,15,13]:
    assert sp.factor(Hp.coeff_monomial(t**deg))==0
assert sp.factor(Hp.coeff_monomial(t**14)-p14)==0

# Forbidden degree 12 row; v3=0 must be impossible with c7*v2!=0.
H12=sp.factor(sp.together(Hp.coeff_monomial(t**12)).as_numer_denom()[0])
assert sp.factor(H12.subs(v3,0))==-20480*c7**6*v2**6

# N coefficients and the homogeneous beta-step rows j=0,1,2,3.
N=sp.expand(K.subs(sol)*U+V); Np=sp.Poly(N,t)
n=[sp.factor(Np.coeff_monomial(t**(13-i))) for i in range(14)]
def C(j):
    return sp.factor(sum(n[a]*n[b]*n[j-a-b]
        for a in range(j+1) for b in range(j-a+1)))
raw=[]
for j in [0,1,2,3]:
    e=sp.factor(C(j)+2*c7*Hp.coeff_monomial(t**(11-j)))
    raw.append(sp.factor(sp.together(e).as_numer_denom()[0]))

# Invariants A=v2^3/v3^2, X=v2^2*v3/c7, Y=u*v2*v3^2.
# Substitute v3=X*c7/v2^2 and u=Y*v2^3/(X^2*c7^2), then reduce v2^7.
v=sp.symbols('v', nonzero=True)
v7=A*X**2*c7**2
subs={v2:v,v3:X*c7/v**2,u:Y*v**3/(X**2*c7**2),p14:P}

def invariant_reduce(expr):
    expr=sp.expand(sp.together(expr.subs(subs)))
    terms=sp.Add.make_args(expr)
    parsed=[]; residues=set()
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
    num,_=invariant_reduce(expr)
    poly=sp.Poly(sp.expand(num),Y,P)
    D=poly.coeff_monomial(1)
    a=poly.coeff_monomial(Y)
    c=poly.coeff_monomial(Y*P)
    b=poly.coeff_monomial(Y**4)
    assert sp.expand(num-(D+a*Y+c*Y*P+b*Y**4))==0
    rows.append([D,a,c,b])

# Divide only common powers of c7, which is nonzero by hypothesis.
cpows=[]
for row in rows:
    g=sp.Poly(row[0],A,X,c7)
    for entry in row[1:]:
        g=sp.gcd(g,sp.Poly(entry,A,X,c7))
    fac=sp.factor(g.as_expr())
    # In these four rows the common factors are exactly c7^3,c7^5,c7^5,c7^7.
    cpows.append(fac)
assert cpows==[c7**3,c7**5,c7**5,c7**7]
rows=[[sp.factor(x/g) for x in row] for row,g in zip(rows,cpows)]

# Augmented determinant: columns are coefficients of Y,W=Y*P,S=Y^4 and -D.
M4=sp.Matrix([[r[1],r[2],r[3],-r[0]] for r in rows])
det=sp.factor(M4.det())
known=-2**48*A**16*X**11*c7**13
F=sp.factor(det/known)
Fp=sp.Poly(F,A,X,domain=sp.QQ)
assert Fp.degree(A)==13 and Fp.degree(X)==15 and len(Fp.terms())==45

# Cramer identity from first three rows, valid without dividing Delta.
Cmat=sp.Matrix([[r[1],r[2],r[3]] for r in rows[:3]])
rhs=sp.Matrix([-r[0] for r in rows[:3]])
CY=Cmat.copy(); CY[:,0]=rhs
CW=Cmat.copy(); CW[:,1]=rhs
DeltaY=sp.factor(CY.det()); DeltaW=sp.factor(CW.det())
Lraw=sp.factor(DeltaW-P*DeltaY)
L=sp.factor(Lraw/(-2**35*A**12*X**7*c7**9)).subs(P,Z/c7)
assert sp.Poly(L,Z).degree()==1

# The forbidden t^12 row is also linear in Z=c7*p14.
H12i,_=invariant_reduce(H12)
H12i=sp.factor((-H12i/c7**6).subs(P,Z/c7))
assert sp.Poly(H12i,Z).degree()==1

# Eliminate Z exactly; strip only known nonzero A^4.
M=sp.factor(sp.resultant(H12i,L,Z))
M=sp.factor(M/(-4096*A**4))
Mp=sp.Poly(M,A,X,domain=sp.QQ)
assert Mp.degree(A)==10 and Mp.degree(X)==12 and len(Mp.terms())==30

G=sp.gcd(Fp,Mp)
assert G.total_degree()==0

print('beta7 s13 r7 Cantor e2 exact certificate: PASS')
print('F degrees/terms: (13,15)/45')
print('G degrees/terms: (10,12)/30')
print('gcd_Q[A,X] = 1')
