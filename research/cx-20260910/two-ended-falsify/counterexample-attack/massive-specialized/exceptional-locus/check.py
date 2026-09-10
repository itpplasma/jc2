"""Independent binomial/symbolic controls for complex-axis projection."""
import hashlib,json,sys
from pathlib import Path
import sympy as s
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import oracle
import slice as p
prime=oracle.PRIME

def red(q):return int(q.numerator)*pow(int(q.denominator),-1,prime)%prime

def main():
 checks=0
 for alpha,beta in ((5,9),(7,11)):
  rows,m,d=p.build(alpha,beta,1,-1,[0]*6,[0,0,0,0,0,1]);first=p.minor(m,d,tuple(range(8)))
  for T,Y in ((0,0),(2,7),(-3,-2)):
   root=[0]*(beta+1);root[0]=1;root[alpha]=-1%prime;root[beta]=1;f=[1]
   for _ in range(6):f=oracle.mul(f,root,6*beta)
   f[7]=(f[7]+T)%prime;f[6*beta-1]=(f[6*beta-1]+Y)%prime
   want=[[0]*8 for _ in rows]
   for j,h in enumerate(p.HS):
    k0=beta*(9-h);v=oracle.binomial_power(f,(9-h)*pow(6,-1,prime)%prime,k0+max(rows))
    for i,l in enumerate(rows):want[i][j]=v[k0+l]
   got=[[red((a+Y*b)(T)) for a,b in zip(r,dr)] for r,dr in zip(m,d)]
   assert got==want;checks+=len(rows)*8
   expected=int(s.Matrix(want[:8]).det())%prime
   assert sum(red(v(T))*pow(Y,j,prime) for j,v in enumerate(first))%prime==expected;checks+=1
   got[0][0]=(got[0][0]+1)%prime;assert got!=want;checks+=1
 x=p.P([0,1]);one=p.P([1]);zero=p.P([])
 assert p.monic(p.sylvester([x],[x]))==x;checks+=1
 assert not p.sylvester([], [one]);checks+=1
 assert len(p.ygcd([one,x],[p.P([2]),x],x))==1;checks+=1
 assert p.ygcd([zero,x],[-x,x],x)==[];checks+=1
 # All-complex parameter root, not an integer-box test: T^2+1, Y=T.
 q=x*x+1;f=[-x,one];g=[one,zero,one]
 common=p.ygcd(f,g,q);assert len(common)==2;checks+=1
 try:p.ygcd([x,one],[zero,x],x*(x-1));raise AssertionError('missing rank chart')
 except p.SplitLocus as e:assert p.monic(e.args[0])==x;checks+=1
 # Bareiss polynomial determinant is checked independently by SymPy.
 T=s.Symbol('T');mat=[[x,one,p.P([2])],[one,x+1,x*x],[zero,one,x-2]]
 expected=s.Poly(s.Matrix([[sum(s.Rational(str(c))*T**j for j,c in enumerate(v.coeffs())) for v in row] for row in mat]).det(),T)
 assert p.enc(p.det(mat))==[str(expected.nth(i)) for i in range(expected.degree()+1)];checks+=1
 out={'status':'PASS','checks':checks,'oracle':'independent truncated binomial products and SymPy determinants; unused interpolation points; complex-root, degree-drop, rank-drop and corruption controls','slice_sha256':hashlib.sha256(Path(p.__file__).read_bytes()).hexdigest()}
 Path(__file__).with_name('check-evidence.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
