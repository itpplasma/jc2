#!/usr/bin/env python3
"""Independent oracle for the auxiliary-existence locus: over F_p, for random (a,b) and EVERY c in F_p,
solve the FULL 12x8 linear system [xy h(t), x^2 q]=x^2 q (q=(t-1)^16 s1^2, no division, no triangular
elimination) by Gaussian elimination mod p; compare the solvable c with the roots of Singular's surface."""
import random, re
p=1009; random.seed(7)
def pmul(A,B):
    r=[0]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        if x:
            for j,y in enumerate(B): r[i+j]=(r[i+j]+x*y)%p
    return r
def padd(A,B):
    n=max(len(A),len(B)); return [((A[i] if i<len(A) else 0)+(B[i] if i<len(B) else 0))%p for i in range(n)]
def sc(k,A): return [(k*x)%p for x in A]
def deriv(A): return [(i*A[i])%p for i in range(1,len(A))] or [0]
def solvable(a,b,c):
    s1=[c,b,a,1]; q=[1]
    for _ in range(16): q=pmul(q,[p-1,1])
    q=pmul(q,pmul(s1,s1))
    cols=[]
    for k in range(8):
        h=[0]*k+[1]
        e=padd(padd(pmul(sc(2,[0,1]),pmul(deriv(q),h)),sc(p-2,pmul(q,h))),sc(p-6,pmul([0,1],pmul(q,deriv(h)))))
        cols.append(e)
    n=max(len(x) for x in cols+[q]); M=[[ (cols[k][r] if r<len(cols[k]) else 0) for k in range(8)]+[q[r] if r<len(q) else 0] for r in range(n)]
    # rank test
    def rank(rows,w):
        rows=[r[:w] for r in rows]; rk=0
        for col in range(w):
            piv=next((i for i in range(rk,len(rows)) if rows[i][col]),None)
            if piv is None: continue
            rows[rk],rows[piv]=rows[piv],rows[rk]; inv=pow(rows[rk][col],p-2,p)
            rows[rk]=[(x*inv)%p for x in rows[rk]]
            for i in range(len(rows)):
                if i!=rk and rows[i][col]:
                    f=rows[i][col]; rows[i]=[(x-f*y)%p for x,y in zip(rows[i],rows[rk])]
            rk+=1
        return rk
    return rank(M,8)==rank(M,9)
import sys
p=int(sys.argv[1]) if len(sys.argv)>1 else 37
J=[g for g in open('aux45_surface.txt').read().strip().replace('^','**').split(',')]
Jc=[compile(g,'J','eval') for g in J]
inv=lambda x:pow(x,p-2,p)
pt=((-inv(3))%p,inv(27),(-inv(729))%p)
print("p=",p," rational point s1=(t-1/9)^3 solvable:",solvable(*pt))
sol=set(); zer=set()
for a in range(p):
    for b in range(p):
        for c in range(1,p):
            if (1+a+b+c)%p==0: continue
            if all(eval(g,{'a':a,'b':b,'c':c})%p==0 for g in Jc): zer.add((a,b,c))
            if solvable(a,b,c): sol.add((a,b,c))
print("full-system solvable points:",sorted(sol))
print("Singular ideal J zeros     :",sorted(zer)," equal:",sol==zer)
