#!/usr/bin/env python3
"""Bounded homogeneous-space replay for the R7 Hilbert-Betti note.
All arithmetic emitted here is modulo 30071. Characteristic-zero promotion
requires the exact rank sandwiches proved in the note, not this label alone.
One degree per run; use --cache DIR to reuse large homogeneous spaces.
Examples: --d 7 --T 39 --mode hilbert; --d 7 --T 39 --mode power --power 3.
Known upper bounds beyond (14,21,30,39) are inherited from T9, not assumed
as new conclusions. Full Hilbert-space mode does NOT use those bounds.
Requires SymPy, NumPy and g++; no external algebra package or network.
"""
import argparse,ctypes,hashlib,json,os,pathlib,signal,subprocess,tempfile,time
import numpy as np
import check_r7_resj_hilbert_betti as h
CPP=r'''
#include <cstdint>
#include <algorithm>
extern "C" int rref(uint32_t* a,int n,int m,int* piv){
 constexpr uint32_t p=30071;int r=0;
 auto power=[](uint64_t x,uint32_t e){uint64_t y=1;while(e){if(e&1)y=y*x%p;x=x*x%p;e>>=1;}return uint32_t(y);};
 for(int j=0;j<m&&r<n;j++){
  int k=r;while(k<n&&!a[size_t(k)*m+j])k++;if(k==n)continue;
  if(k!=r)for(int c=j;c<m;c++)std::swap(a[size_t(k)*m+c],a[size_t(r)*m+c]);
  uint32_t inv=power(a[size_t(r)*m+j],p-2);
  for(int c=j;c<m;c++)a[size_t(r)*m+c]=uint64_t(a[size_t(r)*m+c])*inv%p;
  for(int i=r+1;i<n;i++)if(uint32_t v=a[size_t(i)*m+j]){
   a[size_t(i)*m+j]=0;
   for(int c=j+1;c<m;c++){uint32_t z=uint64_t(v)*a[size_t(r)*m+c]%p;uint32_t& x=a[size_t(i)*m+c];x=x>=z?x-z:x+p-z;}
  }piv[r++]=j;
 }
 for(int k=r-1;k>=0;k--){int j=piv[k];for(int i=0;i<k;i++)if(uint32_t v=a[size_t(i)*m+j]){
  a[size_t(i)*m+j]=0;
  for(int c=j+1;c<m;c++){uint32_t z=uint64_t(v)*a[size_t(k)*m+c]%p;uint32_t& x=a[size_t(i)*m+c];x=x>=z?x-z:x+p-z;}
 }}return r;
}
'''
H={4:[1,1,2,2,4,4,6,6,8,7,8,6,6,3,2],5:[1,1,2,3,4,6,8,10,13,16,19,22,25,27,29,30,29,28,25,20,14,6],6:[1,1,2,3,5,6,10,12,17,21,28,33,43,49,60,68,80,87,100,105,115,118,124,120,121,109,100,80,61,29,1],7:[1,1,2,3,5,7,10,14,19,25,33,42,54,67,83,101,122,145,171,199,230,262,296,330,365,399,431,460,485,504,516,519,512,493,460,413,349,269,170,54]}
SOC={4:{12:1,13:1,14:2},5:{20:8,21:6},6:{28:31,29:28,30:1},7:{37:45,38:116,39:54}}

class Accelerated:
    def __init__(self):
        self.tmp=tempfile.TemporaryDirectory(prefix='jc2-r7-hilbert-')
        path=pathlib.Path(self.tmp.name);(path/'rref.cpp').write_text(CPP)
        subprocess.run(['g++','-O3','-shared','-fPIC',str(path/'rref.cpp'),'-o',str(path/'rref.so')],check=True,timeout=10)
        self.lib=ctypes.CDLL(str(path/'rref.so'));self.lib.rref.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_void_p]
    def __call__(self,rows,D):
        rows=[{i:x for i,x in row.items() if x} for row in rows];rows=[row for row in rows if row]
        if not rows:return {}
        assert D.is_FiniteField and int(D.mod)==30071
        n=len(rows);m=1+max(max(row) for row in rows);a=np.zeros((n,m),dtype=np.uint32)
        for i,row in enumerate(rows):
            for j,v in row.items():a[i,j]=int(v)
        pp=np.zeros(min(n,m),dtype=np.int32);rank=self.lib.rref(a.ctypes.data,n,m,pp.ctypes.data)
        return {int(pp[i]):{int(j):D(int(a[i,j])) for j in np.flatnonzero(a[i])} for i in range(rank)}

def cached(q,cache):
    original=q.space
    signature=hashlib.sha256(json.dumps([[(list(m),int(v)) for m,v in sorted(f.items())] for f in q.F]).encode()).hexdigest()
    if cache:cache=pathlib.Path(cache);cache.mkdir(parents=True,exist_ok=True)
    def space(T):
        if T in q.spaces:return q.spaces[T]
        if q.zero_bound is not None and T>q.zero_bound:return ([],{},{},[],{},0)
        file=cache/f'd{q.d}_T{T}_30071.json' if cache else None
        if file and file.exists():
            z=json.loads(file.read_text());assert z['signature']==signature
            mons=[tuple(m) for m in z['mons']];ep={int(i):{int(j):q.D(v) for j,v in row.items()} for i,row in z['ep'].items()};b=z['b']
            sp=(mons,{m:i for i,m in enumerate(mons)},ep,b,{i:j for j,i in enumerate(b)},z['rows']);q.spaces[T]=sp;return sp
        sp=original(T)
        if file:
            text=json.dumps({'signature':signature,'mons':sp[0],'ep':{int(i):{int(j):int(v) for j,v in row.items()} for i,row in sp[2].items()},'b':sp[3],'rows':sp[-1]})
            tmp=file.with_suffix('.part');tmp.write_text(text);os.replace(tmp,file)
        return sp
    q.space=space

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--d',type=int,default=5,choices=range(4,8));ap.add_argument('--T',type=int,default=20);ap.add_argument('--mode',choices=['hilbert','socle','q1','power','maps'],default='hilbert');ap.add_argument('--power',type=int,default=3);ap.add_argument('--cache');ap.add_argument('--output');args=ap.parse_args()
    signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError('55-second cap')));signal.alarm(55)
    started=time.time();acc=Accelerated();h.echelon=acc;q=h.Quot(args.d,30071);cached(q,args.cache)
    if args.mode!='hilbert':q.zero_bound=len(H[args.d])-1
    T=args.T;sp=q.space(T);dim=len(sp[3]);expected=H[args.d][T] if 0<=T<len(H[args.d]) else 0;assert dim==expected
    out={'d':args.d,'T':T,'prime':30071,'H':dim,'mode':args.mode,'arithmetic':'MODULAR; apply the note for exact rank-sandwich conclusions'}
    if args.mode=='power':
        assert T==args.power*(2*args.d-1)
        nf=q.reduce(T,q.b**args.power)
        if args.d==7 and args.power==3:assert nf
        out.update(power=args.power,normal_form={int(i):int(v) for i,v in nf.items()},basis=[sp[0][j] for j in sp[3]])
    elif args.mode in ['socle','q1','maps']:
        gs=q.X[:1] if args.mode=='q1' else q.X+([q.b] if args.mode=='maps' else [])
        ws=q.W[:1] if args.mode=='q1' else q.W+((2*q.d-1,) if args.mode=='maps' else ())
        cols=[{} for _ in range(dim)];off=0;ranks=[]
        for gi,(g,w) in enumerate(zip(gs,ws)):
            mm=q.mul(T,g,w);nh=len(q.space(T+w)[3]);rank=dim-q.kernel(mm,nh);ranks.append(rank)
            if gi<q.n:
                for j,col in enumerate(mm):
                    for i,v in col.items():cols[j][off+i]=v
                off+=nh
            if args.mode=='maps' and q.d<=6:assert rank==min(dim,nh)
        ker=q.kernel(cols,off);out.update(ranks=ranks,stacked_kernel=ker)
        if args.mode in ['socle','maps']:assert ker==SOC[args.d].get(T,0)
        else:
            nh=H[args.d][T+1] if T+1<len(H[args.d]) else 0
            assert ranks[0]==min(dim,nh)
    else:out.update(ambient=len(sp[0]),cofactors=sp[-1],rank=len(sp[2]))
    out['seconds']=time.time()-started
    text=json.dumps(out,indent=2)
    if args.output:pathlib.Path(args.output).write_text(text+'\n')
    print(text);print('PASS finite replay')
if __name__=='__main__':main()
