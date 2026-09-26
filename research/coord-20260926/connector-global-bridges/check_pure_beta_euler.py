"""Exact checks for pure-beta source Euler compression; not a proof verifier.

The universal proof is in pure-beta-euler-frontier.md.  No P,Q degree census
or assumed Keller realization is used.  Run with Python 3 and SymPy.
"""
from __future__ import annotations
import json
import sympy as s

checks: list[str] = []
def zero(label: str, expr: s.Expr) -> None:
    z = s.factor(s.cancel(s.expand(s.powsimp(s.powdenest(expr, force=True), force=True))))
    if z != 0:
        raise AssertionError(f"{label}: {z}")
    checks.append(label)

def sign_reduce(expr: s.Expr, sig: s.Symbol) -> s.Expr:
    num, den = s.fraction(s.cancel(s.expand(expr)))
    return s.rem(num, sig**2 - 1, sig) / den

x,y,u,c,a,b,t,sig=s.symbols('x y u c a b t sig', nonzero=True)
n=s.symbols('n', integer=True, positive=True)
f=s.Function('f')(y)
X=u**(-n); Y=u**(n+1)*c-u
zero('symbolic constant chart Jacobian', s.diff(X,u)*s.diff(Y,c)+n)
D0=lambda F:(-u*s.diff(F,u)+n*c*s.diff(F,c))/(n-1)
zero('symbolic D0 x lift',D0(X)-n*X/(n-1))
zero('symbolic D0 y lift',D0(Y)+Y/(n-1))
H=f+a*(x*x*y**n-sig*x)+b*x*y**n
U=n*t*x+s.diff(H,y)
V=-t*y-s.diff(H,x)
zero('symbolic divergence',s.diff(U,x)+s.diff(V,y)-(n-1)*t)
xstar=(sig*a-t*y-b*y**n)/(2*a*y**n)
E=n*(a*a-t*t*y*y)+4*a*y**(n+1)*s.diff(f,y)-n*b*b*y**(2*n)-2*n*t*b*y**(n+1)
zero('symbolic vertical equilibrium',V.subs(x,xstar))
zero('symbolic horizontal eliminant',sign_reduce(U.subs(x,xstar)-E/(4*a*y**(n+1)),sig))
det=s.diff(U,x)*s.diff(V,y)-s.diff(U,y)*s.diff(V,x)
zero('symbolic determinant eliminant',sign_reduce(det.subs(x,xstar)-(s.diff(E,y)/(2*y)-(n+1)*E/(2*y*y)),sig))
# The zero-a branch has an equilibrium on y=0 and fixed negative determinant.
for q in range(2,8):
    ff=sum(s.Rational(j+1,j+2)*y**j for j in range(2*q+2))
    hh=ff+b*x*y**q
    uu=q*t*x+s.diff(hh,y); vv=-t*y-s.diff(hh,x)
    pt={x:-s.diff(ff,y).subs(y,0)/(q*t), y:0}
    zero(f'q={q} zero-a equilibrium x',uu.subs(pt,simultaneous=True))
    zero(f'q={q} zero-a equilibrium y',vv.subs(pt,simultaneous=True))
    dd=s.diff(uu,x)*s.diff(vv,y)-s.diff(uu,y)*s.diff(vv,x)
    zero(f'q={q} zero-a determinant',dd.subs(pt,simultaneous=True)+q*t*t)
    ee=s.expand(E.subs({n:q,f:ff}).doit())
    zero(f'q={q} fixed constant coefficient',ee.coeff(y,0)-q*a*a)
    zero(f'q={q} fixed quadratic coefficient',ee.coeff(y,2)+q*t*t)
    # Generator membership checks; complete bounded strip calibrations follow.
    xx=u**(-q); yy=u**(q+1)*c-u
    Z=x*y**q; B=x*(Z-(-1)**q)
    for name,g in [('Z',Z),('B',B),('yB',y*B)]:
        pull=s.expand(g.subs({x:xx,y:yy},simultaneous=True))
        for term in s.Add.make_args(pull):
            assert term.as_powers_dict().get(u,0)>=0,(q,name,term)
        checks.append(f'q={q} actual chart membership {name}')
    # Mutation: positive diagonal Keller eigenfield on the plane does not lift.
    # P=x,Q=y have J=1 but x is NOT in the chart ring.
    h,k=s.Integer(2),s.Integer(3)
    pot=(h-(h+k)*s.Rational(q,q-1))*x*y
    pp=s.expand(pot.subs({x:xx,y:yy},simultaneous=True))
    assert any(term.as_powers_dict().get(u,0)<0 for term in s.Add.make_args(pp))
    checks.append(f'q={q} membership-deletion mutation rejected')
# Positive/negative eigenweight control for the FIELD theorem, not source admission.
P0,Q0=x,y
Dsign=lambda F:n*t*x*s.diff(F,x)-t*y*s.diff(F,y)
zero('signed-weight field control x', Dsign(P0)-n*t*P0)
zero('signed-weight field control y', Dsign(Q0)+t*Q0)
zero('signed-weight field control Jacobian',s.diff(P0,x)*s.diff(Q0,y)-s.diff(P0,y)*s.diff(Q0,x)-1)
# Dropping polynomial f defeats the fixed quadratic-coefficient premise.
q=3; rho=s.symbols('rho', nonzero=True)
f_bad=-(rho+q*t*t)/(4*a*y)
Ebad=s.expand((q*(a*a-t*t*y*y)+4*a*y**(q+1)*s.diff(f_bad,y)))
zero('rational-f mutation hits spectral quadratic',Ebad-(q*a*a+rho*y*y))
assert s.denom(s.cancel(f_bad)).has(y)
checks.append('rational-f mutation rejected by polynomial hypothesis')
# First outside-strip field: regular on both charts, positive equilibrium,
# and a rational first integral.  This is not a Keller-pair realization.
for q in [2,3,4,5]:
    hh,kk=s.Integer(2),s.Integer(3); tt=(hh+kk)/s.Integer(q-1)
    aa=(-1)**q*(kk+tt); z=x*y**q; B=x*(z-(-1)**q)
    HH=aa*y*B
    UU=q*tt*x+s.diff(HH,y); VV=-tt*y-s.diff(HH,x)
    zero(f'q={q} outside-strip linear x',s.diff(UU,x).subs({x:0,y:0})-hh)
    zero(f'q={q} outside-strip linear y',s.diff(VV,y).subs({x:0,y:0})-kk)
    I=x**(kk*(q-1))*((-1)**q-z)**(kk*(q+1)+2*hh)/y**(hh*(q-1))
    zero(f'q={q} outside-strip rational first integral',UU*s.diff(I,x)+VV*s.diff(I,y))
# Exact finite linear-algebra calibrations of the complete strip lemma.
for q in range(2,6):
    for degree in sorted({q-1,q,q+1,2*q-1}):
        monomials=[x**i*y**j for i in range(5) for j in range(degree+1)]
        column_maps=[]; negative_keys=set()
        for mon in monomials:
            pull=s.expand(mon.subs({x:u**(-q),y:u**(q+1)*c-u},simultaneous=True))
            coeffs={}
            for term in s.Add.make_args(pull):
                powers=term.as_powers_dict()
                eu,ec=powers.get(u,0),powers.get(c,0)
                if eu<0:
                    coeffs[(eu,ec)]=coeffs.get((eu,ec),0)+term/(u**eu*c**ec)
                    negative_keys.add((eu,ec))
            column_maps.append(coeffs)
        rows=sorted(negative_keys)
        M=s.Matrix([[col.get(key,0) for col in column_maps] for key in rows])
        expected=[y**j for j in range(degree+1)]
        for j in range(max(0,degree-q+1)):
            expected.extend([y**j*x*y**q,y**j*(x*x*y**q-(-1)**q*x)])
        Ecols=s.Matrix.hstack(*[s.Matrix([s.Poly(e,x,y).coeff_monomial(mon) for mon in monomials]) for e in expected])
        assert M*Ecols==s.zeros(len(rows),len(expected))
        assert Ecols.rank()==len(expected)
        assert M.rank()==len(monomials)-len(expected)
        checks.append(f'q={q},D={degree} complete bounded strip kernel')
print(json.dumps({'status':'PASS','sympy':s.__version__,'checks':checks,
 'named_checks_passed':len(checks),
 'scope':'Exact symbolic identities plus finite controls. No independent proof review; no hypothetical source constructed.'},indent=2))
