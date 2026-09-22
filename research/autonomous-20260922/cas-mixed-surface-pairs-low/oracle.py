import sympy as s,json
from pathlib import Path
x,u=s.symbols('x u');v=x*x*u;w=u*(x*x*u-1)
results=[]
for k in [3,4]:
 for e in [0,1]:
  for c in [-1,1,2]:
   F=s.expand(w*w+x+x**(2*k-3)*v**e*w**k+c*x*x*v*w*w)
   gb=s.groebner([s.diff(F,x),s.diff(F,u)],u,x)
   assert list(gb)!=[1]
   # x=0: F_x=1, so the proper ideal's complex zero has x != 0.
   assert s.diff(F,x).subs(x,0)==1
   rec={'k':k,'e':e,'c':c,'chart_critical_groebner':[str(p) for p in gb]}
   results.append(rec);print(k,e,c,'proper chart critical ideal',len(gb.polys),flush=True)
Path(__file__).with_name('oracle-results.json').write_text(json.dumps(results,indent=2)+'\n')
