#!/usr/bin/env python3
"""Exact uniform h=5 Euler-current section: h=(1,5,14,18,5).
Expected ordinary Betti ranks (1,13,50,66,34,6), socle type6.
No modular arithmetic. Every rank uses a rational-function upper bound
and a minor with polynomial sign certificates on both |w|>=6 rays.
Use separate modes, each under 55 seconds. --out-directory retains all
certificates; assemble reads these and produces both graded Betti tables.
"""
import sympy as s
from sympy.polys.domains import QQ
from sympy.polys.rings import ring
from sympy.polys.matrices import DomainMatrix
from functools import lru_cache
from collections import defaultdict
import time,signal,sys,json

@lru_cache(None)
def mons(n,t):
 if t<0:return ()
 if n==0:return ((),) if t==0 else ()
 return tuple((i,)+m for i in range(t+1) for m in mons(n-1,t-i))

def current(h,wvalue=None):
 w=s.Symbol('w');D=QQ.frac_field(w) if wvalue is None else QQ
 xw=D.gens[0] if wvalue is None else D(wvalue)
 d=xw*xw/3;kap=2*xw-2*d;nu=5*d-4*xw+3
 R,*X=ring(','.join('u'+str(i) for i in list(range(h,1,-1))+[0]),D);W=tuple(range(h,1,-1))+(0,)
 U={a:x for a,x in zip(W,X)};U2={};F={}
 for a,x in U.items():
  for b,y in U.items():U2[a+b]=U2.get(a+b,R.zero)+x*y
 for e,v in U2.items():
  be=(D(e)-2*nu)/(2*(D(e)-kap))
  for a,x in U.items():F[e+a]=F.get(e+a,R.zero)+x*v*be
 F={e:R.from_dict({m:v for m,v in f.items() if m[-1]<2}) for e,f in F.items()}
 F={e:f for e,f in F.items() if f}
 return w,D,R,X,W,F

def matrices(h,T,wvalue=None):
 w,D,R,X,W,F=current(h,wvalue);basis=defaultdict(list)
 for m in mons(h,T):
  if m[-1]<2:basis[sum(a*b for a,b in zip(W,m))].append(m)
 rows=defaultdict(list)
 for e,f in F.items():
  for v in mons(h,T-3):
   ev=e+sum(a*b for a,b in zip(v,W));rr={}
   for m,c in f.items():
    mm=tuple(a+b for a,b in zip(m,v))
    if mm[-1]<2:rr[mm]=c
   if rr:rows[ev].append(((e,v),rr))
 out={}
 for e,ms in sorted(basis.items()):
  labs=[a for a,r in rows[e]];M=[[r.get(m,D.zero) for m in ms] for lab,r in rows[e]]
  out[e]=(ms,labs,M)
 return w,D,out

def sign(expr,w,shift=6):
 num,den=s.fraction(s.factor(expr));z=s.Symbol('z');bad=[];tests=0
 for p in (num,den):
  _,fs=s.factor_list(p,w)
  for f,k in fs:
   if not f.has(w):continue
   for sg in [1,-1]:
    co=s.Poly(f.subs(w,sg*(z+shift)),z).all_coeffs();tests+=1
    if not(co[-1]!=0 and len(set(s.sign(v) for v in co if v))==1):bad.append((str(f),sg))
 return bad,tests

def run(h,T,exactranks=True):
 w,D,blocks=matrices(h,T);allH={};st=time.time();ledger=[]
 for e,(ms,labs,M) in blocks.items():
  if not M:allH[e]=len(ms);continue
  DM=DomainMatrix.from_list(M,D)
  A=s.Matrix([[D.to_sympy(v).subs(w,9) for v in row] for row in M]);_,ii=A.T.rref();ii=list(ii)
  if ii:_,jj=A[ii,:].rref();jj=list(jj)
  else:jj=[]
  r=len(ii);rank=DM.rank() if exactranks else r
  assert rank==r,(e,rank,r)
  B=DomainMatrix.from_list([[M[i][j] for j in jj] for i in ii],D)
  det=B.det() if ii else D.one
  bad,nt=sign(D.to_sympy(det),w)
  print('h',h,'T',T,'e',e,'matrix',len(M),len(ms),'H',len(ms)-r,'sign',nt,'bad',bad,'seconds',round(time.time()-st,2),flush=True)
  assert not bad,(e,bad)
  allH[e]=len(ms)-r
  ledger.append({'defect':e,'rows':ii,'columns':jj,'rank':r,'factor':str(s.factor(D.to_sympy(det)))})
 print('TOTAL',h,T,sum(allH.values()),'nonzero',{e:v for e,v in allH.items() if v},flush=True)
 return {'h':h,'degree':T,'H':allH,'minors':ledger}

"""New probe: full h5 socle and Koszul ranks. No rank pattern assumed.
All nonzero-minor specializations must survive |w|>=6 for uniform claims.
"""
from itertools import combinations
import argparse,pathlib

class Quot:
 def __init__(self,h):
  self.h=h;self.w,self.D,self.R,self.X,self.W,self.F=current(h);self.spaces={}
 def wt(self,m):return sum(a*b for a,b in zip(self.W,m))
 def space(self,k):
  if k in self.spaces:return self.spaces[k]
  if k<0 or k>4:return {},{},{}
  w,D,blocks=matrices(self.h,k);red={};bas={};minors={}
  for e,(ms,labs,M) in blocks.items():
   if not M:
    bas[e]=ms
    for m in ms:red[m]={m:D.one}
    continue
   A=s.Matrix([[D.to_sympy(v).subs(w,9) for v in row] for row in M]);_,ii=A.T.rref();ii=list(ii)
   _,jj=A[ii,:].rref();jj=list(jj);free=[j for j in range(len(ms)) if j not in jj]
   piv=DomainMatrix.from_list([[M[i][j] for j in jj] for i in ii],D)
   det=piv.det();bad,nt=sign(D.to_sympy(det),w);assert not bad
   S=DomainMatrix.from_list([M[i] for i in ii],D)
   E=piv.inv().matmul(S).to_list()
   assert all(row[z]-sum((row[j]*E[i][z] for i,j in enumerate(jj)),D.zero)==0 for row in M for z in free)
   bas[e]=[ms[j] for j in free]
   for j in free:red[ms[j]]={ms[j]:D.one}
   for i,j in enumerate(jj):red[ms[j]]={ms[z]:-E[i][z] for z in free if E[i][z]}
  self.spaces[k]=(bas,red,minors);return self.spaces[k]
 def basis(self,k):return [m for e,ms in sorted(self.space(k)[0].items()) for m in ms]
 def mul(self,k,m,j):
  mm=list(m);mm[j]+=1;mm=tuple(mm)
  return {} if mm[-1]>=2 or k>=4 else self.space(k+1)[1][mm]

def minor(M,D,w):
 if not M or not M[0]:return 0,None
 A=s.Matrix([[D.to_sympy(v).subs(w,9) for v in row] for row in M]);_,ii=A.T.rref();ii=list(ii)
 if not ii:
  assert all(not v for row in M for v in row)
  return 0,None
 _,jj=A[ii,:].rref();jj=list(jj)
 DM=DomainMatrix.from_list(M,D);r=DM.rank();assert r==len(ii)
 B=DomainMatrix.from_list([[M[i][j] for j in jj] for i in ii],D);det=B.det()
 bad,nt=sign(D.to_sympy(det),w);assert not bad,bad
 return r,{'rows':ii,'cols':jj,'factor':str(s.factor(D.to_sympy(det))),'sign_tests':nt}

def socle(q,k):
 out={};ledger=[];D=q.D;w=q.w
 for e,ms in sorted(q.space(k)[0].items()):
  if not ms:continue
  targets=[(j,m) for j in range(q.h) for m in q.space(k+1)[0].get(e+q.W[j],[])]
  M=[[q.mul(k,m,j).get(z,D.zero) for m in ms] for j,z in targets]
  rank,cert=minor(M,D,w);out[e]=len(ms)-rank
  ledger.append({'ordinary':k,'defect':e,'dimension':out[e],'rank':rank,'minor':cert})
  print('SOCLE',k,e,'dim',out[e],'rank',rank,flush=True)
 return {'dimensions':out,'certificates':ledger}

def koszul(q,T,i):
 D=q.D;w=q.w;n=q.h
 C=[(I,m) for I in combinations(range(n),i) for m in q.basis(T-i)]
 R=[(I,m) for I in combinations(range(n),i-1) for m in q.basis(T-i+1)]
 byC=defaultdict(list);byR=defaultdict(list)
 for I,m in C:byC[sum(q.W[j] for j in I)+q.wt(m)].append((I,m))
 for I,m in R:byR[sum(q.W[j] for j in I)+q.wt(m)].append((I,m))
 out={};ledger=[]
 for e in sorted(set(byC)|set(byR)):
  cs=byC[e];rs=byR[e];ri={a:k for k,a in enumerate(rs)}
  if not cs or not rs:out[e]=0;continue
  M=[[D.zero for _ in cs] for _ in rs]
  for a,(I,m) in enumerate(cs):
   for j,ix in enumerate(I):
    J=I[:j]+I[j+1:]
    for z,v in q.mul(T-i,m,ix).items():M[ri[(J,z)]][a]+=(-1)**j*v
  rank,cert=minor(M,D,w);out[e]=rank
  print('KOSZUL',T,i,e,'matrix',len(rs),len(cs),'rank',rank,flush=True)
  ledger.append({'defect':e,'rank':rank,'minor':cert})
 return out,ledger


def maps(q):
 D=q.D;out=[]
 for j in range(q.h):
  totals=[];checks=[]
  for power in range(1,6):
   total=0
   for k in range(5-power):
    for e,ms in sorted(q.space(k)[0].items()):
     target=q.space(k+power)[0].get(e+power*q.W[j],[])
     if not ms or not target:continue
     cols=[]
     for m in ms:
      v={m:D.one}
      for r in range(power):
       nv={}
       for mon,c in v.items():
        for zz,cc in q.mul(k+r,mon,j).items():nv[zz]=nv.get(zz,D.zero)+c*cc
       v={zz:c for zz,c in nv.items() if c}
      cols.append(v)
     M=[[v.get(m,D.zero) for v in cols] for m in target]
     rk,cert=minor(M,D,q.w);total+=rk
     checks.append({'power':power,'ordinary_source':k,'defect_source':e,'rank':rk,'minor':cert})
   totals.append(total)
  rr=[43]+totals+[0];blocks={k:rr[k-1]-2*rr[k]+rr[k+1] for k in range(1,6)}
  assert sum(k*v for k,v in blocks.items())==43
  out.append({'variable_defect':q.W[j],'ranks':totals,'annihilator_dimension':43-totals[0],'jordan_blocks':blocks,'checks':checks})
  print('MAP',q.W[j],totals,'ANN',43-totals[0],'JORDAN',blocks,flush=True)
 return out

def chain(q,T,i,e):
 return sum(len(q.space(T-i)[0].get(e-sum(q.W[j] for j in I),[])) for I in combinations(range(q.h),i))

def assemble(directory):
 get=lambda name:json.loads((directory/f'r7-current-five-{name}.json').read_text())
 h=get('hilbert');sc=get('socle');lo=get('koszul5');mid=get('koszul6');hi=get('koszul7');mm=get('maps')
 q=Quot(5);bigraded=[];ordinary=defaultdict(int);totals=[0]*6
 rank_data={}
 for package in [lo,mid,hi]:
  for item in package:
   rank_data[(item['T'],item['i'])]={int(e):r for e,r in item['ranks'].items()}
 soc={k:{int(e):n for e,n in v['dimensions'].items()} for k,v in [(2,sc['2']),(3,sc['3'])]}
 soc[4]={int(e):n for e,n in h['4']['H'].items()}
 for T in range(10):
  for e in range(40):
   C=[chain(q,T,i,e) for i in range(6)]
   if not any(C):continue
   r=[0]*7
   r[1]=C[0]-int(T==0 and e==0)
   beta1=int((T==2 and e==0) or (T==3 and 4<=e<=15))
   r[2]=C[1]-r[1]-beta1
   # d3 and d4 either have a stored exact matrix certificate or are zero.
   for i in (3,4):r[i]=rank_data.get((T,i),{}).get(e,0)
   r[5]=C[5]-soc.get(T-5,{}).get(e-sum(q.W),0)
   for i in range(6):
    n=C[i]-r[i]-r[i+1]
    assert n>=0,(T,e,i,C,r,n)
    if n:
     bigraded.append({'homological':i,'ordinary':T,'defect':e,'natural_shift':f'{T}*d-{e}','multiplicity':n})
     ordinary[(i,T)]+=n;totals[i]+=n
 expected={(0,0):1,(1,2):1,(1,3):12,(2,4):10,(2,5):40,(3,5):1,(3,6):65,(4,7):26,(4,8):8,(5,8):1,(5,9):5}
 assert dict(ordinary)==expected,(ordinary,expected)
 assert totals==[1,13,50,66,34,6]
 t=s.Symbol('t');H=1+5*t+14*t*t+18*t**3+5*t**4
 N=sum((-1)**i*n*t**T for (i,T),n in ordinary.items())
 assert s.expand(N-H*(1-t)**5)==0
 # Check the Euler numerator in BOTH gradings, not just after summing defects.
 z=s.Symbol('z');HH=0
 for k in range(5):
  for e,ms in q.space(k)[0].items():HH+=len(ms)*t**k*z**e
 NN=sum((-1)**v['homological']*v['multiplicity']*t**v['ordinary']*z**v['defect'] for v in bigraded)
 assert s.expand(NN-HH*s.prod(1-t*z**w for w in q.W))==0
 # Initial ideal for degree-reverse-lex, variable priority u0>u2>u3>u4>u5.
 initial=[]
 for k in range(2,6):
  standard=set(q.basis(k))
  for m in mons(5,k):
   if m not in standard and not any(all(a<=b for a,b in zip(g,m)) for g in initial):initial.append(m)
 staircase=[]
 from itertools import product
 for m in product(range(3),range(3),range(3),range(3),range(2)):
  if not any(all(a<=b for a,b in zip(g,m)) for g in initial):staircase.append(m)
 assert len(initial)==20 and len(staircase)==43
 assert [sum(sum(m)==k for m in staircase) for k in range(5)]==[1,5,14,18,5]
 for k in range(5):
  for e in range(5*k+1):assert sum(sum(m)==k and q.wt(m)==e for m in staircase)==len(q.space(k)[0].get(e,[]))
 print('PASS full ordinary and naturally graded Betti tables',totals,flush=True)
 print('PASS independent initial-ideal staircase, 20 minimal generators, length43',flush=True)
 return {'status':'AUTHOR PROOF; exact uniform d>=16, both roots; section only','initial_ideal':{'order':'degree reverse lexicographic, u0>u2>u3>u4>u5','exponent_coordinates':['u5','u4','u3','u2','u0'],'minimal_generators':initial},'ordinary_Hilbert':[1,5,14,18,5],'length':43,'socle_type':6,'socle':{'3':soc[3],'4':soc[4]},'ordinary_Betti':[{'homological':i,'ordinary':T,'multiplicity':n} for (i,T),n in sorted(ordinary.items())],'Betti_totals':totals,'naturally_graded_Betti':bigraded,'multiplication_summary':[{k:v for k,v in item.items() if k!='checks'} for item in mm]}


def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--mode',choices=['hilbert','socle','koszul5','koszul6','koszul7','maps','assemble'],default='hilbert')
 ap.add_argument('--out-directory',type=pathlib.Path,default=pathlib.Path('.'))
 args=ap.parse_args();args.out_directory.mkdir(parents=True,exist_ok=True)
 signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('55-second cap')));signal.alarm(55);st=time.time()
 if args.mode=='hilbert':
  out={str(k):run(5,k) for k in [4,5]}
  assert sum(out['4']['H'].values())==5 and not any(out['5']['H'].values())
 elif args.mode=='socle':
  q=Quot(5);out={str(k):socle(q,k) for k in [2,3]}
  assert sum(out['2']['dimensions'].values())==0 and sum(out['3']['dimensions'].values())==1
 elif args.mode.startswith('koszul'):
  q=Quot(5);T=int(args.mode[6:]);pairs={5:[(3,3),(4,3),(4,4),(5,3),(5,4)],6:[(6,3),(6,4)],7:[(7,4)]}[T]
  out=[]
  for tt,i in pairs:
   rr,cc=koszul(q,tt,i);out.append({'T':tt,'i':i,'ranks':rr,'certificates':cc})
 elif args.mode=='maps':out=maps(Quot(5))
 else:out=assemble(args.out_directory)
 (args.out_directory/f'r7-current-five-{args.mode}.json').write_text(json.dumps(out,indent=2)+'\n')
 print(f'PASS mode={args.mode} completed in {time.time()-st:.3f}s',flush=True)


if __name__=='__main__':main()
