#!/usr/bin/env python3
"""Cycle-type arithmetic for r=3 sole-active data: MG 3(s-c)>=mu-1, HS3 2s<=mu,
CB (cusp budget, this note s.2) mu<=3s-2c-1-u with u>=0. Lists surviving (type, max u)."""
def parts(n,m):
    if n==0: yield []; return
    for k in range(min(n,m),0,-1):
        for p in parts(n-k,k): yield [k]+p
for mu in range(4,15):
    surv=[]; killed={"MG":0,"HS3":0,"CB":0}
    for t in parts(mu,mu):
        s=sum(l for l in t if l>1); c=sum(1 for l in t if l>1)
        if s==0: continue
        if 3*(s-c)<mu-1: killed["MG"]+=1; continue
        if 2*s>mu: killed["HS3"]+=1; continue
        umax=3*s-2*c-1-mu
        if umax<0: killed["CB"]+=1; continue
        surv.append(("+".join(str(l) for l in t if l>1),"u<=%d"%umax))
    print("mu=%2d killed %s survivors %s"%(mu,killed,surv))
