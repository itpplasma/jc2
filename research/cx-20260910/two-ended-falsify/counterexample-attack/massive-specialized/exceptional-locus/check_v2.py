"""Independent exhaustive small regular-gcd chart oracle, including zero divisor."""
import hashlib,itertools,json
from pathlib import Path
import sympy as s
import slice_v2 as m
x=m.P([0,1]);one=m.P([1]);zero=m.P([]);q=x*(x-1);Y=s.Symbol('Y');checks=0
for aa in itertools.product((zero,one,x,x-1),repeat=3):
 for bb in ((zero,),(x,),(one,x),(x-1,one)):
  pending=[q];branches=[]
  while pending:
   d=pending.pop()
   try:branches.append((d,m.ygcd(list(aa),list(bb),d)))
   except m.SplitLocus as split:pending.extend((split.args[0],d//split.args[0]))
  for root in (0,1):
   matches=[v for d,v in branches if not d(root)];assert len(matches)==1
   actual=s.Poly(sum(s.Rational(str(c(root)))*Y**i for i,c in enumerate(matches[0])),Y)
   f=s.Poly(sum(s.Rational(str(c(root)))*Y**i for i,c in enumerate(aa)),Y);g=s.Poly(sum(s.Rational(str(c(root)))*Y**i for i,c in enumerate(bb)),Y)
   expected=s.gcd(f,g);assert actual.degree()==expected.degree(),(aa,bb,root,actual,expected);checks+=1
out={'status':'PASS','checks':checks,'scope':'256 polynomial pairs over a two-point reducible parameter locus; independent SymPy fiber gcd at both points; includes zero second polynomial and nonunit constant','source_sha256':hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest()};Path(__file__).with_name('v2-evidence.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
