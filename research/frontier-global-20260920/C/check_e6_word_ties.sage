from sage.all import *
import sage.schemes.curves.zariski_vankampen as zvk

orig_bfp = zvk.braid_from_piecewise
records = []

def coord(strand, t):
    t = QQ(t)
    j = next(j for j in range(1, len(strand))
             if QQ(strand[j][0]) >= t)
    while j < len(strand)-1 and QQ(strand[j][0]) == t:
        j += 1
    aa, bb = strand[j-1], strand[j]
    den = QQ(bb[0])-QQ(aa[0])
    def val(k):
        return QQ(aa[k])+(QQ(bb[k])-QQ(aa[k]))*(t-QQ(aa[0]))/den
    return (val(1), val(2))

def inspect(L):
    times = sorted(set(QQ(v[0]) for strand in L for v in strand))
    events = []
    endpoint_real_ties = []
    endpoint_complex_collisions = []
    for t in times:
        vals = [coord(s,t) for s in L]
        for i in range(len(vals)):
            for j in range(i):
                if vals[i][0] == vals[j][0]:
                    endpoint_real_ties.append((t,j,i,vals[i][1]-vals[j][1]))
                if vals[i] == vals[j]:
                    endpoint_complex_collisions.append((t,j,i))
    for ta,tb in zip(times[:-1],times[1:]):
        vals = []
        for s in L:
            aa,bb = coord(s,ta),coord(s,tb)
            vals.append((aa[0],bb[0],aa[1],bb[1]))
        for i in range(len(vals)):
            for j in range(i):
                da,db=vals[i][0]-vals[j][0],vals[i][1]-vals[j][1]
                if da*db < 0:
                    u=da/(da-db)
                    im=(vals[i][2]-vals[j][2])*(1-u)+(vals[i][3]-vals[j][3])*u
                    events.append((u,j,i,im,ta,tb))
    groups={}
    for e in events:
        groups.setdefault(e[0],[]).append(e)
    tied=[g for g in groups.values() if len(g)>1]
    shared=[g for g in tied if any(len({e[1],e[2],f[1],f[2]})<4
                                    for k,e in enumerate(g) for f in g[k+1:])]
    records.append((len(L),len(events),len(endpoint_real_ties),
                    len(endpoint_complex_collisions),len(tied),len(shared),
                    [(e[1],e[2],e[3]) for g in tied for e in g]))
    return orig_bfp(L)

zvk.braid_from_piecewise = inspect
exec(compile(open('research/frontier-global-20260920/C/check_e6_word_certification.sage').read(),
             'research/frontier-global-20260920/C/check_e6_word_certification.sage', 'exec'), globals())
print('tie-audit calls:', len(records))
print('tie-audit summaries:')
for r in records:
    print(r[:6])
    if r[6]: print('  tied details:', r[6])
