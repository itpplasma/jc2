"""Independent binomial expansion and a shared-parameter inconsistency oracle."""
from fractions import Fraction as F
import json
import sieve


def binomial_series(f, exponent, degree):
    if degree < 0:
        return []
    answer = [F(0)]*(degree+1)
    power = [F(1)]
    factor = F(1)
    terms = [(i,v) for i,v in enumerate(f) if i and v]
    for k in range(degree+1):
        for i,v in enumerate(power):
            answer[i] += factor*v
        next_power = [F(0)]*min(degree+1,len(power)+len(f)-1)
        for i,v in enumerate(power):
            for j,w in terms:
                if i+j<=degree:
                    next_power[i+j] += v*w
        power = next_power
        factor *= (exponent-k)/F(k+1)
    return answer


checks = 0
c = [F(1,2),0,-1,0,0,0,1,0,0,0,1,0]
alpha,beta = 1,3
for z, rows in sieve.sample_rows(alpha,beta,1,-1,c,[1,2]):
    # Independently expand the defining D^6 and perturbations at this z.
    root = [F(0)]*4
    root[0],root[1],root[3] = F(1),-z**-2,z**3
    f = [F(1)]
    for _ in range(6):
        out = [F(0)]*(len(f)+3)
        for i,v in enumerate(f):
            for j,w in enumerate(root):
                out[i+j] += v*w
        f = out
    for r in range(6):
        f[r+2] += c[r]*z**(-1-2*r)
    f[18] += z**3
    f[17] += z**-1
    for column,h in enumerate((*sieve.verify_tuple.HS,0)):
        offset = 27-3*h
        expansion = binomial_series(f,F(9-h,6),offset+16)
        for l in range(1,17):
            expected = expansion[offset+l] if offset+l>=0 else F(0)
            assert rows[l-1][column] == expected
            checks += 1

# Every fiber is solvable; their common unknown is not.
rows = [[F(1),F(-1)],[F(1),F(-2)]]
assert sieve.refine.contradiction(rows[:1]) is None
assert sieve.refine.contradiction(rows[1:]) is None
cert = sieve.refine.contradiction(rows)
assert cert and sieve.refine.verify(rows,cert)
checks += 3
print(json.dumps({'status':'PASS','checks':checks,
                  'oracle':'independent binomial expansion at two samples; exact common-parameter contradiction'}))
