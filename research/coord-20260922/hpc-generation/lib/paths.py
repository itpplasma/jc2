# paths.py -- locate the jc2 checkout (env JC2, else the enclosing repository, else ~/proj/jc2-hpc) and put the
# reviewed R1 code (chain.py, freegrp.py, psl3.py; chambers.py) on sys.path.
import os, sys
_here = os.path.dirname(os.path.abspath(__file__))
_cands = [os.environ.get("JC2", ""), os.path.abspath(os.path.join(_here, "..", "..", "..", "..")),
          os.path.expanduser("~/proj/jc2-hpc")]
W = "research/unblock-round-20260920/torsion/workers-20260921"
for _c in _cands:
    if _c and os.path.isdir(os.path.join(_c, W, "R1-clean-chain")):
        JC2 = _c; break
else:
    raise ImportError("jc2 checkout with R1-clean-chain not found")
R1CC = os.path.join(JC2, W, "R1-clean-chain"); R1SA = os.path.join(JC2, W, "R1-straight-arm")
for _p in (R1CC, R1SA):
    if _p not in sys.path: sys.path.insert(0, _p)
