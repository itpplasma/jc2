# Which w9r2 survivors sit at the edge mu = 2e?  Two independent code paths.
import runpy, io, contextlib, sys
from math import gcd
# Path 1: re-run w9r2's own filter and read its list `fin` (window A<=7, 2<=g<=8, 2<=r<s<60).
src = '../w9r2-r5-hm1-exceptional-fibre-lens/check_lens_match.py'
# exec with the final sys.exit removed, keeping the script's globals
g = {'__name__': 'w9r2'}
code = open(src).read().replace('sys.exit(0 if ok else 1)', 'pass')
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(code, src, 'exec'), g)
fin = g['fin']
edge1 = sorted(z for z in fin if z[7] == 2*z[6])
print("path1: w9r2 survivors", len(fin), "at edge mu=2e:", edge1)
# Path 2: closed form. E2 mu = r s |x|/A, RH |x|(r+s) = eA+1  =>  A(mu-2e) = |x|((r-2)(s-2)-4)+2.
# Edge <=> |x|((r-2)(s-2)-4) = -2.  Enumerate (r,s,|x|) with no window on g, then apply
# A | r or s, e = (|x|(r+s)-1)/A, D = (gA-1)/|x|, B3 gcd(g,e)=1 & g<=e-1, lens e = |x| mod g, Lemma C e<=g+|x|.
edge2 = []
for r in range(2, 200):
    for s in range(r+1, 200):
        if gcd(r, s) != 1: continue
        for ax in range(1, 5):
            if ax*((r-2)*(s-2)-4) != -2: continue
            for A in range(1, 50):
                N = ax*(r+s)-1
                if N % A or (A > 1 and r % A and s % A): continue
                e = N//A; mu = r*s*ax
                if mu % A: continue
                mu //= A
                for gg in range(2, e):          # B3: g <= e-1 (no upper window)
                    if gcd(gg, e) != 1 or (gg*A-1) % ax or (e-ax) % gg or e > gg+ax: continue
                    edge2.append((A, gg, (gg*A-1)//ax, ax, r, s, e, mu))
edge2.sort()
print("path2 (no g window): edge tuples", edge2)
inwin = sorted(z for z in edge2 if z[0] <= 7 and z[1] <= 8 and z[5] < 60)
print("path2 restricted to w9r2 window:", inwin, "agree:", inwin == edge1)
print("(r,s,|x|) solving |x|((r-2)(s-2)-4) = -2:",
      sorted({(z[4], z[5], z[3]) for z in edge2}))
print("non-edge survivors (mu > 2e):", len(fin) - len(edge1))
sys.exit(0 if inwin == edge1 else 1)
