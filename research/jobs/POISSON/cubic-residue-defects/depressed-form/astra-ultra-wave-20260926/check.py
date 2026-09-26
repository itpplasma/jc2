#!/usr/bin/env python3
"""Exact algebra controls for the depressed-cubic source-adapter packet.

Target: cube defects, native boundary restrictions, and failure of the q shift.
Field: Q in the controls, Q(a,b,c0,c1,c2,e0,e1,e2,e3,v) for identities.
Variable order: q,w; Laurent expressions are interpreted in Q(w)(q).
No degree search, numerical root finder, or mate-existence assertion occurs.
"""
import json
import sympy as s

q, w, r, v, a, b = s.symbols("q w r v a b")
c0, c1, c2, e0, e1, e2, e3 = s.symbols("c0 c1 c2 e0 e1 e2 e3")
A = w-v
B = a*w+b
C = c0+c1*w+c2*w**2
E = e0+e1*w+e2*w**2+e3*w**3
T = w*(w-1)
S = q**3*A**3+q**2*A**2*B+q*A*C+E
U = q*A+B/3
D2 = C-B**2/3
D3 = E-B*C/3+2*B**3/27

def zero(expr):
    return s.cancel(expr) == 0

assert zero(S-(U**3+D2*U+D3))
# Deliberate mutation of the standard depressed-cubic coefficient is detected.
assert not zero(S-(U**3+D2*U+E-B*C/3+B**3/27))

controls = []
def control(name, bc, cc, ec, expected_d2, expected_d3, shift_native):
    av = w-2
    uc = q*av+bc/3
    sc = q**3*av**3+q**2*av**2*bc+q*av*cc+ec
    assert zero(sc-(uc**3+expected_d2*uc+expected_d3))
    assert zero(cc-bc**2/3-expected_d2)
    assert zero(ec-bc*cc/3+2*bc**3/27-expected_d3)
    # Intrinsic boundary derivatives on B2: dw=0 at q=0, w=0 or 1.
    assert cc.subs(w, 0) != 0
    assert -2*cc.subs(w, 0) != 0
    native_F = r*w**2+sc
    assert s.diff(native_F,r).subs({q:0,w:1}) == 1
    shift = s.cancel(q+bc/(3*av))
    denominator = s.fraction(shift)[1]
    assert (s.degree(denominator,w)==0) == shift_native
    # A polynomial in a single q*K(w), with top coefficient A^3,
    # necessarily has constant ratios f2/A^2 and f1/A and constant f0.
    ratios = [s.Poly(sc,q).coeff_monomial(q**2)/av**2,
              s.Poly(sc,q).coeff_monomial(q)/av, sc.subs(q,0)]
    literal = all(zero(s.diff(s.cancel(x),w)) for x in ratios)
    controls.append({"name":name,"defects":[str(expected_d2),str(expected_d3)],
                     "boundary_q_derivative":str(-2*cc.subs(w,0)),
                     "literal_one_positive_monomial":literal,
                     "shift_regular":shift_native})
    return literal

# Falsifier of constants => positive monomial; native boundary regular.
assert not control("constant_defects_nonconstant_B",3*w,3*w**2+1,
                   w**3+w,s.Integer(1),s.Integer(0),False)
# The stronger zero-defect premise does not fix the inference.
assert not control("zero_defects_nonconstant_B",3*(w+1),3*(w+1)**2,
                   (w+1)**3,s.Integer(0),s.Integer(0),False)
# Substantive repair: B divisible by A makes q' regular, but not an automorphism.
assert not control("regular_shift_repair",3*(w-2),3*(w-2)**2+1,
                   (w-2)**3+(w-2),s.Integer(1),s.Integer(0),True)
# Positive control for the corrected criterion.
assert control("constant_B_positive_control",s.Integer(3),s.Integer(4),
               s.Integer(2),s.Integer(1),s.Integer(0),False)

# Repair q'=q+1, w'=w requires r'=T/(q+1)^2: pole at native q=-1,w=2,r=2.
assert ((q*q*r-T).subs({q:-1,w:2,r:2})) == 0
assert T.subs(w,2) == 2
assert s.fraction(T/(q+1)**2)[1].subs(q,-1) == 0
# Poisson compatibility fails for every nonzero additive h(w).
h = s.symbols("h")
assert s.Poly(s.expand(q*q-(q+h)**2),q).coeff_monomial(q) == -2*h

# Generic fiber identity for U=(q+beta)(w-v)+gamma, beta != 0.
beta, gamma, t = s.symbols("beta gamma t")
tau = t-gamma
wf = v+tau/(q+beta)
rf = s.cancel(wf*(wf-1)/q**2)
assert zero((q+beta)*(wf-v)+gamma-t)
assert zero(q*q*rf-wf*(wf-1))
assert zero((wf-v)/tau-1/(q+beta))
# Explicit q inverse obtained from q^2*r*(q+beta)^2 expansion.
K = (v*beta+tau)*((v-1)*beta+tau)
L = 2*v*(v-1)*beta+(2*v-1)*tau
qinverse = (q*rf*(q+beta)**2-v*(v-1)*q-L)/K
assert zero(qinverse-1/q)

# Repaired literal corner: common critical equation AH'+2H and bad-root values.
H = w**3*(w-1)
R = 6*w**2-(5+4*v)*w+3*v
assert zero(A*s.diff(H,w)+2*H-w**2*R)
assert R.subs(w,0) == 3*v
assert zero(R.subs(w,1)-(1-v))
assert zero(R.subs(w,v)-2*v*(v-1))
assert R.subs({v:1,w:s.Rational(1,2)}) == 0
print(json.dumps({"status":"PASS","controls":controls,
                  "scope":"Exact algebra controls only; proof is in result.md."},indent=2))
