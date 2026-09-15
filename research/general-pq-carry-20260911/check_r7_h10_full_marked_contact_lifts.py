"""Exact calibration probe. Prediction before execution: the full outer and
primary marks plus both secondary Newton bounds may remain compatible with
an ENTIRE sourced contact. A zero residual linear system would prove such
lifts exist, not prove the full Keller equations. No generic rank divisions.
"""
from __future__ import annotations
from math import comb
from pathlib import Path
import hashlib
import sympy as s
import signal,time,json

def add(a,b,K):
 c=list(a)+[K.zero]*max(0,len(b)-len(a))
 for j,v in enumerate(b):c[j]+=v
 return c

def mul(a,b,K):
 c=[K.zero]*(len(a)+len(b)-1)
 for i,u in enumerate(a):
  for j,v in enumerate(b):c[i+j]+=u*v
 return c

def power(a,n,K):
 c=[K.one]
 for _ in range(n):c=mul(c,a,K)
 return c

def build(fam,m,n,h,*,contact=True):
 start=time.monotonic(); al=s.symbols('al')
 if fam=='A':
  K=s.QQ.algebraic_field(s.sqrt(-15)); alpha=(K.convert(5)+K.unit)/K.convert(4)
  H=mul(mul([K.zero,K.one],power([-K.one,K.one],4,K),K),[-alpha,K.one],K)
  d=K.one-alpha
 else:
  K=s.QQ.algebraic_field(s.CRootOf(162*al**3-162*al**2+45*al-4,0))
  alpha=None;d=K.one
  H=mul([K.zero,K.one],power([-K.one,K.one],5,K),K)
 HC=power(H,h,K)
 fixed={};var={};desc=[]
 for ell in range(-3*h,6*h+1):
  q=max(0,(ell+1)//2);v=max(0,3*ell-3*h)
  D=6*h+2*ell-q-v; B=3*h-3*ell+v
  deficit=6*h-ell
  ck=(-1)**deficit*sum(comb(6*h,a)*comb(3*h,deficit-a)*4**(deficit-a)
     for a in range(max(0,deficit-3*h),min(6*h,deficit)+1))
  for r in range(D+1):
   key=(ell,r)
   if r==D:fixed[key]=K.convert(ck)
   elif ell>=h and r==0:fixed[key]=HC[ell]
   else:var[key]=len(var)
   desc.append((ell,r,q,B,v,D))
 pw={K.one:[K.one]*(6*h+1)}
 if alpha is not None:pw[alpha]=[alpha**i for i in range(6*h+1)]
 rows=[]
 def row_at(jet,point,der,target=K.zero):
  row={};rhs=target
  for ell,r,q,B,_,__ in desc:
   j=jet-B-r
   if j<0 or j>q or ell<der:continue
   c=K.convert(comb(q,j)*comb(ell,der))*pw[point][ell-der]
   if not c:continue
   key=(ell,r)
   if key in var:
    idx=var[key];row[idx]=row.get(idx,K.zero)+c
   else:rhs-=c*fixed[key]
  rows.append(({k:v for k,v in row.items() if v},rhs))
 for jet in range(3*h):
  order=max(0,(n*(3*h-jet)-h+(n-m)-1)//(n-m))
  for der in range(order):row_at(jet,K.one,der)
  if alpha is not None:
   for der in range(max(0,h-jet)):row_at(jet,alpha,der)
 ordinary=len(rows)
 if contact:
  if fam=='A':
   if h==m:spec=[(0,4*m,d**m),(n-m,1,K.one)]
   else:
    spec=[(j*(n-m),4*n-j*n,K.convert(s.binomial(s.Rational(n,m),j))*d**(n-m*j)) for j in range(5)]
  else:
   beta=K.unit
   if h==m:spec=[(0,5*m,K.one),(n-m,(n+1),K.one),(2*(n-m),1,beta)]
   else:
    def coeff(j):
     ans=K.zero
     for bpow in range(j//2+1):
      l=j-bpow
      ans+=K.convert(s.binomial(s.Rational(n,m),l)*comb(l,bpow))*beta**bpow
     return ans
    spec=[(j*(n-m),5*n-j*n,coeff(j)) for j in range(6)]
  for jet,der,target in spec:row_at(jet,K.one,der,target)
 original=[(rr.copy(),b) for rr,b in rows]
 piv={};res=[]; newton_rank=None
 for row_index,(rr,b) in enumerate(rows):
  if row_index==ordinary:newton_rank=len(piv)
  while rr:
   col=min(rr)
   if col not in piv:
    c=rr[col];piv[col]=({i:x/c for i,x in rr.items()},b/c);break
   old,bb=piv[col];c=rr[col];b-=c*bb
   for i,x in old.items():
    val=rr.get(i,K.zero)-c*x
    if val:rr[i]=val
    elif i in rr:del rr[i]
  if not rr and b:res.append(b)
 if res:raise AssertionError((fam,h,'linear system inconsistent',res))
 # All nonpivot coefficients are exactly zero: an explicit full supported lift.
 sol=[K.zero]*len(var)
 for col in sorted(piv,reverse=True):
  rr,b=piv[col];sol[col]=b-sum((x*sol[i] for i,x in rr.items() if i!=col),K.zero)
 assert all(sum((c*sol[i] for i,c in rr.items()),K.zero)==b for rr,b in original)
 allvalues=dict(fixed)
 for key,col in var.items():allvalues[key]=sol[col]
 # Expand source rows directly in powers of u. This is NOT the binomial jet matrix.
 prows={}
 for ell,r,q,B,v,D in desc:
  c=allvalues[(ell,r)]
  if not c:continue
  pp=prows.setdefault(ell,{})
  for i in range(v+r+1):
   val=c*K.convert(comb(v+r,i)*(-1)**(v+r-i))
   ii=q+i;pp[ii]=pp.get(ii,K.zero)+val
 prows={ell:{i:c for i,c in pp.items() if c} for ell,pp in prows.items()}
 # Every plane support exponent is checked independently from expanded coefficients.
 count=0
 for ell,pp in prows.items():
  for i,c in pp.items():
   j=2*i-ell
   assert i>=0 and j>=0 and 2*i-j<=6*h and 2*j-3*i<=6*h
   count+=1
 print(fam,m,n,'h',h,'variables',len(var),'Newton rank',newton_rank,
       'combined rank',len(piv),'remaining',len(var)-len(piv),'monomials',count,'sec',time.monotonic()-start,flush=True)
 return K,prows,allvalues,{'family':fam,'m':m,'n':n,'h':h,'variables':len(var),'newton_rank':newton_rank,'rank':len(piv),'remaining':len(var)-len(piv),'seconds':time.monotonic()-start}

# Predictions were fixed before this run. All full marks and source contacts
# will be retained; the two source scalars can be matched by triangular
# additions. The full Jacobian will still fail (a witnessed nonzero row).

def values(prows,K,point=1):
 a={};b={}
 for ell,pp in prows.items():
  a[ell]=sum((c*K.convert(point)**i for i,c in pp.items()),K.zero)
  b[ell]=sum((i*c*K.convert(point)**(i-1) for i,c in pp.items() if i),K.zero)
 return a,b

def source_scalar(F,G,K):
 f,df=values(F,K);g,dg=values(G,K)
 return sum((i*f[i]*dg.get(1-i,K.zero)-(1-i)*df[i]*g.get(1-i,K.zero) for i in f),K.zero)

def gradient_at_origin(P,K):
 return P.get(2,{}).get(1,K.zero),P.get(-1,{}).get(0,K.zero)

def origin_jac(F,G,K):
 fx,fy=gradient_at_origin(F,K);gx,gy=gradient_at_origin(G,K)
 return fx*gy-fy*gx

def add_delta_monomial(P,ell,u_power,delta_power,c,K):
 row=P.setdefault(ell,{})
 for i in range(delta_power+1):
  j=i+u_power
  row[j]=row.get(j,K.zero)+c*comb(delta_power,i)*(-1)**(delta_power-i)
  if not row[j]:del row[j]

def jets(P,h,cap,K):
 out=[]
 for jet in range(cap):
  row={}
  for ell,pp in P.items():
   r=jet-3*h+3*ell
   if r<0:continue
   c=sum((v*comb(i,r) for i,v in pp.items() if i>=r),K.zero)
   if c:row[ell]=c
  out.append(row)
 return out

def inspect_plane(P,h,fam,m,n,K):
 """Independent oracle: ONLY the expanded plane coefficients are used."""
 aa=(K.convert(5)+K.unit)/4 if fam=='A' else None
 H=mul(mul([K.zero,K.one],power([-K.one,K.one],4,K),K),[-aa,K.one],K) if fam=='A' else mul([K.zero,K.one],power([-K.one,K.one],5,K),K)
 HH=power(H,h,K)
 checked=0
 for ell in range(-3*h,6*h+1):
  pp=P.get(ell,{})
  for i,c in pp.items():
   j=2*i-ell
   assert i>=0 and j>=0 and 2*i-j<=6*h and 2*j-3*i<=6*h
   checked+=1
  deficit=6*h-ell
  ck=(-1)**deficit*sum(comb(6*h,j)*comb(3*h,deficit-j)*4**(deficit-j)
      for j in range(max(0,deficit-3*h),min(6*h,deficit)+1))
  assert pp.get(6*h+2*ell,K.zero)==K.convert(ck)
  checked+=1
  # Negative finite powers must cancel, not be silently truncated.
  for derivative in range(max(0,3*ell-3*h)):
   assert sum((c*comb(i,derivative) for i,c in pp.items() if i>=derivative),K.zero)==K.zero
   checked+=1
 expected={3*h+i:K.convert(comb(15*h,i)*(-1)**(15*h-i)) for i in range(15*h+1)}
 assert P[6*h]==expected
 ff=jets(P,h,3*h,K)
 assert ff[0]=={i:c for i,c in enumerate(HH) if c}
 face={}
 for jet,pol in enumerate(ff):
  I=3*h-jet
  bound=max(0,(n*I-h+(n-m)-1)//(n-m))
  for der in range(bound):
   assert sum((c*comb(i,der) for i,c in pol.items() if i>=der),K.zero)==K.zero
   checked+=1
  if fam=='A':
   for der in range(max(0,h-jet)):
    assert sum((c*comb(i,der)*aa**(i-der) for i,c in pol.items() if i>=der),K.zero)==K.zero
    checked+=1
  k_num=n*I-h
  if k_num>=0 and k_num%(n-m)==0:
   der=k_num//(n-m)
   c=sum((c*comb(i,der) for i,c in pol.items() if i>=der),K.zero)
   if c:face[(der,I)]=c
 return face,checked

def face_jac(F,G,K):
 out={}
 for (k,i),a in F.items():
  for (l,j),b in G.items():
   key=(k+l-1,i+j-1)
   out[key]=out.get(key,K.zero)+(k*j-i*l)*a*b
 return {k:v for k,v in out.items() if v}

def window_row(F,G,m,n,r,infinity,K):
 if infinity:
  ff=[{l:pp.get(6*m+2*l-j,K.zero) for l,pp in F.items() if pp.get(6*m+2*l-j,K.zero)} for j in range(r+1)]
  gg=[{l:pp.get(6*n+2*l-j,K.zero) for l,pp in G.items() if pp.get(6*n+2*l-j,K.zero)} for j in range(r+1)]
  M,N=6*m,6*n
 else:ff=jets(F,m,r+1,K);gg=jets(G,n,r+1,K);M,N=3*m,3*n
 ans={}
 for a in range(r+1):
  b=r-a
  for i,c in ff[a].items():
   for j,d in gg[b].items():
    ell=i+j-1;ans[ell]=ans.get(ell,K.zero)+(i*(b-N)+j*(M-a))*c*d
 return {ell:c for ell,c in ans.items() if c}

def serial(c):
 return [str(x) for x in c.to_list()[::-1]]

def export(P,K):
 return [[i,2*i-ell,serial(c)] for ell,pp in sorted(P.items()) for i,c in sorted(pp.items()) if c]

def replay(family):
 al=s.symbols('al')
 if family=='A':
  relation=al*al+15
  source=35*(1-al)/512
 else:
  relation=162*al**3-162*al**2+45*al-4
  source=-s.Rational(28,2187)+s.Rational(98,729)*al-s.Rational(98,243)*al**2
 assert s.Poly(relation,al).is_irreducible
 assert s.gcd(s.Poly(relation,al),s.Poly(source,al)).degree()==0
 m,n=(2,7) if family=='A' else (3,7)
 FA=build(family,m,n,m);GA=build(family,m,n,n)
 K=FA[0];F=FA[1];G=GA[1]
 ff,count1=inspect_plane(F,m,family,m,n,K)
 gg,count2=inspect_plane(G,n,family,m,n,K)
 J=face_jac(ff,gg,K)
 assert set(J)=={(0,1)}
 kappa=-J[(0,1)]
 assert kappa
 # Constant-pivot normalization makes both source-scalar comparisons exact.
 fx,_=gradient_at_origin(F,K)
 add_delta_monomial(F,2,1,6,K.one-fx,K)
 assert gradient_at_origin(F,K)[0]==K.one
 H1=-(K.convert(5)+K.unit)/4 if family=='A' else -K.one
 before=source_scalar(F,G,K)
 b=(kappa-before)/(m*H1**m)
 add_delta_monomial(G,-(m-1),0,1,b,K)
 assert source_scalar(F,G,K)==kappa
 c=kappa-origin_jac(F,G,K)
 add_delta_monomial(G,-1,0,2,c,K)
 assert origin_jac(F,G,K)==source_scalar(F,G,K)==kappa
 # Recheck EVERYTHING after the two actual plane-polynomial modifications.
 fnew,c1=inspect_plane(F,m,family,m,n,K)
 gnew,c2=inspect_plane(G,n,family,m,n,K)
 assert fnew==ff and gnew==gg
 assert face_jac(fnew,gnew,K)==J
 failures={}
 for infinity in (False,True):
  for r in range(4):
   row=window_row(F,G,m,n,r,infinity,K)
   if row:
    ell=min(row)
    failures['infinity' if infinity else 'finite']={'r':r,'ell':ell,'coefficient':serial(row[ell])}
    break
 assert failures, 'No failure found in first four rows: inspect full windows!'
 data={'family':family,'m':m,'n':n,'generator_polynomial':str(K.mod.to_list()),
       'kappa':serial(kappa),'F':export(F,K),'G':export(G,K)}
 dest=Path(__file__).with_name('r7_h10_contact_lift_'+family+'.json')
 dest.write_text(json.dumps(data,separators=(',',':'))+'\n')
 report={'family':family,'F_rank':FA[3],'G_rank':GA[3],
         'exact_audits':count1+count2+c1+c2,'kappa':serial(kappa),
         'source_scalars_matched':True,'full_contact_matched':True,
         'failed_homogeneous_windows':failures,'data_sha256':hashlib.sha256(dest.read_bytes()).hexdigest()}
 print('PASS literal full-marked contact lift',family,'failed full windows:',failures,flush=True)
 return report

if __name__=='__main__':
 if not __debug__: raise RuntimeError('Run without -O: exact assertions are required.')
 signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('55 second cap')))
 signal.alarm(55);start=time.monotonic()
 reports=[replay(fam) for fam in ('A','B')]
 result={'status':'PASS','seconds':round(time.monotonic()-start,3),'calibrations':reports,
         'scope':'Exact full-marked polynomial lifts of nonzero-source contacts, NOT full Keller solutions.'}
 Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
 signal.alarm(0)
 print(json.dumps(result,indent=2))
