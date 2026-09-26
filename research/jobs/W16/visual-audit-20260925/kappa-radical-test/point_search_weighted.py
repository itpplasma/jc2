#!/usr/bin/env python3
"""Bounded real-point candidate search; numerical output is never a verdict."""
import ast, json, pathlib, re, time
from fractions import Fraction
import numpy as np
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
H=pathlib.Path(__file__).resolve().parent
src=(H/'sources/unsaturated_radical_quotient.sing').read_text()
variables=[v for v in re.search(r'ring\s+R\s*=\s*0,\((.*?)\),dp;',src,re.S).group(1).split(',') if v!='b0_0']
active='a1_0 a1_3 a2_5 b1_0 b1_3 b2_5 b3_7 b4_9 b5_11'.split()
vid={v:i for i,v in enumerate(variables)}
def add(a,b,s=1):
 r=dict(a)
 for m,c in b.items(): r[m]=r.get(m,Fraction(0))+s*c
 return {m:c for m,c in r.items() if c}
def mul(a,b):
 r={}
 for m,c in a.items():
  for n,d in b.items():
   e=dict(m)
   for v,p in n:e[v]=e.get(v,0)+p
   k=tuple(sorted((v,p) for v,p in e.items() if p))
   r[k]=r.get(k,Fraction(0))+c*d
 return {m:c for m,c in r.items() if c}
def power(a,n):
 r={():Fraction(1)}
 while n:
  if n&1:r=mul(r,a)
  n//=2
  if n:a=mul(a,a)
 return r
def ev(n):
 if isinstance(n,ast.Expression):return ev(n.body)
 if isinstance(n,ast.Constant) and isinstance(n.value,int):return {():Fraction(n.value)} if n.value else {}
 if isinstance(n,ast.Name):return {((n.id,1),):Fraction(1)}
 if isinstance(n,ast.UnaryOp):
  a=ev(n.operand)
  if isinstance(n.op,ast.UAdd):return a
  if isinstance(n.op,ast.USub):return {m:-c for m,c in a.items()}
 if isinstance(n,ast.BinOp):
  a,b=ev(n.left),ev(n.right)
  if isinstance(n.op,ast.Add):return add(a,b)
  if isinstance(n.op,ast.Sub):return add(a,b,-1)
  if isinstance(n.op,ast.Mult):return mul(a,b)
  if isinstance(n.op,ast.Div):return {m:c/b[()] for m,c in a.items()}
  if isinstance(n.op,ast.Pow):return power(a,int(b[()]))
 raise ValueError(ast.dump(n))
def parse(s):return ev(ast.parse(s.replace('^','**'),mode='eval'))
rows=[parse(s.strip()) for s in re.search(r'ideal\s+I\s*=\s*(.*?);',src,re.S).group(1).split(',')]
ue=json.loads((H/'sources/inputs/modular-certificate-20260925/unit_elimination.json').read_text())
kappa=parse(ue['kappa_expression'])
assert len(variables)==49 and len(rows)==177 and set(active)<=set(variables)
# Flatten sparse monomials; derivatives are evaluated by finite differences.
terms=[]; rowid=[]; coeff=[]; supports=[]
for i,p in enumerate(rows+[kappa]):
 supp=set()
 for mon,c in p.items():
  vi=[vid[v] for v,e in mon for _ in range(e)]
  terms.append((i,float(c),vi)); rowid.append(i); coeff.append(float(c)); supp.update(vi)
 supports.append(supp)
nt=len(terms); n=len(variables); nr=len(rows)+1
mx=max(len(t[2]) for t in terms)
vi=np.zeros((nt,mx),dtype=np.int16); ex=np.zeros((nt,mx),dtype=np.int8)
for j,(_,_,inds) in enumerate(terms):
 for q,k in enumerate(inds):vi[j,q]=k;ex[j,q]+=1
rowid=np.asarray(rowid,dtype=np.int32); coeff=np.asarray(coeff,dtype=float)
# Normalize each equation by its largest rational coefficient; kappa row remains unscaled.
sc=np.ones(nr)
for i in range(nr-1):sc[i]=1/max(1.0,max(abs(float(c)) for c in rows[i].values()))
sc[-1]=100.0
pat=lil_matrix((nr,n),dtype=np.int8)
for i,supp in enumerate(supports):
 for j in supp:pat[i,j]=1
pat=pat.tocsr()
def fun(x):
 vals=np.prod(np.power(x[vi],ex),axis=1)
 raw=np.bincount(rowid,weights=coeff*vals,minlength=nr)
 raw[-1]-=1.0
 return raw*sc
def jac(x):
 J=np.zeros((nr,n),dtype=float)
 # Derivatives of each sparse monomial, accumulated by row and variable.
 for q in range(mx):
  mask=ex[:,q]>0
  if not np.any(mask):continue
  ids=np.nonzero(mask)[0]
  v=vi[ids,q]; e=ex[ids,q].astype(float)
  val=coeff[ids]*e
  for t in range(mx):
   powers=ex[ids,t].astype(float)-(1.0 if t==q else 0.0)
   val*=np.power(x[vi[ids,t],],powers)
  np.add.at(J,(rowid[ids],v),val)
 return J*sc[:,None]
rng=np.random.default_rng(493125)
best=None; start=time.monotonic(); records=[]
for run in range(4):
 x=rng.normal(0,0.04,n)
 # A stable kappa=1 seed in its bilinear terms, then perturb other coordinates.
 x[vid['a1_0']]=1.0; x[vid['b2_5']]=1.0
 if run:
  x[vid['a1_3']]=rng.normal(0,0.04);x[vid['a2_5']]=rng.normal(0,0.04)
 res=least_squares(fun,x,jac=jac,jac_sparsity=pat,method='trf',tr_solver='lsmr',max_nfev=1000,ftol=1e-10,xtol=1e-10,gtol=1e-10)
 norm=float(np.linalg.norm(fun(res.x))); kval=float(fun(res.x)[-1]+1.0)
 rec={'run':run,'status':int(res.status),'nfev':int(res.nfev),'cost':float(res.cost),'residual_norm':norm,'kappa':kval,'seconds':float(time.monotonic()-start)}
 records.append(rec)
 if best is None or norm<best[0]:best=(norm,res.x.copy(),rec)
 (H/'point-search-progress.json').write_text(json.dumps({'method':'real least_squares candidate discovery only','variables':variables,'records':records,'best_coordinates':{v:float(best[1][i]) for i,v in enumerate(variables)}},indent=2)+'\n')
 print(json.dumps(rec,sort_keys=True),flush=True)
 if norm<1e-9 and abs(kval-1)<1e-9:break
print('NUMERICAL_CANDIDATE_ONLY residual_norm=%.6g kappa=%.17g'% (best[0],best[2]['kappa']))
