import sys, time; sys.path.insert(0, '.')
from oracle import *
name = sys.argv[1]
rels = {'L4': lambda: load_ext(R + 'w10r2-edge-r2-census/pres_L4.g'),
        'L7': lambda: load_ext(R + 'w10r2-edge-r2-census/pres_L7.g'),
        'L5': load_L5}[name]()
t = time.time()
N, pre, raw, tr, C = search(rels, 10, 5, g1idx=int(sys.argv[2]) if len(sys.argv) > 2 else 0)
print(name, 'n=10 e=5 class=%d g1=%s g2_passing_no_g3_rels=%d raw=%d transitive=%d time=%.1fs'
      % (N, C[int(sys.argv[2]) if len(sys.argv) > 2 else 0].tolist(), pre, raw, len(tr), time.time() - t))
