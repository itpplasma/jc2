#!/usr/bin/env python3
"""Exact residual ten-state presentation. Original equation, no repository imports.
Full symbolic coefficients use --symbolic; --axis specialises all low coordinates
except q_r to zero and q_r to one, retaining u,v,c. No high variable is inverted.
"""
from functools import lru_cache
from itertools import product
import argparse, json, time
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ, GF

BASIS=((0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(1,1,0),(0,2,0),(1,0,1),(0,1,1),(2,0,1))
LEADS=((0,0,2),(3,0,0),(2,1,0),(1,2,0),(0,3,0),(1,1,1),(0,2,1))

def build(d, root=0, low=(), fixed=None, prime=0):
    if d<10: raise ValueError('Ten-generator theorem requires d>=10')
    fixed={} if fixed is None else fixed
    low=tuple(low)
    assert set(low).isdisjoint(fixed) and all(1<=i<=d-4 for i in low)
    if prime:
        D=GF(prime); roots=s.sqrt_mod(3*d,prime,all_roots=True)
        if len(roots)!=2: raise ValueError('Choose a split good prime')
        w=D(roots[root])
    elif s.sqrt(3*d).is_Integer:
        D=QQ; w=D((-1)**root*int(s.sqrt(3*d)))
    else:
        D=QQ.algebraic_field(s.sqrt(3*d)); w=D.from_sympy((-1)**root*s.sqrt(3*d))
    lam=(D(3)+2*w)/D(12-16*d)
    R,*X=ring(','.join(['q'+str(i) for i in low]+['u','v','c']),D)
    u,v,c=X[-3:]; z=R.zero
    Q=[R.one]+[z]*d
    for i,x in zip(low,X): Q[i]=x
    for i,x in fixed.items(): Q[i]=R(x)
    Q[d-3]=u; Q[d-2]=v; Q[d]=c
    def conv(a,b):
        ans=[z for _ in range(len(a)+len(b)-1)]
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y: ans[i+j]+=x*y
        return ans
    def coef(a,j): return a[j] if 0<=j<len(a) else z
    def pc(a,b,j): return sum((a[i]*b[j-i] for i in range(max(0,j-len(b)+1),min(j+1,len(a)))),z)
    Q2=conv(Q,Q); Q3=conv(Q2,Q); Q4=conv(Q2,Q2)
    L=[R(lam)]; k=6-8*d; pivots=[]
    for r in range(1,2*d):
        H=(k+2*r)*pc(L,L,r)-3*pc(L,Q2,r)+3*c*pc(L,Q,r-d)+D(3)*Q4[r]/8-3*c*coef(Q3,r-d)/4
        pivot=D(2*k+4*r)*lam-3 if r<2*d-1 else D(k)*lam-D(3)/2
        assert pivot; pivots.append(pivot); L.append(-H/pivot)
    b=L[-1]; L.append(-c*c/4); mu1=-c*L[-3]/3; mu0=b*L[-3]/3
    LL=conv(L,L); LQ2=conv(L,Q2); LQ=conv(L,Q)
    E=[]
    for r in range(4*d+1):
        E.append((k+2*r)*coef(LL,r)-3*coef(LQ2,r)+3*c*coef(LQ,r-d)-2*b*coef(L,r-2*d+1)+D(3)*coef(Q4,r)/8-3*c*coef(Q3,r-d)/4+D(3)*b*coef(Q2,r-2*d+1)/2-3*mu1*coef(Q,r-3*d+2)+6*mu0*(r==4*d-3))
    assert all(not E[r] for r in list(range(2*d))+list(range(4*d-3,4*d+1)))
    q=list(reversed(Q)); a=list(reversed(L))
    h=[x*c/4 for x in q]; h[1]-=b/6
    q2=conv(q,q)
    inner=[coef(a,j)-coef(q2,j)/4+coef(h,j) for j in range(2*d+1)]
    direct=[6*coef(conv(inner,inner),j)-4*coef(conv(a,[z]+[i*a[i] for i in range(1,len(a))]),j)-6*coef(conv(h,h),j)+b*coef(q2,j-1)-3*mu1*coef(q,j-2)+6*mu0*(j==3) for j in range(4*d+1)]
    assert direct==list(reversed(E))
    return R,X,E,b,pivots

class Presentation:
    def __init__(self,d,root=0,low=(),fixed=None,prime=0):
        self.d=d; self.low=tuple(low); self.nl=len(low)
        self.R,self.X,self.E,self.b,self.pivots=build(d,root,low,fixed,prime)
        self.D=self.R.domain; self.z=self.R.zero; self.hw=(d-3,d-2,d)
        self.weights=tuple(sum(i*j for i,j in zip(a,self.hw)) for a in BASIS)
        self.pos={m:i for i,m in enumerate(BASIS)}; self.rules=[]
        self.ruleweights=(2*d,3*d-9,3*d-8,3*d-7,3*d-6,3*d-5,3*d-4)
        zeros=(0,)*self.nl
        for e,lm in zip(self.ruleweights,LEADS):
            g=self.E[e]
            if self.rules: g=self.normal(g,partial=True)
            coeff=g.get(zeros+lm,self.D.zero)
            assert coeff
            g=g/coeff
            tail=g-self.R.from_dict({zeros+lm:self.D.one})
            assert all(self.highkey(m[-3:])<self.highkey(lm) for m in tail)
            self.rules.append((lm,-tail))
        self.M=[]
        for j in range(3):
            self.M.append([self.vector(self.normal(self.monomial(m)*self.X[-3+j])) for m in BASIS])
        self.seeds=[]
        for i in range(3):
            for j in range(i+1,3):
                for col in range(10):
                    v=self.sub(self.mv(self.M[i],self.M[j][col]),self.mv(self.M[j],self.M[i][col]))
                    if any(v):self.seeds.append((f'C{i}{j}:{col}',self.hw[i]+self.hw[j]+self.weights[col],v))
        for e in range(2*d,4*d-3):
            v=self.vector(self.normal(self.E[e]))
            if any(v):self.seeds.append((f'R{e}',e,v))
    def highkey(self,m):return (sum(a*b for a,b in zip(m,self.hw)),m[1],m[0],m[2])
    def monomial(self,m):return self.R.from_dict({(0,)*self.nl+tuple(m):self.D.one})
    def normal(self,f,partial=False):
        f=f.copy(); out=self.z
        while f:
            mon=max(f,key=lambda m:(self.highkey(m[-3:]),m[:self.nl]))
            coeff=f.pop(mon); hm=mon[-3:]
            for lm,rhs in self.rules:
                if all(a>=b for a,b in zip(hm,lm)):
                    mult=mon[:self.nl]+tuple(a-b for a,b in zip(hm,lm))
                    f+=self.R.from_dict({mult:coeff})*rhs
                    break
            else:out+=self.R.from_dict({mon:coeff})
        if not partial:assert all(m[-3:] in self.pos for m in out)
        return out
    def vector(self,f):
        v=[self.z for _ in BASIS]
        for mon,coeff in f.items():v[self.pos[mon[-3:]]]+=self.R.from_dict({mon[:self.nl]+(0,0,0):coeff})
        return v
    def mv(self,M,v):return [sum((M[j][i]*v[j] for j in range(10)),self.z) for i in range(10)]
    def sub(self,a,b):return [x-y for x,y in zip(a,b)]
    def presentation_columns(self):
        for name,wt,v in self.seeds:
            wc=v
            for c in range(10):
                wv=wc
                for b in range(10):
                    wu=wv
                    for a in range(10):
                        if any(wu):yield (name,(a,b,c),wt+a*self.hw[0]+b*self.hw[1]+c*self.hw[2],wu)
                        wu=self.mv(self.M[0],wu)
                    wv=self.mv(self.M[1],wv)
                wc=self.mv(self.M[2],wc)
    def axis_certificate(self,r):
        assert self.nl==0
        piv={};chosen=[];det=self.D.one
        zero=(0,0,0)
        for name,powers,wt,v in self.presentation_columns():
            vv=[x.get(zero,self.D.zero) for x in v]; assert all(x.is_ground for x in v)
            red=list(vv)
            for k,(pv,_) in sorted(piv.items()):
                cc=red[k]
                if cc:red=[x-cc*y for x,y in zip(red,pv)]
            k=next((i for i,x in enumerate(red) if x),None)
            if k is None:continue
            p=red[k];piv[k]=([x/p for x in red],len(chosen));det*=p
            chosen.append({'seed':name,'powers':powers,'weight':wt,'pivot_row':k})
            if len(piv)==10:break
        rank=len(piv)
        if rank==10:
            perm=[c['pivot_row'] for c in chosen]
            inversions=sum(perm[i]>perm[j] for i in range(10) for j in range(i+1,10))
            det*=(-1)**inversions
            degree=sum(c['weight'] for c in chosen)-sum(self.weights)
            assert degree%r==0
            return {'rank':rank,'exponent':degree//r,'columns':chosen,'determinant':str(self.D.to_sympy(det))}
        return {'rank':rank,'columns':chosen}

def main():
    p=argparse.ArgumentParser();p.add_argument('--d',type=int,default=10);p.add_argument('--root',type=int,default=0);p.add_argument('--axis',type=int);p.add_argument('--symbolic',action='store_true');p.add_argument('--prime',type=int,default=0);p.add_argument('--out')
    args=p.parse_args();start=time.time()
    low=tuple(range(1,args.d-3)) if args.symbolic else ()
    fixed={} if args.axis is None else {args.axis:1}
    A=Presentation(args.d,args.root,low,fixed,args.prime)
    print('BUILT',args.d,args.root,args.axis,'seeds',len(A.seeds),'seconds',time.time()-start,flush=True)
    out={'d':args.d,'root':args.root,'axis':args.axis,'prime':args.prime,'seeds':len(A.seeds),'original_square_oracle':True}
    if args.axis is not None:out.update(A.axis_certificate(args.axis))
    elif not args.symbolic:assert not A.seeds
    else:out['matrices']=[[[str(x.as_expr()) for x in col] for col in M] for M in A.M]
    out['seconds']=time.time()-start
    if args.out:open(args.out,'w').write(json.dumps(out,indent=2)+'\n')
    print({k:v for k,v in out.items() if k not in ['columns','determinant','matrices']},flush=True)
if __name__=='__main__':main()
