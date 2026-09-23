from math import gcd
def gaps(gs):
    S={0}; top=200
    for n in range(1,top):
        if any(n-g in S for g in gs if n>=g): S.add(n)
    return sum(1 for n in range(1,top) if n not in S)
N0={1:23,3:21,5:17,7:15}
surv=[]
for j in range(1,28,2):
    a=28-j; B=17-j; fd=(39-j)/2; gp_=gaps([4,14,a])
    if fd>gp_: print('j=%d a=%d: conductor delta %g > gaps %d -> level impossible'%(j,a,fd,gp_)); continue
    emax=min((N0.get(j,13)+1)//2, int(fd))
    cells=[(e,gcd(e,B) if B else e) for e in range(2,emax+1)]
    s=[e for e,G in cells if G>=3]
    surv+= [(j,e) for e in s]
    print('j=%2d a=%2d B=%3d c_inf=%2d dinf=%g dfin=%g gaps=%d N0=%d emax=%d  G:%s  surv(G>=3 or B=0):%s'%(j,a,B,39-j,(117+j)/2,fd,gp_,N0.get(j,13),emax,[G for e,G in cells],s))
print('SURVIVORS',surv, len(surv))
