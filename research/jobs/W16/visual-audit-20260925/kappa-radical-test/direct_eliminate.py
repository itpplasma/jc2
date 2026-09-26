#!/usr/bin/env python3
"""Exact triangular unit-pivot elimination without Groebner completion."""
import ast, hashlib, json, pathlib, re, sys
from fractions import Fraction
sys.setrecursionlimit(20000)
HERE=pathlib.Path(__file__).resolve().parent
freeze=json.loads((HERE/'freeze.json').read_text())
manifest_path=HERE/freeze['source_manifest']; manifest=json.loads(manifest_path.read_text())
assert hashlib.sha256(manifest_path.read_bytes()).hexdigest()==freeze['source_manifest_sha256']
manifest_rows={r['path']:r for r in manifest['sources']}
for item in freeze['sources']:
 data=(HERE/item['frozen_copy']).read_bytes(); src=manifest_rows[item['source_path']]
 assert len(data)==item['bytes']==src['bytes'] and hashlib.sha256(data).hexdigest()==item['sha256']==src['sha256']

def add(a,b,sgn=1):
 r=dict(a)
 for m,c in b.items():r[m]=r.get(m,Fraction(0))+sgn*c
 return {m:c for m,c in r.items() if c}
def mul(a,b):
 r={}
 for m,c in a.items():
  for n,d in b.items():
   ex=dict(m)
   for v,e in n:ex[v]=ex.get(v,0)+e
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
def sub(p,var,rhs):
 out={}
 for mon,c in p.items():
  ex=dict(mon); n=ex.pop(var,0); term={tuple(sorted(ex.items())):c}
  if n:term=mul(term,powp(rhs,n))
  out=add(out,term)
 return out
def split(p,var):
 coef={};rest={}
 for mon,c in p.items():
  ex=dict(mon);n=ex.pop(var,0);m=tuple(sorted(ex.items()))
  if n==0:rest[m]=rest.get(m,Fraction(0))+c
  elif n==1:coef[m]=coef.get(m,Fraction(0))+c
  else:return None
 coef={m:c for m,c in coef.items() if c};rest={m:c for m,c in rest.items() if c}
 if set(coef)!={()} or not coef.get((),0):return None
 c=coef[()]
 return c,{m:-v/c for m,v in rest.items()}
def deps(p):return {v for m in p for v,e in m if e}
def degree(p):return max((sum(e for _,e in m) for m in p),default=0)
def enc(p):return [{'monomial':[[v,e] for v,e in m],'num':c.numerator,'den':c.denominator} for m,c in sorted(p.items())]
def dec(items):return {tuple((v,int(e)) for v,e in x['monomial']):Fraction(x['num'],x['den']) for x in items}
def singular(p):
 terms=[]
 for m,c in sorted(p.items()):
  factors=[]
  for v,e in m:factors.append(v if e==1 else f'{v}^{e}')
  if not factors:terms.append(str(c.numerator) if c.denominator==1 else f'{c.numerator}/{c.denominator}');continue
  sign='-' if c<0 else '+'; mag=abs(c)
  if mag!=1:factors.insert(0,str(mag.numerator) if mag.denominator==1 else f'{mag.numerator}/{mag.denominator}')
  term='*'.join(factors)
  terms.append(('' if not terms else sign) + ('-' if not terms and sign=='-' else '') + term)
 return ''.join(terms) if terms else '0'

src=(HERE/'sources/unsaturated_radical_quotient.sing').read_text()
variables=re.search(r'ring\s+R\s*=\s*0,\((.*?)\),dp;',src,re.S).group(1).split(',')
block=re.search(r'ideal\s+I\s*=\s*(.*?);',src,re.S).group(1)
original=[parse(r.strip()) for r in block.split(',')]
active=set('a1_0 a1_3 a2_5 b1_0 b1_3 b2_5 b3_7 b4_9 b5_11'.split())
assert len(variables)==50 and len(original)==177 and active<=set(variables)
remaining=(set(variables)-{'b0_0'})-active
full={};steps=[];used=set()
while True:
 candidates=[]
 for origin,p in enumerate(original,1):
  if origin in used:continue
  for var in sorted(remaining):
   split_result=split(p,var)
   if split_result is None:continue
   c,rhs=split_result; need=deps(rhs)
   if not need<=active|set(full):continue
   for old,expr in full.items():
    if old in deps(rhs):rhs=sub(rhs,old,expr)
   score=(len(rhs),degree(rhs),len(deps(rhs)),origin,var)
   candidates.append((score,origin,var,c,rhs))
 if not candidates:break
 candidates.sort(key=lambda z:z[0])
 _,origin,var,c,rhs=candidates[0]
 # The original row, after earlier substitutions, must be exactly c*var-rhs*c.
 reduced=original[origin-1]
 for old,expr in full.items():
  if old in deps(reduced):reduced=sub(reduced,old,expr)
 assert reduced==add({((var,1),):c},{m:-c*v for m,v in rhs.items()})
 full[var]=rhs;used.add(origin);remaining.remove(var)
 steps.append({'origin_row_1based':origin,'variable':var,'coefficient':{'num':c.numerator,'den':c.denominator},'rhs':enc(rhs)})

residuals=[]
for i,p in enumerate(original,1):
 for var,expr in full.items():
  if var in deps(p):p=sub(p,var,expr)
 residuals.append({'origin_row_1based':i,'poly':enc(p)})
residual_vars=sorted(set(variables)-{'b0_0'}-set(full))
assert all(deps(dec(r['poly']))<=set(residual_vars) for r in residuals)
assert all(len(deps(dec(r['poly'])) & set(full))==0 for r in residuals)
out={'active_variables':[v for v in variables if v in active],'source_variables':variables,'free_coordinate':'b0_0','elimination_steps':steps,'final_substitution':{v:enc(p) for v,p in sorted(full.items())},'residual_variables':residual_vars,'residual_rows':residuals}
(HERE/'unit-elimination.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
nonzero=[dec(r['poly']) for r in residuals if r['poly']]
active_order=[v for v in variables if v in active]
with (HERE/'unit-reduced.sing').open('w') as f:
 f.write('ring S=0,('+','.join(active_order)+'),dp;\nideal Jred=\n')
 exprs=[singular(p) for p in nonzero]
 for i,e in enumerate(exprs):f.write('  '+e+(';' if i==len(exprs)-1 else ',')+'\n')
summary={'source_rows':len(original),'direct_unit_pivots':len(steps),'residual_variables':residual_vars,'nonzero_residual_rows':len(nonzero),'max_residual_degree':max((degree(p) for p in nonzero),default=0),'max_residual_terms':max((len(p) for p in nonzero),default=0),'residual_term_total':sum(len(p) for p in nonzero)}
(HERE/'unit-elimination-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,sort_keys=True))
