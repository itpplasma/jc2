"""Exact controls; no finite cutoff certifies the uniform theorem."""
import json
import sympy as S
u,c,x,y,s,t,k,z=S.symbols('u c x y s t k z')
checks=[]
def check(name,condition):
    assert condition,name
    checks.append(name)
def eq(a,b):return S.cancel(a-b)==0
def polynomial(f):
    return not S.denom(S.cancel(f)).has(u,c)
cases=[(1,2,-u**2),(1,5,2*u**2+u**4),(2,5,-2*u**3+u**4),
       (3,7,u**2+u**5),(3,2,-u**4),(4,4,u**2)]
for q,e,phi in cases:
    n=q+e;r=min(S.Poly(phi,u).monoms())[0]
    amin=max(0,(e+r-1)//r-1)
    X=u**(-q);Y=phi+u**n*c
    for a in {amin,amin+1,max(0,amin-1)}:
        label=f'q={q},e={e},r={r},a={a}'
        # Solve the inverse source Jacobian, independently of formula (L).
        M=S.Matrix([[S.diff(X,u),S.diff(X,c)],[S.diff(Y,u),S.diff(Y,c)]])
        du,dc=[S.cancel(v) for v in M.inv()*S.Matrix([Y**a,0])]
        hand_du=-Y**a*u**(q+1)/q
        hand_dc=Y**a*(u**(1-e)*S.diff(phi,u)+n*u**q*c)/q
        check(label+': lifted field',eq(du,hand_du) and eq(dc,hand_dc))
        check(label+': sharp chart threshold',polynomial(du) and polynomial(dc)==((a+1)*r>=e))
        if (a+1)*r>=e:
            exponent=(a+1)*r-e
            lc=S.Poly(phi,u).coeff_monomial(u**r)
            check(label+': leading boundary coefficient',eq(S.limit(dc/u**exponent,u,0),S.Rational(r,q)*lc**(a+1)))
        if q==1:
            C=x**n*y-x**n*phi.subs(u,1/x)
            direct=(y**a*S.diff(C,x)).subs({x:X,y:Y},simultaneous=True)
            check(label+': original-field sharpness',eq(direct,dc))

# Selected carrier: compare actual source derivatives with chart derivatives.
source=[t,s*t,s**2*t,s**3*t+s]
chart=[u**3*c-u**2,u**2*c-u,u*c-1,c]
def lift(f):return S.expand(f.subs({s:1/u,t:u**3*c-u**2},simultaneous=True))
def D(f):return S.expand(-u**2*S.diff(f,u)+(-2+3*u*c)*S.diff(f,c))
for j,(f,g) in enumerate(zip(source,chart)):
    h=g
    for order in range(5):
        check(f'generator {j}, jet {order}',eq(h,lift(S.diff(f,s,order))))
        h=D(h)
    check(f'generator {j} terminates',eq(h,0))
for order in range(1,5):
    h=u
    for _ in range(order):h=D(h)
    check(f'cover coordinate is not nilpotent, order {order}',eq(h,(-1)**order*S.factorial(order)*u**(order+1)))

# Recompute full source and chart determinants of known non-Keller controls.
v=k**2*(k-1);p=S.diff(v,k);a0=S.Rational(-4,27)
def jac(A,B,V,W):return S.expand(S.diff(A,V)*S.diff(B,W)-S.diff(A,W)*S.diff(B,V))
for m in [1,2,3]:
    Sm=(3*k+1)*sum((v/a0)**j for j in range(m))/4
    qm=(k-1)*Sm
    check(f'm={m}: moment composition identity',eq(p**2*qm,v*(1-(v/a0)**m)))
    P=s*p.subs(k,s**2*t+1);Q=t*Sm.subs(k,s**2*t+1)
    A=lift(P);B=lift(Q)
    check(f'm={m}: full source Jacobian',eq(jac(P,Q,s,t),1-(m+1)*(v.subs(k,s**2*t+1)/a0)**m))
    check(f'm={m}: both full chart pullbacks polynomial',polynomial(A) and polynomial(B))
    check(f'm={m}: full chart Jacobian',eq(jac(A,B,c,u),u*(1-(m+1)*(v.subs(k,c*u)/a0)**m)))
    check(f'm={m}: source control genuinely non-Keller',S.Poly(jac(P,Q,s,t),s,t).total_degree()>0)
    for j in range(3):
        moment=S.integrate(p*(p**2*qm)**j,(k,0,1))
        check(f'm={m}, j={j}: exact moment endpoint',moment==0)
check('wrong selected boundary coefficient rejected',not eq(D(c),2+3*u*c))
print(json.dumps({'scope':'exact bounded identity, threshold, source-action and control checks','passed':len(checks),'checks':checks},indent=2))
