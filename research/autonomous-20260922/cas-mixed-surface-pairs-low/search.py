import sympy as s,json,hashlib
from pathlib import Path
x,v,w,u=s.symbols('x v w u'); rel=v*v-v-x*x*w

def nf(f):return s.rem(s.Poly(s.expand(f),v),s.Poly(rel,v)).as_expr().expand()
def bracket(f,g):
 return nf(x*x*(s.diff(f,x)*s.diff(g,v)-s.diff(f,v)*s.diff(g,x))+(2*v-1)*(s.diff(f,x)*s.diff(g,w)-s.diff(f,w)*s.diff(g,x))+2*x*w*(s.diff(f,v)*s.diff(g,w)-s.diff(f,w)*s.diff(g,v)))
def chart(f):return s.expand(f.subs({v:x*x*u,w:u*(x*x*u-1)},simultaneous=True))
def jac(f,g):return s.expand(s.diff(f,x)*s.diff(g,u)-s.diff(f,u)*s.diff(g,x))
# Rational field positive, mutation, independent plane oracle.
assert s.cancel(x*x*(s.diff(x,x)*s.diff(v/x**2,v)))==1
assert chart(v)==x*x*u
assert jac(x,u)==1 and jac(x,2*u)==2
for f,g in [(v*w+x,w*w+x*v),(w*w+x*v*w**3+x,x*x*w+v*w**2)]:
 assert chart(bracket(f,g))==jac(chart(f),chart(g))
assert bracket(x,v)==x*x
basis=[x**i*v**e*w**j for j in range(6) for e in range(2) for i in range(5)]
rows=[]
for k in [3,4]:
 for e in [0,1]:
  for c in [-1,1,2]:
   F=w*w+x+x**(2*k-3)*(v if e else 1)*w**k+c*x*x*v*w*w
   # Rational separation fails: v coefficient vectors at distinct x powers have rank >=2.
   field=s.expand(F.subs(w,v*(v-1)/x**2))
   nonconstant={}
   for term in s.Add.make_args(field):
    d=term.as_powers_dict(); a=int(d.get(x,0)); b=int(d.get(v,0))
    if b:nonconstant[a,b]=nonconstant.get((a,b),0)+term/x**a/v**b
   aa=sorted({a for a,b in nonconstant});bb=sorted({b for a,b in nonconstant})
   rank=s.Matrix([[nonconstant.get((a,b),0) for b in bb] for a in aa]).rank();assert rank>1
   cols=[s.Poly(bracket(F,b),x,v,w).as_dict() for b in basis]
   mons=sorted(set([(0,0,0)]).union(*(d.keys() for d in cols)))
   M=s.polys.matrices.DomainMatrix.from_Matrix(s.MutableSparseMatrix(len(mons),len(basis),{(i,j):cols[j][mon] for i,mon in enumerate(mons) for j in range(len(basis)) if mon in cols[j]})).convert_to(s.QQ)
   rhs=s.polys.matrices.DomainMatrix.from_Matrix(s.Matrix([int(mon==(0,0,0)) for mon in mons])).convert_to(s.QQ)
   r=M.rank();ra=M.hstack(rhs).rank()
   # An explicit critical point with w=0 exists for this family: then F=x, impossible; use full ideal.
   gb=s.groebner([rel,bracket(F,x),bracket(F,v),bracket(F,w)],v,w,x)
   record={'k':k,'v_top':e,'c':c,'F':str(F),'nonseparated_rank':rank,'columns':len(basis),'rows':len(mons),'rank':r,'augmented_rank':ra,'critical_ideal_unit':list(gb)==[1],'critical_groebner':[str(z) for z in gb]}
   rows.append(record);print(json.dumps({key:val for key,val in record.items() if key!='critical_groebner'}),flush=True)
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
