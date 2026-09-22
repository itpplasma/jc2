# Independent recount of the identity  sum_z Delta_z = d - 1  on the B_4 curve covers
# (x=t^3-3t, y=t^4-2t^2: node <s1,s3>, cusps <s1,s2>, <s2,s3>), versus chi(X)-1.
import re
def orbits(gens,mu):
    seen=[0]*mu; out=[]
    for i in range(mu):
        if seen[i]: continue
        st=[i]; seen[i]=1; o=[i]
        while st:
            j=st.pop()
            for g in gens:
                k=g[j]-1
                if not seen[k]: seen[k]=1; st.append(k); o.append(k)
        out.append(o)
    return out
res=[]
for line in open('/home/ert/proj/jc2/research/coord-20260922/pi1-lattice/covers.txt'):
    m=re.match(r'(\d+) (\d+) (.*) (\w+)$',line.strip())
    cid,mu=int(m.group(1)),int(m.group(2))
    PX,PY,s1,s2,s3=[list(map(int,x.split(','))) for x in re.findall(r'\[([^\]]*)\]',m.group(3))]
    fix=[i for i in range(mu) if s1[i]==i+1]; d=len(fix); M=mu-d
    ncyc=len(orbits([s1],mu))
    loc={'node':[s1,s3],'c12':[s1,s2],'c23':[s2,s3]}
    b={'node':2,'c12':1,'c23':1}
    Delta={}; n={}; nor={}
    for z,g in loc.items():
        o=orbits(g,mu); nor[z]=len(o)
        n[z]=sum(1 for oo in o if len(oo)==1 and all(gg[oo[0]]==oo[0]+1 for gg in g))
        Delta[z]=mu-n[z]-b[z]*M
    chi=mu*1+(-3*ncyc+sum(nor.values()))   # chi(C^2\S)=1, chi(S^reg)=-3
    lhs=sum(Delta.values())
    res.append((cid,mu,d,lhs,chi-1))
    if sum(1 for v in Delta.values() if v<0)==0 and lhs==d-1:
        print('Sigma holds:',cid,mu,'d',d,'Delta',Delta,'chi-1',chi-1)
bad=[r for r in res if (r[3]==r[2]-1)!=(r[4]>=1 and True)]
print('covers',len(res))
print('Sigma-holds count',sum(1 for r in res if r[3]==r[2]-1))
print('edge covers:',[r for r in res if r[0] in (1,2,3)])
