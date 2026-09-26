from math import gcd
n=0; kpos=0; kpos_missing=0
import itertools
def continuant(seq):
    Dm1,D0=0,1
    for a in seq:
        Dm1,D0=D0,a*D0-Dm1
    return D0
chain_lib={}
for L in range(1,5):
    for chain in itertools.product(range(1,13),repeat=L):
        full=continuant(chain); tail=continuant(chain[1:]) if L>1 else 1
        if full>0 and tail>0:
            chain_lib.setdefault((full,tail),chain)
miss_kpos=[]
for r in range(1,9):
    for s in range(r+1,13):
        if gcd(r,s)!=1: continue
        for e in range(1,25):
            for b in range(-6,7):
                n+=1
                k=e*b+r+s-1
                g=gcd(e,k)
                o=e//g; kg=k//g
                if k>0:
                    kpos+=1
                    if (o,kg) not in chain_lib:
                        kpos_missing+=1
                        if len(miss_kpos)<10:
                            miss_kpos.append((r,s,e,b,k,o,kg))
print('total',n,'k>0',kpos,'k>0 & missing from chain lib(len<=4,ent<=12)',kpos_missing)
for m in miss_kpos: print(m)
