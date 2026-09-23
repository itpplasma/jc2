import sys, time
R.<x,y,t> = QQ[]
cases_35 = {'L1':[2,0,3,-9/5],'L2':[2,-2,3,1/3],'L3':[2,2,0,-7/4],'L4':[2,2,2,-5/2],
 'L5':[2,2,-2,1/2],'L6':[2,0,0,-3/2],'L7':[2,2,-7,-7],'L8':[2,-1,-1,-2]}
def get_XY(name):
    if name == 'L9':
        return t^3, t^5+t^4
    r = [QQ(v) for v in cases_35[name]]
    P.<s> = QQ[]; q = prod(s-v for v in r); co = q.list()
    assert co[2] == -3
    a = co[3]; b = -co[1]-6*a; c = -co[0]-9
    return t^3-3*t, t^5+a*t^4+b*t^2+c*t

name = sys.argv[1]
proj = sys.argv[2]  # 'x' or 'generic'
X0,Y0 = get_XY(name)
if proj == 'generic':
    # generic rational linear change: X' = X + 3Y, Y' = Y + 2X (fixed seed, not random per class to keep reproducible)
    X0n = X0 + 3*Y0
    Y0n = Y0 + 2*X0
    X0, Y0 = X0n, Y0n
f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
S.<X,Y> = QQ[]; g = S(f.subs(x=X,y=Y))
t0=time.time()
from sage.schemes.curves.zariski_vankampen import fundamental_group
G = fundamental_group(g, simplified=True, puiseux=False)
print("time", time.time()-t0)
print(name, proj, "ngens", G.ngens(), "abinv", G.abelian_invariants())
Gg = G.gap()
try:
    li = Gg.LowIndexSubgroupsFpGroup(6)
    idxs = sorted([int(Gg.Index(x)) for x in li])
    print(name, proj, "low_index_up_to_6:", idxs)
except Exception as e:
    print("lowindex failed", e)
