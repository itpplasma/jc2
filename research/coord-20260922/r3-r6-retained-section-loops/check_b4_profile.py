# (i) B4 model cover 1 (pi1-lattice/covers.txt line 1): node <s1,s3>, cusps <s1,s2>,<s2,s3>.
# Retained set R=Fix(m), m=s1. At the node the tube longitude of branch 1 acts on R as s3
# (Hopf link: longitude = s3 * s1^k, s1 trivial on R). Report local orbits and e_P.
import re, itertools
line=open('/home/ert/proj/jc2/research/coord-20260922/pi1-lattice/covers.txt').readline()
P=[list(map(int,a.split(','))) for a in re.findall(r'\[([^\]]*)\]',line)]
mu=4; s1,s2,s3=[[v-1 for v in p] for p in P[2:5]]
def orbits(gs):
    seen=set(); out=[]
    for i in range(mu):
        if i in seen: continue
        o={i}; st=[i]
        while st:
            j=st.pop()
            for g in gs:
                if g[j] not in o: o.add(g[j]); st.append(g[j])
        seen|=o; out.append(sorted(o))
    return out
R=[i for i in range(mu) if s1[i]==i]; d=len(R)
print('cover1 mu',mu,'R=Fix(m)',R,'d',d)
for name,g in [('node',[s1,s3]),('c12',[s1,s2]),('c23',[s2,s3])]:
    o=orbits(g); n=sum(1 for oo in o if len(oo)==1)
    print(name,'orbits',o,'n',n)
print('longitude(node,branch1)=s3 on R:',{r:s3[r] for r in R},'-> one Gamma-orbit, e_D =',len(orbits([s3])[0]) if s3[R[0]]==R[1] else 1)
m_D=2*(d-0)+(d-1)+(d-1)   # node: both branches all escape (n=0); cusps n=1 each
print('m_D',m_D,'chi(Dtilde)=e-m =',d-m_D,' Keller identity 1-2N(mu-d) =',1-2*1*(mu-d))
# (ii) profile mu=5,d=3,N=2,k=2, n_node=1, (n1,n2)=(2,2): one component of degree 3.
mu,d,N=5,3,2; nn=2*d-mu; n=[2,2]
assert sum(n)==(2-1)*d+1
tp=lambda a,b:tuple(b if i==a else a if i==b else i for i in range(3))
mono=[tp(0,1),tp(0,1),tp(1,2),tp(1,2)]    # node branch loops: 1 X-sheet fixed + 2-cycle escape
comp=lambda p,q:tuple(p[q[i]] for i in range(3))
prod=(0,1,2)
for g in mono: prod=comp(g,prod)
print('profile: n_node',nn,'product of branch monodromies',prod,'(identity => 3 unramified places at infinity)')
punct=4*1+2*(d-2)+3          # 4 node punctures (e=2), cusps d-n_i=1 each, 3 over infinity
chiD=2-punct                 # genus 0 by RH: 2-2g = 2d - 4*(2-1)
print('RH genus0 check 2d-4 =',2*d-4,'; chi(Dtilde) =',chiD,' vs 1-2N(mu-d) =',1-2*N*(mu-d))
