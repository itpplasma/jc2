import sympy as S,json,time
u=S.symbols('u'); x=-u*(u+1)**2
rows=[]
for s in [13,14,16,17]:
 fs=[S.Poly(x**k,u) for k in range((s-1)//3+1)]+[S.Poly(u*x**k,u) for k in range((s-2)//3+1)]
 jets={c:[[f.diff((u,j)).eval(c)/S.factorial(j) for f in fs] for j in range(s)] for c in [S.S(0),-S.Rational(4,3)]}
 for a in range(1,s-1):
  for b in range(1,s-a):
   ns=S.polys.matrices.DomainMatrix.from_Matrix(S.Matrix(jets[0][:a]+jets[-S.Rational(4,3)][:b])).nullspace().to_Matrix()
   if not ns.rows: continue
   hs=[S.Poly(sum(v*f.as_expr() for v,f in zip(ns.row(i),fs)),u) for i in range(ns.rows)]
   fac=S.Poly(u**a*(3*u+4)**b,u)
   vs=[h.exquo(fac) for h in hs]; g=__import__("functools").reduce(S.gcd,vs).monic()
   if any(all(v.eval(c)==0 for v in vs) for c in [0,-S.Rational(4,3),-1,-S.Rational(1,3)]):continue
   repeated=S.gcd(g,g.diff())
   if repeated.degree()>0:
    print('FAIL',s,a,b,'dim',ns.rows,'gcd',S.factor(g.as_expr()),flush=True)
    rows.append(dict(s=s,a=a,b=b,gcd=str(S.factor(g.as_expr())),basis=[str(v.as_expr()) for v in vs]))
 print('done',s,flush=True)
open('research/coord-20260924/r7-nodal-quotient-gate/scan.json','w').write(json.dumps(rows,indent=2))
