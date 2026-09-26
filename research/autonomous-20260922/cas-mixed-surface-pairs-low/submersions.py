import sympy as s,json
from pathlib import Path
x,v,w=s.symbols('x v w');rel=v*v-v-x*x*w

def bracket(f,g):
 return s.expand(x*x*(s.diff(f,x)*s.diff(g,v)-s.diff(f,v)*s.diff(g,x))+(2*v-1)*(s.diff(f,x)*s.diff(g,w)-s.diff(f,w)*s.diff(g,x))+2*x*w*(s.diff(f,v)*s.diff(g,w)-s.diff(f,w)*s.diff(g,v)))
records=[]
for a in [-1,0,1]:
 for b in [-2,0,1]:
  for c in [-1,0,1]:
   F=x+(1+4*x*x*w)*w*w+a*x*w+b*v*w*w+c*x*v
   gb=s.groebner([rel,bracket(F,x),bracket(F,v),bracket(F,w)],v,w,x)
   rec={'a':a,'b':b,'c':c,'F':str(F),'critical_ideal_unit':list(gb)==[1],'gb':[str(z) for z in gb]}
   records.append(rec);print(a,b,c,rec['critical_ideal_unit'],flush=True)
Path(__file__).with_name('submersion-results.json').write_text(json.dumps(records,indent=2)+'\n')
