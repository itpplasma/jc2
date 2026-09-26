#!/usr/bin/env python3
"""Exact rational-point search in affine slices made linear by support choice."""
import ast,hashlib,json,pathlib,re,random,time
from fractions import Fraction
H=pathlib.Path(__file__).resolve().parent
fr=json.loads((H/'freeze.json').read_text())
for item in fr['sources']:
 d=(H/item['frozen_copy']).read_bytes(); assert len(d)==item['bytes'] and hashlib.sha256(d).hexdigest()==item['sha256']
src=(H/'sources/unsaturated_radical_quotient.sing').read_text()
variables=[v for v in re.search(r'ring\s+R\s*=\s*0,\((.*?)\),dp;',src,re.S).group(1).split(',') if v!='b0_0']
active='a1_0 a1_3 a2_5 b1_0 b1_3 b2_5 b3_7 b4_9 b5_11'.split(); aset=set(active)
def add(a,b,s=1):
 r=dict(a)
 for m,c in b.items():r[m]=r.get(m,Fraction(0))+s*c
 return {m:c for m,c in r.items() if c}
def mul(a,b):
 r={}
 for m,c in a.items():
  for n,d in b.items():
   e=dict(m)
   for v,p in n:e[v]=e.get(v,0)+p
   k=tuple(sorted((v,p) for v,p in e.items() if p));r[k]=r.get(k,Fraction(0))+c*d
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
rows=[parse(t.strip()) for t in re.search(r'ideal\s+I\s*=\s*(.*?);',src,re.S).group(1).split(',')]
ue=json.loads((H/'sources/inputs/modular-certificate-20260925/unit_elimination.json').read_text()); kappa=parse(ue['kappa_expression'])
nonactive=[v for v in variables if v not in aset]; assert len(rows)==177 and len(nonactive)==40
# A conflict forbids two nonactive unknowns from sharing a monomial; loops forbid powers.
loop=set(); adj={v:set() for v in nonactive}
for p in rows:
 for m in p:
  ex=dict(m); present=[v for v in ex if v in adj]
  for v in present:
   if ex[v]>1:loop.add(v)
   adj[v].update(w for w in present if w!=v)

def exact_eval(p,point):
 z=Fraction(0)
 for m,c in p.items():
  x=c
  for v,e in m:x*=point[v]**e
  z+=x
 return z
def solve_linear(A,b):
 m=len(A);n=len(A[0]) if A else 0;M=[A[i][:]+[b[i]] for i in range(m)];r=0;piv=[]
 for c in range(n):
  q=next((i for i in range(r,m) if M[i][c]),None)
  if q is None:continue
  M[r],M[q]=M[q],M[r];d=M[r][c];M[r]=[x/d for x in M[r]]
  for i in range(r+1,m):
   if M[i][c]:
    z=M[i][c];M[i]=[u-z*v for u,v in zip(M[i],M[r])]
  piv.append(c);r+=1
  if r==m:break
 for i in range(r,m):
  if not any(M[i][j] for j in range(n)) and M[i][n]:return None,r
 x=[Fraction(0) for _ in range(n)]
 for ri in range(r-1,-1,-1):
  c=piv[ri];x[c]=M[ri][n]-sum(M[ri][j]*x[j] for j in range(c+1,n))
 return x,r
rng=random.Random(20260925); choices=[Fraction(-1),Fraction(-1,2),Fraction(0),Fraction(1,2),Fraction(1)]
tries=0; maxset=0; started=time.monotonic();found=None
for trial in range(320):
 # Choose active values, with a1_0=1; solve b2_5 so kappa is exactly one.
 av={v:Fraction(rng.choice([-1,0,1])) for v in active};av['a1_0']=Fraction(1);av['b2_5']=Fraction(0)
 kval=exact_eval(kappa,av); coeff=Fraction(1) # coefficient of b2_5 when a1_0=1
 av['b2_5']=1-kval
 assert exact_eval(kappa,av)==1
 # Choose a random maximal independent set of nonactive variables to solve linearly.
 order=nonactive[:];rng.shuffle(order)
 order.sort(key=lambda v:(len(adj[v])+rng.random()*8))
 unknown=[]
 for v in order:
  if v not in loop and not (adj[v]&set(unknown)):unknown.append(v)
 maxset=max(maxset,len(unknown)); U=set(unknown);ui={v:i for i,v in enumerate(unknown)}
 base={v:(Fraction(0) if trial%2==0 else rng.choice(choices)) for v in nonactive if v not in U}
 point={**av,**base}
 A=[[Fraction(0) for _ in unknown] for _ in rows]; rhs=[Fraction(0) for _ in rows]
 for ri,p in enumerate(rows):
  const=Fraction(0)
  for mon,c in p.items():
   ex=dict(mon); un=[v for v in ex if v in U]
   if len(un)>1 or any(ex[v]>1 for v in un): raise AssertionError('not linearized')
   fac=c
   for v,e in ex.items():
    if v not in U:fac*=point[v]**e
   if un:A[ri][ui[un[0]]]+=fac
   else:const+=fac
  rhs[ri]=-const
 sol,rank=solve_linear(A,rhs);tries+=1
 if sol is None:continue
 point.update({v:sol[i] for i,v in enumerate(unknown)})
 residuals=[exact_eval(p,point) for p in rows]
 if all(z==0 for z in residuals) and exact_eval(kappa,point)!=0:
  found={'trial':trial,'kappa':str(exact_eval(kappa,point)),'variables':{v:str(point[v]) for v in variables},'unknown_variables':unknown,'fixed_active':{v:str(av[v]) for v in active},'fixed_nonactive_nonzero':{v:str(x) for v,x in base.items() if x},'linear_rank':rank,'nonzero_residual_count':sum(bool(z) for z in residuals)}
  (H/'exact-point.json').write_text(json.dumps(found,indent=2)+'\n');break
summary={'mode':'bounded exact rational slice search; every found candidate is checked in Q against all 177 rows','trials':tries,'max_independent_unknowns':maxset,'elapsed_seconds':time.monotonic()-started,'candidate_found':found is not None}
(H/'linear-slice-search-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,sort_keys=True))
if found:print('EXACT_POINT kappa='+found['kappa']+' trial='+str(found['trial']))
