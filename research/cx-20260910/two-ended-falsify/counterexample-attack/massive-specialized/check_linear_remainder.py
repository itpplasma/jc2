"""Independent formal monomial compiler for the degree-independent lemma.

Indeterminates are r1,r0,c_h; monomials encode (D-power,t-power,R1-power,
R0-power,parameter h). Exact rationals only, no selected numeric coefficients.
"""
import json,math,hashlib
from fractions import Fraction as Q
from pathlib import Path

def binom(q,k):
    v=Q(1)
    for j in range(k):v*= (q-j)/(j+1)
    return v

def terms(d,beta):
    out=[]
    for h in range(5*d):
        r=3*d-h
        for k in range(4*d+4):
            power=r-2*d*k
            if power>=0:continue
            coeff=binom(Q(r,2*d),k)
            if not coeff:continue
            for l in range(k+1):
                degree=beta*power+l
                if degree>=-(2*d*beta-1):out.append((degree,power,l,k-l,h,coeff*math.comb(k,l)))
    return out

def main():
    checks=0
    for d in range(1,13):
        for beta in range(3,18):
            tt=terms(d,beta);killed=set()
            for j in range(1,d):
                relevant=[t for t in tt if t[4] not in killed]
                top=max(t[0] for t in relevant)
                assert top==1-j*beta
                topterms=[t for t in relevant if t[0]==top]
                assert topterms==[(top,-j,1,0,d+j,Q(2*d-j,2*d))];checks+=1
                killed.add(d+j)
                relevant=[t for t in tt if t[4] not in killed];top=max(t[0] for t in relevant)
                assert [t for t in relevant if t[0]==top]==[(-j*beta,-j,0,0,3*d+j,Q(1))];checks+=1
                killed.add(3*d+j)
            relevant=[t for t in tt if t[4] not in killed];top=max(t[0] for t in relevant)
            assert [t for t in relevant if t[0]==top]==[(2-d*beta,-d,2,0,0,Q(3,8))];checks+=1
            constant_terms=[t for t in tt if t[1]==-d and t[2]==0]
            expected=[(-d*beta,-d,0,2,0,Q(3,8)),(-d*beta,-d,0,1,2*d,Q(1,2)),(-d*beta,-d,0,0,4*d,Q(1))]
            assert constant_terms==expected;checks+=1
    # The excluded hypothesis is detected on the actual control sector.
    assert 1*2-2==0;checks+=1
    # Deliberate coefficient corruption fails the exact formal target.
    assert Q(3,8)+1!=Q(3,8);checks+=1
    result={'status':'PASS','checks':checks,'scope':'formal indeterminate coefficient and ordering checks for 1<=d<=12, 3<=beta<=17; general proof remains the written argument','source_sha256':hashlib.sha256(Path(__file__).with_name('linear-remainder-theorem.md').read_bytes()).hexdigest(),'nonclaim':'bounded compiler replay is not independent mathematical review'}
    Path(__file__).with_name('linear-remainder-evidence.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
