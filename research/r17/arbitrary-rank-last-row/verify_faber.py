import sympy as sp
from math import gcd
import json

x,y,t,p,S = sp.symbols("x y t p S")
ASSERTIONS = 0

def check(cond, msg):
    global ASSERTIONS
    ASSERTIONS += 1
    if sp.simplify(cond) is not sp.S.true and cond != True:
        raise AssertionError(msg + f": {sp.simplify(cond)}")

def jac(F,G):
    return sp.expand(sp.diff(F,x)*sp.diff(G,y)-sp.diff(F,y)*sp.diff(G,x))

def faber(P,d,m):
    # P monic y-degree d. Expand S^m=P^(m/d) at y=infinity and keep y>=0.
    if m == 0:
        return sp.Integer(1)
    A = sp.expand(P.subs(y,1/t) * t**d)
    ser = sp.series(A**sp.Rational(m,d), t, 0, m+1).removeO()
    out = 0
    for term in sp.expand(ser).as_ordered_terms():
        powt = term.as_powers_dict().get(t, sp.Integer(0))
        expS = int(powt) - m
        if expS <= 0:
            coeff = term / t**powt
            out += coeff * y**(-expS)
    return sp.expand(out)

def trace_mod_f(poly, f, d):
    cols=[]
    for j in range(d):
        rem=sp.rem(sp.Poly(sp.expand(poly*y**j),y), sp.Poly(f,y)).as_expr()
        cols.append([sp.expand(rem).coeff(y,i) for i in range(d)])
    M=sp.Matrix.hstack(*[sp.Matrix(c) for c in cols])
    return sp.simplify(sp.trace(M))

# E5.1: all-m commutator degree calibration.
for d in range(2,7):
    P = y**d
    for j in range(1,d+1):
        coeff = (j+1)*x**j + (2*j-1)*x + j
        P += coeff*y**(d-j)
    for m in range(0,8):
        Phi=faber(P,d,m)
        K=jac(P,Phi)
        deg=-10**9 if K==0 else sp.Poly(K,y).degree()
        check(deg <= d-2, f"degree bound d={d},m={m}")

# E5.2: composed polynomial-automorphism controls.
for d in range(2,6):
    h=x**2+x+1
    P=sp.expand(x+(y+h)**d)
    for k in range(0,3):
        Q=sp.expand(y+h+P**k)
        check(jac(P,Q)==1, f"automorphism jac d={d},k={k}")
        expr=sp.expand(Q)
        coeffs={}
        maxm=sp.Poly(Q,y).degree()
        for m in range(maxm,-1,-1):
            cm=sp.Poly(expr,y).coeff_monomial(y**m)
            coeffs[m]=sp.expand(cm)
            expr=sp.expand(expr-cm*faber(P,d,m))
        check(expr==0, f"Faber expansion d={d},k={k}")
        for m,cm in coeffs.items():
            check(sp.diff(cm,x)==0, f"constant Faber coeff d={d},k={k},m={m}")

# E5.3: exact rank-4 tame control and the false y-tail shortcut.
a=x+y**2
Q0=y+a
P0=sp.expand(a+Q0**2)
check(jac(P0,Q0)==1,"rank4 original jac")
P4=sp.expand(P0.subs(y,y-sp.Rational(1,2)))
Q4=sp.expand(Q0.subs(y,y-sp.Rational(1,2)))
check(sp.Poly(P4,y).degree()==4,"rank4 degree")
check(sp.Poly(P4,y).coeff_monomial(y**3)==0,"rank4 depressed")
check(jac(P4,Q4)==1,"rank4 depressed jac")
Phi2=faber(P4,4,2)
check(sp.expand(Q4-(Phi2-sp.Rational(1,2)))==0,"rank4 Q=Phi2-1/2")
A=sp.expand(P4.subs(y,1/t)*t**4)
root=sp.series(A**sp.Rational(1,2),t,0,7).removeO()
W_t=sp.expand(t**-2*root-sp.Rational(1,2)-Q4.subs(y,1/t))
W_ser=sp.series(W_t,t,0,5).removeO().expand()
wy3=sp.expand(W_ser.coeff(t,3))
check(sp.diff(wy3,x)==sp.Rational(1,2),"false y-tail slope is 1/2")

# Corrected S-coordinate inverse and W coefficients.
N=7
bs=sp.symbols("c1:"+str(N+1))
Y=S+sum(bs[j-1]*S**(-j) for j in range(1,N+1))
u=sp.symbols("u")
expr=sp.expand((P4.subs(y,Y)-S**4).subs(S,1/u)*u**4)
ser=sp.series(expr,u,0,N+3).removeO().expand()
sol={}
for bj in bs:
    found=False
    tmp=sp.expand(ser.subs(sol))
    poly=sp.Poly(tmp,u)
    for exponent in range(0,N+3):
        coeff=sp.expand(poly.coeff_monomial(u**exponent))
        if bj in coeff.free_symbols:
            ans=sp.solve(sp.Eq(coeff,0),bj, dict=False)
            if not ans:
                raise RuntimeError(("solve",bj,exponent,coeff))
            sol[bj]=sp.simplify(ans[0])
            found=True
            break
    if not found:
        break
Ysol=sp.expand(Y.subs(sol))
W_S=sp.expand(S**2-sp.Rational(1,2)-Q4.subs(y,Ysol))
Wu=sp.series(W_S.subs(S,1/u),u,0,5).removeO().expand()
omega={j:sp.simplify(Wu.coeff(u,j)) for j in range(1,5)}
check(omega[1]==-sp.Rational(1,2),"omega1")
check(omega[2]==sp.Rational(1,8),"omega2")
check(omega[3]==x/sp.Integer(4)+sp.Rational(1,16),"omega3")
check(omega[4]==0,"omega4")
check(sp.diff(omega[3],x)==sp.Rational(1,4),"correct S-tail slope")

# Trace/Faber formula through multiplication-matrix traces.
for d in range(2,6):
    P=y**d+sum(((j+1)*x**j+j)*y**(d-j) for j in range(1,d+1))
    f=sp.expand(P-p)
    for m in range(0,8):
        Phi=faber(P,d,m)
        tr=sp.factor(trace_mod_f(Phi,f,d))
        expected=d*p**(m//d) if m%d==0 else 0
        check(sp.expand(tr-expected)==0,f"trace d={d},m={m}")

print(json.dumps({
    "status":"PASS",
    "assertions":ASSERTIONS,
    "rank4_y_tail_slope":str(sp.diff(wy3,x)),
    "rank4_S_tail_slope":str(sp.diff(omega[3],x)),
    "rank4_omega":{str(k):str(v) for k,v in omega.items()},
}, indent=2))
