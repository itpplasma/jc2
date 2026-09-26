"""Exact local oracle, not a polynomial Keller realization or universal proof."""
import sympy as s

t,z=s.symbols('t z')
def val(f):
    f=s.cancel(f)
    if f==0: return s.oo
    num,den=s.fraction(f)
    return min(m[0] for m in s.Poly(num,t).monoms())-min(m[0] for m in s.Poly(den,t).monoms())

tests=0
for e in range(2,6):
    def D(f): return s.cancel(s.diff(f,t)/(e*t**(e-1)))
    tower=[t]
    for n in range(1,5):
        tower.append(D(tower[-1]))
        assert val(tower[n])==1-n*e
        assert val(t**(n*e-1)*tower[n])==0
        assert val(t**(n*e-2)*tower[n])==-1  # deliberately insufficient denominator
        tests+=3
    minima=[s.oo]*5
    for a in range(2*e+3):
        for b in range(3):
            f=t**a*z**b
            for i in range(5):
                for j in range(5-i):
                    h=s.diff(f,z,j)
                    if i+j>0:
                        minima[i+j]=min(minima[i+j],val(h))
                        assert val(h)>=1-(i+j)*e
                        tests+=1
                f=D(f)
    assert minima[1:]==[1-n*e for n in range(1,5)]
    # Damping by the target equation h=t^e makes both operators integral and tangent.
    for a in range(2*e+3):
        for b in range(3):
            f=t**a*z**b
            for g in (t**e*D(f),t**e*s.diff(f,z)):
                assert g==0 or val(g)>=1
                tests+=1
# Unramified and resonant mutations show why the hypotheses are essential.
assert s.diff(t,t,2)==0
for e in range(2,6):
    f=t**e
    first=s.cancel(s.diff(f,t)/(e*t**(e-1)))
    assert first==1 and s.diff(first,t)==0
    tests+=2
print(f'PASS: {tests} exact assertions; e=2..5, jet order=1..4.')
print('PASS: sharp clearing order ne-1; lowering it by one leaves a pole.')
print('PASS: target-equation damping preserves the local ring and boundary ideal.')
print('PASS: e=1 and valuation-e mutations terminate, as required.')
print('SCOPE: finite local algebra controls only; no polynomial Keller source constructed.')
