#!/usr/bin/env python3
"""Engine 1 (SymPy): Case A of the (4,14) cusp ceiling.
p=t^2+t^3+b t^4, H(p)=sum h_k p^k, q=deg<=14 truncation of H(p).
Free (h4,h5,h6); solve h7 (row 15), h_k (row 2k, k=8..12); odd rows
17,19,21,23,25 are linear forms r_m in (h4,h5,h6)."""
import sympy as sp, json, sys
t,b=sp.symbols('t b'); h4,h5,h6=sp.symbols('h4 h5 h6')
p=t**2+t**3+b*t**4
P=[sp.Integer(1)]
for k in range(1,14): P.append(sp.expand(P[-1]*p))
co=lambda e,m: sp.expand(e).coeff(t,m)
hs={4:h4,5:h5,6:h6}
def row(m): return sp.expand(sum(hs[k]*co(P[k],m) for k in hs))
R={}
for k,m in [(7,15),(8,16),(9,18),(10,20),(11,22),(12,24)]:
    lead=co(P[k],m); x=sp.Symbol('x'); hs[k]=x
    hs[k]=sp.expand(sp.solve(row(m),x)[0]); 
    for r in (17,19,21,23,25):
        if r not in R and r<2*(k+1): R[r]=row(r)   # row r needs h_k for 2k<=r
M=sp.Matrix([[sp.factor(sp.expand(R[r]).coeff(v)) for v in (h4,h5,h6)] for r in (17,19,21,23,25)])
for i,r in enumerate((17,19,21,23,25)):
    assert sp.expand(R[r]-sum(M[i,c]*v for c,v in enumerate((h4,h5,h6))))==0
out={}
out['r17_gcd']=str(sp.factor(sp.gcd(sp.gcd(M[0,0],M[0,1]),M[0,2])))
m2=[sp.factor(M.extract([0,1],c).det()) for c in ([0,1],[0,2],[1,2])]
out['rank_r17_r19_minor_gcd']=str(sp.factor(sp.gcd(sp.gcd(m2[0],m2[1]),m2[2])))
d3=sp.factor(M.extract([0,1,2],[0,1,2]).det()); out['det_17_19_21']=str(d3)
minors4=[sp.factor(M.extract(rows,[0,1,2]).det()) for rows in ([0,1,2],[0,1,3],[0,2,3],[1,2,3])]
g=minors4[0]
for m in minors4[1:]: g=sp.gcd(g,m)
out['gcd_3x3_minors_rows17to23']=str(sp.factor(g))
minors5=[]
import itertools
for rows in itertools.combinations(range(5),3):
    minors5.append(M.extract(list(rows),[0,1,2]).det())
g5=minors5[0]
for m in minors5[1:]: g5=sp.gcd(g5,sp.expand(m))
out['gcd_3x3_minors_rows17to25']=str(sp.factor(g5))
out['M']=[[str(x) for x in M.row(i)] for i in range(5)]
json.dump(out,open(sys.argv[1] if len(sys.argv)>1 else 'caseA_sympy.json','w'),indent=1)
for k in out:
    if k!='M': print(k,':',out[k])
