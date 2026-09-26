"""Exact, bounded oracles for the affine-Wronskian obstruction.

The proof is in result.md; finite cases below are controls, not its quantifier.
Run with: timeout 120s python3 verify_obstruction.py
"""
import json
import sympy as S

x, t, u = S.symbols('x t u')
a, b, b1, a2, H, ell = S.symbols('a b b1 a2 H ell', nonzero=True)
rho = 2*b/a
U = x*t**2 + rho*t

def delta(f):
    return S.expand((a*x*t+b)*S.diff(f, x)-a*t**2*S.diff(f, t)/2)

def D0(f):
    return S.expand((a2*x**2*t+b1*x)*S.diff(f, x)
                    +(-a2*x*t**2+(H-b1)*t)*S.diff(f, t))

def localized(f):
    return S.expand(f.subs(x, (u-rho*t)/t**2))

def coeff_t(f, j):
    return S.expand(f).coeff(t, j)

assert delta(U) == 0
assert S.simplify(localized(D0(U))
    - ((2*H-b1+a2*rho)*u-H*rho*t-a2*u**2/t)) == 0

# Derive, rather than assume, the two leading weighted pieces of D.
b2, a3, c0, c1 = S.symbols('b2 a3 c0 c1')
AA = a*x+a2*x**2+a3*x**3
BB = b+b1*x+b2*x**2
CC = c0+c1*x
Ds = AA*t+BB
Dt = -S.diff(AA,x)*t**2/2+(H-S.diff(BB,x))*t+CC
assert S.expand(S.diff(Ds,x)+S.diff(Dt,t)-H) == 0

def wtpart(f, weight):
    return S.Add(*(coef*x**i*t**j for (i,j),coef in S.Poly(f,x,t).terms()
                   if j-i == weight))

assert S.expand(wtpart(Ds,0)-(a*x*t+b)) == 0
assert S.expand(wtpart(Dt,2)+a*t**2/2) == 0
assert S.expand(wtpart(Ds,-1)-(a2*x**2*t+b1*x)) == 0
assert S.expand(wtpart(Dt,1)-(-a2*x*t**2+(H-b1)*t)) == 0

# Named oracle: forbidden Laurent coefficient in the next weighted equation.
residues = []
for M in (1,2,3,6,9):
    rhs = localized(ell*U**M-D0(U**M))
    got = S.factor(coeff_t(rhs,1))
    expected = M*H*rho*u**(M-1)
    assert S.simplify(got-expected) == 0
    residues.append({'M':M,'coefficient_t1':str(got)})
    # Deliberately remove the nonzero-divergence hypothesis: the obstruction dies.
    assert S.simplify(got.subs(H,0)) == 0

# Independent image oracle: delta=-a*t^2/2*d/dt in C[u,t,t^-1].
for i in range(5):
    for j in range(-8,9):
        image = S.expand(-a*t**2*S.diff(u**i*t**j,t)/2)
        assert coeff_t(image,1) == 0

# Positive boundary controls: the excluded hypotheses are necessary.
assert delta(U) == 0  # H=0, b!=0 admits a polynomial first integral.
def boundary_D(f):
    return S.expand(a*x*t*S.diff(f,x)+(-a*t**2/2+H*t)*S.diff(f,t))
assert S.expand(boundary_D(x*t**2)-2*H*x*t**2) == 0  # b=0.

# Same-source pullback of weighted target Euler: direct universal jet algebra.
p,q,ps,pt,qs,qt,pss,pst,ptt,qss,qst,qtt,h,k = S.symbols(
    'p q ps pt qs qt pss pst ptt qss qst qtt h k')
kap = ps*qt-pt*qs
US = h*p*qt-k*q*pt
VT = k*q*ps-h*p*qs
assert S.expand(US*ps+VT*pt-h*p*kap) == 0
assert S.expand(US*qs+VT*qt-k*q*kap) == 0
Ds_US = h*ps*qt+h*p*qst-k*qs*pt-k*q*pst
Dt_VT = k*qt*ps+k*q*pst-h*pt*qs-h*p*qst
assert S.expand(Ds_US+Dt_VT-(h+k)*kap) == 0

# Existing hostile prefix: its complete line Wronskian already fails.
p0 = t**4+t**3-t+S.Rational(31,64)
q0 = t**6+S.Rational(3,2)*t**5+S.Rational(3,8)*t**4-S.Rational(25,16)*t**3+t/16
K0 = S.expand(3*S.diff(p0,t)*q0-2*p0*S.diff(q0,t))
assert S.degree(K0,t) > 0
assert (p0.subs(t,1),q0.subs(t,1)) == (p0.subs(t,-1),q0.subs(t,-1))

# Constant weighted Wronskians themselves exist; the global step is essential.
pc = t**2+1
qc = t**3+S.Rational(3,2)*t
assert S.expand(3*S.diff(pc,t)*qc-2*pc*S.diff(qc,t)) == -3
rc, vc = S.Rational(2,3)*pc, qc
assert S.expand(rc*S.diff(qc,t)-S.diff(pc,t)*vc) == 1

# A nonconstant full determinant defeats the pullback's constant-divergence step.
badP, badQ = x*t, t
badJ = S.diff(badP,x)*S.diff(badQ,t)-S.diff(badP,t)*S.diff(badQ,x)
assert badJ == t
badU = S.cancel((2*badP*S.diff(badQ,t)-3*badQ*S.diff(badP,t))/badJ)
badV = S.cancel((3*badQ*S.diff(badP,x)-2*badP*S.diff(badQ,x))/badJ)
assert S.expand(S.diff(badU,x)+S.diff(badV,t)) == 2

print(json.dumps({
    'status':'PASS',
    'field':'Q(symbolic parameters)',
    'localized_ring':'C[u,t,t^-1]; t inverted, no source/chart transport',
    'next_weight_oracle':residues,
    'hostile_prefix_line_K':str(S.factor(K0)),
    'hostile_prefix_line_K_degree':int(S.degree(K0,t)),
    'boundary_controls':['H=0 first integral','b=0 eigenfunction',
                         'constant line Wronskian with Jacobian normal 1-jet',
                         'nonconstant Jacobian changes Euler divergence'],
    'universal_proof':'result.md; finite checks are not its proof'
},indent=2))
