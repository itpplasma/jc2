"""Exact constrained affine slices after restoring an original interior monomial.

QQ projection and regular gcd retain all roots, including rank-drop loci.
Completed linear terminal loci then receive a full augmented-tail rank check.
"""
import argparse,hashlib,itertools,json,signal,sys,time
from pathlib import Path
from flint import fmpq,fmpq_poly as P,nmod_poly as NP
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent
sys.path.insert(0,str(ROOT/'exceptional-locus'))
import slice_v2 as s
import full_tail_locus as ft
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def atomic(path,data):
 tmp=path.with_suffix(path.suffix+'.tmp');tmp.write_text(json.dumps(data,indent=2)+'\n');tmp.replace(path)
def hs(p,q,full=False):return tuple(h for h in range(1,q+p if full else q) if (q-h)%p)+(0,)
def polynomial(c):
 p,q,alpha,beta=(c[k] for k in ('p','q','alpha','beta'));root=P([1]+[0]*(beta-1)+[c['a']]);root[alpha]+=c['b'];v=(root**p).coeffs();f=[P([x]) for x in v];n=p*beta
 for j,(u,d) in enumerate(zip(c['base'],c['direction'])):f[j+2]+=P([u,d])
 for i,j,value in c['restored']:
  assert 0<i<p*alpha and 1<j<n-1 and j-i<=(beta-alpha)*p
  f[n-j]+=fmpq(value)
 return f

def build(c):
 p,q,beta=(c[k] for k in ('p','q','beta'));n=p*beta;rows=list(range(1,beta))+[beta+1];cols=hs(p,q);f=polynomial(c)
 assert q<2*p and q*beta+max(rows)<2*(n-1),'terminal dependence must be affine'
 out=[]
 for sy in (0,1):
  ff=f[:];ff[n-1]+=sy;mat=[[P([]) for _ in cols] for _ in rows]
  for col,h in enumerate(cols):
   offset=beta*(q-h);values=s.series(ff,fmpq(q-h,p),offset+max(rows))
   for i,row in enumerate(rows):mat[i][col]=values[offset+row]
  out.append(mat)
 dependent=sum(beta*(q-h)+max(rows)>=n-1 for h in cols)
 return rows,cols,out[0],[[v-u for u,v in zip(a,b)] for a,b in zip(*out)],dependent

def minor(m,d,rows,degree):
 return s.interpolate([s.det([[m[i][j]+k*d[i][j] for j in range(len(m[0]))] for i in rows]) for k in range(degree+1)])

def full_matrix(c,factor,prime):
 modulus=ft.poly(factor['factor'],prime);assert modulus.degree()==len(factor['factor'])-1
 relation=[ft.poly(v,prime) for v in factor['common_polynomial_y']];assert len(relation)==2
 sy=-relation[0]*ft.inverse(relation[1],modulus)%modulus
 f=[ft.poly(s.enc(v),prime)%modulus for v in polynomial(c)]
 p,q,beta=(c[k] for k in ('p','q','beta'));n=p*beta;f[n-1]=(f[n-1]+sy)%modulus
 cols=hs(p,q,True);mat=[[NP([],prime) for _ in cols] for _ in range(n-2)]
 assert (p+q)*beta<prime
 for col,h in enumerate(cols):
  offset=beta*(q-h);v=ft.series(f,(q-h)*pow(p,-1,prime)%prime,offset+n-2,modulus)
  for r in range(1,n-1):
   if offset+r>=0:mat[r-1][col]=v[offset+r]
 return modulus,mat

def rank_certificate(c,factor,prime=65521):
 modulus,mat=full_matrix(c,factor,prime);a=[r[:] for r in mat];ids=list(range(len(a)));width=len(a[0]);selected=[]
 for k in range(width):
  pivot=next((i for i in range(k,len(a)) if a[i][k].gcd(modulus).degree()==0),None)
  if pivot is None:return {'status':'UNRESOLVED_NONUNIT_OR_RANK_DEFECT','rank':k,'prime':prime}
  a[k],a[pivot]=a[pivot],a[k];ids[k],ids[pivot]=ids[pivot],ids[k];selected.append(ids[k]);iv=ft.inverse(a[k][k],modulus);a[k]=[v*iv%modulus for v in a[k]]
  for i in range(k+1,len(a)):
   scale=a[i][k]
   if scale:a[i]=[(v-scale*w)%modulus for v,w in zip(a[i],a[k])]
 # Rebuild selected square matrix, invert, and verify using direct multiplication.
 square=[mat[i] for i in selected];one=NP([1],prime);zero=NP([],prime);aug=[r[:]+[one if i==j else zero for j in range(width)] for i,r in enumerate(square)]
 for k in range(width):
  pivot=next(i for i in range(k,width) if aug[i][k].gcd(modulus).degree()==0);aug[k],aug[pivot]=aug[pivot],aug[k];iv=ft.inverse(aug[k][k],modulus);aug[k]=[v*iv%modulus for v in aug[k]]
  for i in range(width):
   if i!=k:
    scale=aug[i][k];aug[i]=[(v-scale*w)%modulus for v,w in zip(aug[i],aug[k])]
 inv=[r[width:] for r in aug]
 for i in range(width):
  for j in range(width):assert sum((square[i][k]*inv[k][j] for k in range(width)),zero)%modulus==(one if i==j else zero)
 return {'status':'FULL_TAIL_EXCLUDED_BY_UNIT_MINOR','prime':prime,'width':width,'selected_rows':[i+1 for i in selected],'inverse':[[[int(v) for v in x.coeffs()] for x in r] for r in inv]}

def free_terminal(c,tvalue):
 """Full-tail maximal-minor gcd on an entire remaining rational T fiber."""
 p,q,beta=(c[k] for k in ('p','q','beta'));n=p*beta
 f=[P([v(fmpq(tvalue))]) for v in polynomial(c)];f[n-1]+=P([0,1]);cols=hs(p,q,True)
 mat=[[P([]) for _ in cols] for _ in range(n-2)]
 for col,h in enumerate(cols):
  offset=beta*(q-h);v=s.series(f,fmpq(q-h,p),offset+n-2)
  for r in range(1,n-1):
   if offset+r>=0:mat[r-1][col]=v[offset+r]
 common=P([]);cert=[];seen=set();prime=65521;width=len(cols)
 for sample in (0,1,-1,2,-2,3,5,7):
  a=[[ft.rational(str(v(fmpq(sample))),prime) for v in row] for row in mat];ids=list(range(len(a)));chosen=[]
  for k in range(width):
   pivot=next((i for i in range(k,len(a)) if a[i][k]),None)
   if pivot is None:break
   a[k],a[pivot]=a[pivot],a[k];ids[k],ids[pivot]=ids[pivot],ids[k];chosen.append(ids[k]);iv=pow(a[k][k],-1,prime);a[k]=[v*iv%prime for v in a[k]]
   for i in range(k+1,len(a)):
    scale=a[i][k];a[i]=[(v-scale*w)%prime for v,w in zip(a[i],a[k])]
  if len(chosen)!=width or tuple(chosen) in seen:continue
  seen.add(tuple(chosen));det=s.det([mat[i] for i in chosen]);common=common.gcd(det)
  cert.append({'rows':[i+1 for i in chosen],'determinant':s.enc(det)})
  if common.degree()==0:return {'status':'FULL_TERMINAL_LINE_EXCLUDED','T':str(tvalue),'minor_certificates':cert,'gcd':s.enc(common)}
 return {'status':'UNRESOLVED_TERMINAL_RANK_LOCUS','T':str(tvalue),'minor_certificates':cert,'gcd':s.enc(common)}

def run(c,out):
 started=time.monotonic();state={'schema':'jc2-restored-constrained-line/1','case':c,'source_sha256':sha(__file__),'dependencies':{p.name:sha(p) for p in (Path(s.__file__),Path(ft.__file__))},'status':'BUILDING','factors':[],'scope':'Entire complex high-parameter line and terminal coefficient for fixed restored monomials. Necessary slice at z=1; no full source Keller candidate is asserted.'}
 def save():state['seconds']=time.monotonic()-started;atomic(out,state)
 save();rows,cols,m,d,degree=build(c);width=len(cols)
 if len(rows)<width:state['status']='UNRESOLVED_TOO_FEW_PRELIMINARY_ROWS';save();return
 first=tuple(range(width));second=tuple(range(width-1))+(len(rows)-1,)
 assert first!=second
 cache={first:minor(m,d,first,degree),second:minor(m,d,second,degree)};F,G=cache[first],cache[second]
 state.update(rows=rows,columns=cols,terminal_degree_bound=degree,first=[s.enc(x) for x in F],second=[s.enc(x) for x in G],status='ELIMINATING');save()
 projected=s.sylvester(F,G);state['projected_gcd']=s.enc(projected);state['status']='PROJECTION_READY';save()
 if not projected:state['status']='UNRESOLVED_IDENTICALLY_ZERO_PROJECTION';save();return
 if projected.degree()==0:state['status']='ALL_COMPLEX_LINE_EXCLUDED';save();return
 _,factors=projected.factor_squarefree();pending=[(s.monic(v),mult) for v,mult in factors]
 while pending:
  modulus,mult=pending.pop()
  try:
   common=s.ygcd(F,G,modulus)
   if len(common)>1:
    for indices in itertools.combinations(range(len(rows)),width):
     if indices in (first,second):continue
     if indices not in cache:cache[indices]=minor(m,d,indices,degree)
     common=s.ygcd(common,cache[indices],modulus)
     if len(common)==1:break
   factor={'factor':s.enc(modulus),'multiplicity':mult,'common_polynomial_y':[s.enc(v) for v in common],'remaining_common_degree':len(common)-1}
   if not common and modulus.degree()==1:
    factor['terminal_free']=free_terminal(c,-modulus[0]/modulus[1]);factor['status']=factor['terminal_free']['status']
   elif len(common)==1:factor['status']='EXCLUDED_BY_PRELIMINARY_EQUATIONS'
   elif len(common)==2:
    try:factor['full_tail']=rank_certificate(c,factor);factor['status']=factor['full_tail']['status']
    except (ValueError,StopIteration):factor['status']='UNRESOLVED_FULL_TAIL_NONUNIT'
   else:factor['status']='UNRESOLVED_NONLINEAR_TERMINAL_LOCUS'
   state['factors'].append(factor);state['status']='LIFTING';save()
  except s.SplitLocus as split:
   divisor=split.args[0];other,rem=divmod(modulus,divisor);assert not rem and min(divisor.degree(),other.degree())>0;pending.extend((s.monic(v),mult) for v in (divisor,other))
 state['status']='ALL_COMPLEX_LINE_EXCLUDED' if all(f['status'] in ('EXCLUDED_BY_PRELIMINARY_EQUATIONS','FULL_TAIL_EXCLUDED_BY_UNIT_MINOR','FULL_TERMINAL_LINE_EXCLUDED') for f in state['factors']) else 'NECESSARY_LOCUS_REMAINS';save()

def main():
 ap=argparse.ArgumentParser();ap.add_argument('case',type=Path);ap.add_argument('--output',type=Path,required=True);ap.add_argument('--seconds',type=int,default=600);args=ap.parse_args();args.output.parent.mkdir(parents=True,exist_ok=True)
 if args.output.exists():raise ValueError('preserve existing output; use explicit new attempt path')
 signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('task budget')));signal.alarm(args.seconds)
 try:run(json.loads(args.case.read_text()),args.output)
 except (TimeoutError,Exception) as e:
  state=json.loads(args.output.read_text()) if args.output.exists() else {};state.update(status='UNRESOLVED',error=repr(e));atomic(args.output,state)
 signal.alarm(0);r=json.loads(args.output.read_text());receipt={'status':r['status'],'output_sha256':sha(args.output),'source_sha256':sha(__file__),'case_sha256':sha(args.case)};atomic(args.output.with_suffix('.receipt.json'),receipt);print(json.dumps(receipt),flush=True)
if __name__=='__main__':main()
