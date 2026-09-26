# Stage 2: braid_in_segment (Sage/sirocco, certified continuation) for segments [i0,i1).
# Needs the number field rebuilt identically (same root) for unpickling.
import sys, time, os
t0=time.time()
name=sys.argv[1]; ri=int(sys.argv[2]); i0=int(sys.argv[3]); i1=int(sys.argv[4]); coeffs=[QQ(c) for c in sys.argv[5:]]
A.<z> = QQ[]; mp=A(coeffs); r0=mp.roots(ComplexField(200))[ri][0]
K.<a> = NumberField(mp, embedding=r0)
from sage.schemes.curves.zariski_vankampen import braid_in_segment
glist, segs, geombasis, segkeys, d = load("st1_%s.sobj"%name)
for i in range(i0, min(i1,len(segs))):
    fn="seg_%s_%d.sobj"%(name,i)
    if os.path.exists(fn): continue
    ok=False
    while not ok:
        try:
            res=list(braid_in_segment([(glist, segs[i][0], segs[i][1])])); ok=True
        except ChildProcessError: pass
    save(res[0][1], fn)
    print("seg",i,res[0][1]," t=%.1f"%(time.time()-t0), flush=True)
