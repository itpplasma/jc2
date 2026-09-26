import sys,json
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
R.<x,y> = QQ[]
i=int(sys.argv[1]); j=int(sys.argv[2]); z=x-QQ(1)/3
hs=[z^4,(z-1)^4,z*(z-1)^3,z^2*(z-1)^2,z^3*(z-1),(z-1)^2*(z-4)^2,(z-1)*(z-4)*(z-9)*(z-16)]
f1=y^2-x*(x-i)^2
f2=(y-QQ(2)/7-z^4/5)^2-z*hs[j]^2
res=f1.resultant(f2,y).univariate_polynomial()
assert res.degree()==18 and res.gcd(res.derivative()).degree()==0
G,dic=fundamental_group_arrangement([f1,f2],projective=False)
rels=[[int(v) for v in r.Tietze()] for r in G.relations()]
assert set(dic)=={0,1}
assert all(len(v.Tietze())==1 for k in dic for v in dic[k])
cs=[[abs(int(v.Tietze()[0])) for v in dic[k]] for k in (0,1)]
assert len(set(cs[0]+cs[1]))==G.ngens()
def cyc(w):return {tuple(w[k:]+w[:k]) for k in range(len(w))}
def found(a,b):
 w=[a,b,-a,-b]; targets=cyc(w)|cyc([-v for v in reversed(w)])
 return any(tuple(r) in targets for r in rels)
data=dict(case=[i,j],f1=str(f1),f2=str(f2),components=cs,relators=rels,cross=all(found(a,b) for a in cs[0] for b in cs[1]))
open('case-%s-%s.json'%(i,j),'w').write(json.dumps(data,indent=2))
print('CASE',i,j,'generators',G.ngens(),'cross',data['cross'],flush=True)
