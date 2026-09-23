# Sanity oracle for the crossing convention: small loops around a cusp value give sigma_i^{+-3},
# around a node value sigma_i^{+-2}; and the dragging map of a cusp loop fixes <g_i,g_{i+1}>.
import sys,os; sys.argv=['run_star.py','6','0.02','0.013','1']; os.environ['ETA']='0.1'
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('run_star.py').read())
import numpy as np, cmath, math, star as S
for name,c in [('cusp',cusps[0]),('node',nodes[0])]:
    circ=[c+0.02*cmath.exp(2j*math.pi*th) for th in np.linspace(0,1,400)]
    xi=(p-circ[0]).roots; xf,ev=track_generic(circ,xi)
    print(name, ev, 'perm_back=',[int(np.argmin(abs(xi-z))) for z in xf])
