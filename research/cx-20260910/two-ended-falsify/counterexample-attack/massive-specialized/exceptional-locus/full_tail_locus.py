"""Good-prime full-column-rank exclusion of an exact algebraic tail locus.

Only rank 13 with a unit determinant excludes: a mere modular inconsistency
at lower rank does NOT exclude rational Magnus constants with p-denominators.
"""
import argparse,hashlib,json,time,sys
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0) # trusted local exact coefficient artifacts
from fractions import Fraction
from pathlib import Path
from flint import nmod_poly as NP
P=65521
HS=(1,2,4,5,6,7,8,10,11,12,13,14,0)

def rational(v,p):
 q=Fraction(v)
 if q.denominator%p==0:raise ValueError('bad denominator prime')
 return q.numerator*pow(q.denominator,-1,p)%p

def poly(v,p):return NP([rational(c,p) for c in v],p)

def inverse(a,q):
 g,s,_=a.xgcd(q)
 if g.degree()!=0:raise ValueError('nonunit')
 return (s*pow(int(g[0]),-1,q.modulus()))%q

def series(f,e,K,q):
 if K<0:return []
 p=q.modulus();zero=NP([],p);one=NP([1],p);v=[one]+[zero]*K
 nz=[(j,c) for j,c in enumerate(f) if j and c]
 for k in range(1,K+1):
  total=zero
  for j,c in nz:
   if j>k:break
   total=(total+((((e+1)*j-k)%p)*c*v[k-j]))%q
  v[k]=total*pow(k,-1,p)%q
 return v

def make_matrix(data,factor,p):
 q=poly(factor['factor'],p)
 if q.degree()!=len(factor['factor'])-1:raise ValueError('parameter degree dropped')
 rel=[poly(v,p) for v in factor['common_polynomial_y']]
 if len(rel)!=2:raise ValueError('only linear sy locus implemented')
 y=(-rel[0]*inverse(rel[1],q))%q
 alpha,beta,a,b=(data[k] for k in ('alpha','beta','a','b'));n=6*beta
 root=[0]*(beta+1);root[0]=1;root[alpha]=b;root[beta]=a;v=[1]
 for _ in range(6):
  out=[0]*(len(v)+beta)
  for i,c in enumerate(v):
   for j,d in enumerate(root):
    if d:out[i+j]+=c*d
  v=out
 f=[NP([c%p],p) for c in v]
 for i,(base,direction) in enumerate(zip(data['base'],data['direction'])):f[i+2]=(f[i+2]+NP([base%p,direction%p],p))%q
 f[n-1]=(f[n-1]+y)%q
 mat=[[NP([],p) for _ in HS] for _ in range(n-2)]
 for j,h in enumerate(HS):
  k0=beta*(9-h);values=series(f,(9-h)*pow(6,-1,p)%p,k0+n-2,q)
  for l in range(1,n-1):
   if k0+l>=0:mat[l-1][j]=values[k0+l]
 return q,y,f,mat

def full_rank(mat,q):
 a=[r[:] for r in mat];ids=list(range(len(mat)));rank=0;selected=[];det=NP([1],q.modulus())
 for col in range(13):
  pivot=next((i for i in range(rank,len(a)) if a[i][col] and a[i][col].gcd(q).degree()==0),None)
  if pivot is None:return {'status':'UNRESOLVED_NONUNIT_OR_RANK_DEFECT','rank':rank,'column':col}
  if pivot!=rank:a[pivot],a[rank]=a[rank],a[pivot];ids[pivot],ids[rank]=ids[rank],ids[pivot]
  selected.append(ids[rank]);lead=a[rank][col];det=det*lead%q;iv=inverse(lead,q)
  a[rank]=[v*iv%q for v in a[rank]]
  for i in range(rank+1,len(a)):
   scale=a[i][col]
   if scale:a[i]=[(v-scale*w)%q for v,w in zip(a[i],a[rank])]
  rank+=1
 return {'status':'FULL_HIGH_TAIL_EXCLUDED_BY_UNIT_13_MINOR','rank':rank,'selected_rows':[i+1 for i in selected],'unit_pivot_product':[int(v) for v in det.coeffs()],'determinant_unit':det.gcd(q).degree()==0}

def run(path,p):
 start=time.monotonic();data=json.loads(Path(path).read_text());results=[]
 for i,factor in enumerate(data.get('factors',[])):
  if factor.get('remaining_common_degree')!=1:
   results.append({'factor_index':i,'status':'NOT_LINEAR_LOCUS_UNRESOLVED'});continue
  try:
   q,y,f,mat=make_matrix(data,factor,p);r=full_rank(mat,q);r.update({'factor_index':i,'parameter_degree':q.degree(),'prime':p});results.append(r)
  except ValueError as e:results.append({'factor_index':i,'status':'UNRESOLVED_BAD_PRIME_OR_NONUNIT','reason':str(e)})
 return {'schema':'jc2-algebraic-locus-full-tail/1','source':str(path),'source_sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest(),'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'seconds':time.monotonic()-start,'results':results,'scope':'fixed exact high-parameter locus and sy relation; all normalized sx and all complex permitted Magnus constants; z=1 full high tails only; no candidate acceptance'}

def main():
 ap=argparse.ArgumentParser();ap.add_argument('input');ap.add_argument('--prime',type=int,default=P);ap.add_argument('--output',required=True);args=ap.parse_args();out=run(args.input,args.prime);Path(args.output).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
