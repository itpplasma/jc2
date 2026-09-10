"""Independent formal binomial products and column determinant oracle."""
import argparse,hashlib,json
from pathlib import Path
from flint import nmod_poly as NP
import full_tail_locus as c

def binomial_matrix(f,rows,beta,q):
 p=q.modulus();zero=NP([],p);one=NP([1],p);K=9*beta+max(rows);g=f[:];g[0]=zero;nz=[(j,v) for j,v in enumerate(g) if v];minimum=min(j for j,v in nz)
 out=[[zero for _ in c.HS] for _ in rows];power=[one];choose=[1]*len(c.HS);exps=[(9-h)*pow(6,-1,p)%p for h in c.HS]
 for j,h in enumerate(c.HS):
  for i,l in enumerate(rows):
   if beta*(9-h)+l==0:out[i][j]=one
 for r in range(1,K//minimum+1):
  nxt=[zero]*min(K+1,len(power)+len(g)-1)
  for i,u in enumerate(power):
   if not u:continue
   for j,v in nz:
    if i+j>K:break
    nxt[i+j]=(nxt[i+j]+u*v)%q
  power=nxt
  for j,e in enumerate(exps):
   choose[j]=choose[j]*(e-r+1)*pow(r,-1,p)%p
   for i,l in enumerate(rows):
    k=beta*(9-c.HS[j])+l
    if 0<=k<len(power):out[i][j]=(out[i][j]+choose[j]*power[k])%q
 return out

def column_det(m,q):
 # Column operations, retaining swaps, independently of production row sieve.
 m=[r[:] for r in m];p=q.modulus();det=NP([1],p);n=len(m)
 for i in range(n):
  pivot=next((j for j in range(i,n) if m[i][j] and m[i][j].gcd(q).degree()==0),None)
  if pivot is None:raise ValueError('oracle encountered nonunit')
  if pivot!=i:
   for r in m:r[pivot],r[i]=r[i],r[pivot]
   det=-det
  lead=m[i][i];det=det*lead%q;inv=c.inverse(lead,q)
  for j in range(i+1,n):
   scale=m[i][j]*inv%q
   for k in range(i,n):m[k][j]=(m[k][j]-scale*m[k][i])%q
 return det

def main():
 ap=argparse.ArgumentParser();ap.add_argument('locus');ap.add_argument('certificate');ap.add_argument('--output',required=True);args=ap.parse_args();data=json.loads(Path(args.locus).read_text());cert=json.loads(Path(args.certificate).read_text());checks=0
 assert cert['source_sha256']==hashlib.sha256(Path(args.locus).read_bytes()).hexdigest();checks+=1
 for result in cert['results']:
  if result['status']!='FULL_HIGH_TAIL_EXCLUDED_BY_UNIT_13_MINOR':continue
  factor=data['factors'][result['factor_index']];q,y,f,mat=c.make_matrix(data,factor,result['prime']);rows=result['selected_rows'];oracle=binomial_matrix(f,rows,data['beta'],q)
  assert oracle==[mat[r-1] for r in rows];checks+=13*13
  determinant=column_det(oracle,q);expected=NP(result['unit_pivot_product'],result['prime']);assert determinant==expected;assert determinant.gcd(q).degree()==0;checks+=2
  corrupt=[r[:] for r in oracle];corrupt[0][0]+=1;assert corrupt!=[mat[r-1] for r in rows];checks+=1
 # Explicit control against modulo-p inconsistency => characteristic-zero exclusion.
 p=65521;q=NP([1,0,1],p);zero=NP([],p);one=NP([1],p)
 matrix=[[zero]*12+[one] for _ in range(13)]
 assert c.full_rank(matrix,q)['status'].startswith('UNRESOLVED');checks+=1
 # Polynomial power control: h=0 column vanishes in all high-tail rows.
 control=dict(data);control['base']=[0]*6;control['direction']=[0]*6
 controlfactor={'factor':['1','0','1'],'common_polynomial_y':[[],['1']]}
 q,y,f,mat=c.make_matrix(control,controlfactor,p);assert all(not row[-1] for row in mat);checks+=len(mat)
 out={'status':'PASS','checks':checks,'oracle':'formal binomial products in the finite parameter algebra, independent column determinant, power positive control, corruption, and modular-inconsistency negative control','locus_sha256':cert['source_sha256'],'full_tail_source_sha256':hashlib.sha256(Path(c.__file__).read_bytes()).hexdigest()};Path(args.output).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
