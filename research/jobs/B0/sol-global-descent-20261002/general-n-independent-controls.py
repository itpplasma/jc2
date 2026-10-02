import sympy as s
from math import gcd
T,P,Q,U,W=s.symbols('T P Q U W')
# Independent resultant and raw/key-basis mutation at the lowest allowed exponent.
A=-s.cancel(s.resultant(T**6-P,Q*T**5-T**14-1,T)/P**5)
assert s.cancel(A.subs({P:T**6,Q:T**9+T**-5}))==0
key=s.expand(s.rem(s.together(A*P**5),Q**2-P**3-U,Q)/P**5)
assert s.expand(key-(U**3-8*P**2-6*U/P-P**-5))==0
phi=T**9+T**-5-W*T**-6
Z=s.expand(((Q**2-P**3)**3-8*P**2).subs({P:T**6,Q:phi}))
terms=[]
for term in s.Add.make_args(Z):
    powers=term.as_powers_dict();terms.append((5*powers.get(T,0)+2*powers.get(W,0),term))
assert max(a for a,b in terms)==57
assert s.expand(sum(b for a,b in terms if a==57)+24*W*T**11)==0
raw=s.expand(((Q**2-P**3)**3-2*P**2).subs({P:T**6,Q:phi}))
assert raw.coeff(T,12)==6
# Direct conjugate-separation count retains resonances and nontrivial h.
for d,support,expected in [(6,[9,-5],(1,17)),(12,[18,12,-8],(2,38))]:
    h=gcd(d,*support)
    separation=sum(max(j for j in support if (a*j)%d) for a in range(1,d//h))
    assert (h,separation)==expected
print('Seven exact independent controls passed: Laurent resultant, key-basis truncation, raw-basis mutation, transverse coefficient, and h>1 resonance count.')
