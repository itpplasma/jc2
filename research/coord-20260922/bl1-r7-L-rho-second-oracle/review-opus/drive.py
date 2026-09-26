import sys; sys.path.insert(0,'.')
from bm import *
import sympy as sp
def gapfile(expr,f1,xb,r,name):
    base,braids,rels=run(expr,xb,r,name)
    lab=[0 if abs(complex(sp.N(f1.subs({X:xb,Y:z}))))<1e-6 else 1 for z in base]
    n=len(base)
    def w2g(w): return "*".join(("g%d"%l if l>0 else "g%d^-1"%(-l)) for l in w) if w else "One(F)"
    s='F:=FreeGroup(%s);;\n'%(",".join('"g%d"'%i for i in range(1,n+1)))
    s+="".join("g%d:=F.%d;;\n"%(i,i) for i in range(1,n+1))
    s+="G_%s:=F/[%s];;\n"%(name,",".join(w2g(r) for r in rels if r))
    s+="lab_%s:=%s;;\n"%(name,str(lab))
    print("braids",name,[len(b) for b in braids],"labels",lab,file=sys.stderr)
    return s
out=""
C=Y**2-X**3
# a=1 correct sign: D: y^2 = x^3-3x/4-1/4
out+=gapfile(C*(Y**2-X**3+sp.Rational(3,4)*X+sp.Rational(1,4)),C,0.137-1.03j,0.05,"L1")
# author's sign (a=-1): y^2 = x^3-3x/4+1/4
out+=gapfile(C*(Y**2-X**3+sp.Rational(3,4)*X-sp.Rational(1,4)),C,0.137-1.03j,0.05,"Lm1")
# control: cuspidal cubic alone
out+=gapfile(C,C,0.137-1.03j,0.05,"C")
open('own.g','w').write(out)
