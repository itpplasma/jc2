#!/usr/bin/env python3
"""Exact Q-linear row-span intersection with the nine-variable subring."""
import ast,hashlib,json,pathlib,re
from fractions import Fraction
H=pathlib.Path(__file__).resolve().parent
fr=json.loads((H/'freeze.json').read_text())
mp=H/fr['source_manifest']
assert hashlib.sha256(mp.read_bytes()).hexdigest()==fr['source_manifest_sha256']
for item in fr['sources']:
 data=(H/item['frozen_copy']).read_bytes()
 assert len(data)==item['bytes'] and hashlib.sha256(data).hexdigest()==item['sha256']
src=(H/'sources/unsaturated_radical_quotient.sing').read_text()
variables=[v for v in re.search(r'ring\s+R\s*=\s*0,\((.*?)\),dp;',src,re.S).group(1).split(',') if v!='b0_0']
active=set('a1_0 a1_3 a2_5 b1_0 b1_3 b2_5 b3_7 b4_9 b5_11'.split())
def add(a,b,s=1):
 r=dict(a)
 for m,c in b.items():r[m]=r.get(m,Fraction(0))+s*c
 return {m:c for m,c in r.items() if c}
def scale(a,s):return {m:s*c for m,c in a.items() if s*c}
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
  if isinstance(n.op,ast.USub):return scale(a,-1)
 if isinstance(n,ast.BinOp):
  a,b=ev(n.left),ev(n.right)
  if isinstance(n.op,ast.Add):return add(a,b)
  if isinstance(n.op,ast.Sub):return add(a,b,-1)
  if isinstance(n.op,ast.Mult):return mul(a,b)
  if isinstance(n.op,ast.Div):return scale(a,1/b[()])
  if isinstance(n.op,ast.Pow):return power(a,int(b[()]))
 raise ValueError(ast.dump(n))
def parse(s):return ev(ast.parse(s.replace('^','**'),mode='eval'))
def encode(p):
 return [{'monomial':[[v,e] for v,e in m],'num':c.numerator,'den':c.denominator} for m,c in sorted(p.items())]
block=re.search(r'ideal\s+I\s*=\s*(.*?);',src,re.S).group(1)
rows=[parse(x.strip()) for x in block.split(',')]
assert len(variables)==49 and len(rows)==177 and active<=set(variables)
elim=set(variables)-active
order={v:i for i,v in enumerate(variables)}
def mon_order(m):return tuple(dict(m).get(v,0) for v in variables)
basis={}; results=[]; dependencies=0
for i,p in enumerate(rows,1):
 v={m:c for m,c in p.items() if any(x in elim for x,e in m)}
 combo={i:Fraction(1)}
 while v:
  pivot=min(v,key=mon_order)
  if pivot not in basis:
   c=v[pivot]; v=scale(v,1/c); combo={j:a/c for j,a in combo.items() if a}
   basis[pivot]=(v,combo); break
  bp,bc=basis[pivot]; c=v[pivot]; v=add(v,bp,-c)
  for j,a in bc.items():combo[j]=combo.get(j,Fraction(0))-c*a
  combo={j:a for j,a in combo.items() if a}
 if not v:
  dependencies+=1; q={}
  for j,c in combo.items():q=add(q,scale(rows[j-1],c))
  assert all(v in active for m in q for v,e in m)
  if q:
   results.append({'polynomial':encode(q),'source_row_coefficients':[{'row_1based':j,'num':c.numerator,'den':c.denominator} for j,c in sorted(combo.items())]})
print('ROWS',len(rows),'ELIM_VARS',len(elim),'ACTIVE_VARS',len(active),'PROJECTED_ROW_RANK',len(basis),'KERNEL_DIMENSION',dependencies,'NONZERO_ACTIVE_ONLY_COMBOS',len(results))
for i,r in enumerate(results,1):
 deg=max((sum(e for v,e in t['monomial']) for t in r['polynomial']),default=0)
 print('ACTIVE_ONLY',i,'degree',deg,'terms',len(r['polynomial']),'certificate_rows',len(r['source_row_coefficients']))
out={'field':'Q','source_rows':177,'eliminated_variables':sorted(elim),'active_variables':[v for v in variables if v in active],'projection_rank':len(basis),'kernel_dimension':dependencies,'active_only_polynomials':results,'scope':'All constant-coefficient Q-linear combinations of the 177 source rows that eliminate the 40 nonactive variables; this is a subspace of J intersect Q[active], not the full ideal contraction.'}
(H/'active-row-span.json').write_text(json.dumps(out,indent=2)+'\n')
# Make a compact exact Singular file for the nonzero equations.
polys=[]
for r in results:
 terms=[]
 for t in r['polynomial']:
  factors=[v if e==1 else f'{v}^{e}' for v,e in t['monomial']]
  c=Fraction(t['num'],t['den'])
  if factors:
   if abs(c)!=1:factors.insert(0,str(abs(c.numerator)) if c.denominator==1 else f'{abs(c.numerator)}/{c.denominator}')
   term='*'.join(factors)
  else:term=str(abs(c.numerator)) if c.denominator==1 else f'{abs(c.numerator)}/{c.denominator}'
  terms.append(('-' if c<0 else '+')+term)
 s=''.join(terms)
 if s.startswith('+'):s=s[1:]
 polys.append(s)
with (H/'active-row-span.sing').open('w') as f:
 f.write('ring S=0,('+','.join(v for v in variables if v in active)+'),dp;\nideal H=')
 f.write(',\n'.join(polys) if polys else '0')
 f.write(';\n')
