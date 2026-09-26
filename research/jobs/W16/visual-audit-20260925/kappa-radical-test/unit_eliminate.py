#!/usr/bin/env python3
"""Sparse exact unit-pivot elimination of the frozen 177-row ideal."""
import ast, hashlib, json, pathlib, re, sys
from fractions import Fraction
sys.setrecursionlimit(20000)
HERE=pathlib.Path(__file__).resolve().parent
freeze=json.loads((HERE/'freeze.json').read_text())
manifest_path=HERE/freeze['source_manifest']
manifest=json.loads(manifest_path.read_text())
assert hashlib.sha256(manifest_path.read_bytes()).hexdigest()==freeze['source_manifest_sha256']
manifest_rows={r['path']:r for r in manifest['sources']}
for item in freeze['sources']:
 data=(HERE/item['frozen_copy']).read_bytes(); src=manifest_rows[item['source_path']]
 assert len(data)==item['bytes']==src['bytes']
 assert hashlib.sha256(data).hexdigest()==item['sha256']==src['sha256']

def add(a,b,sgn=1):
 r=dict(a)
 for m,c in b.items(): r[m]=r.get(m,Fraction(0))+sgn*c
 return {m:c for m,c in r.items() if c}
def mul(a,b):
 r={}
 for m,c in a.items():
  for n,d in b.items():
   ex=dict(m)
   for v,e in n: ex[v]=ex.get(v,0)+e
   key=tuple(sorted((v,e) for v,e in ex.items() if e))
   r[key]=r.get(key,Fraction(0))+c*d
 return {m:c for m,c in r.items() if c}
def powp(a,n):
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
  if isinstance(n.op,ast.Div):
   if set(b)!={()} or not b[()]:raise ValueError('nonconstant denominator')
   return {m:c/b[()] for m,c in a.items()}
  if isinstance(n.op,ast.Pow):
   if set(b)!={()} or b[()]<0 or b[()].denominator!=1:raise ValueError('invalid exponent')
   return powp(a,int(b[()]))
 raise ValueError(ast.dump(n))
def parse(s):return ev(ast.parse(s.replace('^','**'),mode='eval'))
def substitute(p,var,rhs):
 out={}
 for mon,c in p.items():
  ex=dict(mon); n=ex.pop(var,0)
  term={tuple(sorted(ex.items())):c}
  if n:term=mul(term,powp(rhs,n))
  out=add(out,term)
 return out
def split_pivot(p,var):
 coef={}; rest={}
 for mon,c in p.items():
  ex=dict(mon); n=ex.pop(var,0); key=tuple(sorted(ex.items()))
  if n==0:rest[key]=rest.get(key,Fraction(0))+c
  elif n==1:coef[key]=coef.get(key,Fraction(0))+c
  else:return None
 coef={m:c for m,c in coef.items() if c}; rest={m:c for m,c in rest.items() if c}
 if set(coef)!={()} or not coef.get((),0):return None
 c=coef[()]
 rhs={m:-v/c for m,v in rest.items()}
 return c,rhs
def encode_poly(p):
 return [{'monomial':[[v,e] for v,e in m],'num':c.numerator,'den':c.denominator} for m,c in sorted(p.items())]
def decode_poly(items):
 return {tuple((v,int(e)) for v,e in item['monomial']):Fraction(item['num'],item['den']) for item in items}
def degree(p):return max((sum(e for _,e in m) for m in p),default=0)
def variables_in(p):return {v for m in p for v,e in m if e}
def singular_poly(p,vars_order):
 terms=[]
 for mon,c in sorted(p.items()):
  factors=[]
  for v,e in mon: factors.append(v if e==1 else f'{v}^{e}')
  coeff=c
  if not factors: terms.append(f'{coeff.numerator}/{coeff.denominator}' if coeff.denominator!=1 else str(coeff.numerator)); continue
  sign='-' if coeff<0 else '+'; mag=abs(coeff)
  if mag!=1: factors.insert(0,str(mag.numerator) if mag.denominator==1 else f'{mag.numerator}/{mag.denominator}')
  term='*'.join(factors)
  terms.append(('-' if not terms and sign=='-' else '')+term if not terms else sign+term)
 if not terms:return '0'
 return ''.join(terms)

sing=(HERE/'sources/unsaturated_radical_quotient.sing').read_text()
variables=re.search(r'ring\s+R\s*=\s*0,\((.*?)\),dp;',sing,re.S).group(1).split(',')
block=re.search(r'ideal\s+I\s*=\s*(.*?);',sing,re.S).group(1)
orig=[parse(x.strip()) for x in block.split(',')]
assert len(variables)==50 and len(orig)==177
active=set('a1_0 a1_3 a2_5 b1_0 b1_3 b2_5 b3_7 b4_9 b5_11'.split())
assert active<=set(variables)
# Keep the source-row origin attached; no row combinations are introduced.
rows=[{'origin':i+1,'poly':p} for i,p in enumerate(orig)]
remaining=set(variables)-{'b0_0'}
steps=[]
while True:
 candidates=[]
 for ri,row in enumerate(rows):
  p=row['poly']
  for var in sorted(remaining-active):
   split=split_pivot(p,var)
   if split is None:continue
   c,rhs=split
   deps=variables_in(rhs)
   score=(len(rhs),degree(rhs),len(deps-active),len(p),row['origin'],var)
   candidates.append((score,ri,var,c,rhs))
 if not candidates:break
 candidates.sort(key=lambda x:x[0])
 _,pivot_index,var,c,rhs=candidates[0]
 origin=rows[pivot_index]['origin']
 steps.append({'origin_row_1based':origin,'variable':var,'coefficient':{'num':c.numerator,'den':c.denominator},'rhs':encode_poly(rhs)})
 new=[]
 for i,row in enumerate(rows):
  if i==pivot_index:continue
  p=substitute(row['poly'],var,rhs)
  if p:new.append({'origin':row['origin'],'poly':p})
 rows=new
 remaining.remove(var)
 print(f'ELIMINATED={len(steps)} variable={var} source_row={origin} residual_rows={len(rows)} remaining_vars={len(remaining)}')

# Compose the substitutions so every source row is represented in the final ring.
full={}
for step in reversed(steps):
 var=step['variable']; rhs=decode_poly(step['rhs'])
 for later,expr in full.items():rhs=substitute(rhs,later,expr)
 full[var]=rhs
residuals=[]
for i,p in enumerate(orig,1):
 q=p
 for var in [s['variable'] for s in steps]:
  if var in variables_in(q):q=substitute(q,var,full[var])
 residuals.append({'origin_row_1based':i,'poly':encode_poly(q)})
residual_vars=sorted(set(variables)-{'b0_0'}-set(full))
assert all(variables_in(decode_poly(row['poly']))<=set(residual_vars) for row in residuals)
assert all(not decode_poly(row['poly']) or row['origin_row_1based'] in {x['origin'] for x in rows} for row in residuals)
result={'active_variables':sorted(active),'source_variables':variables,'free_coordinate':'b0_0','elimination_steps':steps,'final_substitution':{v:encode_poly(p) for v,p in sorted(full.items())},'residual_variables':residual_vars,'residual_rows':residuals}
(HERE/'unit-elimination.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
active_order=[v for v in variables if v in active]
nonzero=[decode_poly(row['poly']) for row in residuals if row['poly']]
with (HERE/'unit-reduced.sing').open('w') as f:
 f.write('ring S=0,('+','.join(active_order)+'),dp;\n')
 f.write('ideal Jred=\n')
 exprs=[singular_poly(p,active_order) for p in nonzero]
 for i,expr in enumerate(exprs):f.write('  '+expr+(';' if i==len(exprs)-1 else ',')+'\n')
 summary={'source_rows':len(orig),'pivot_steps':len(steps),'pivot_source_rows':[s['origin_row_1based'] for s in steps],'residual_variables':residual_vars,'nonzero_residual_rows':len(nonzero),'residual_term_counts':[len(p) for p in nonzero],'max_residual_degree':max((degree(p) for p in nonzero),default=0),'max_residual_terms':max((len(p) for p in nonzero),default=0)}
(HERE/'unit-elimination-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print('SUMMARY',json.dumps(summary,sort_keys=True))
