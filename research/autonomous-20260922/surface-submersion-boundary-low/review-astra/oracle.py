"""Exact ambient critical-locus oracle; finite controls, not universal proof."""
import hashlib
from pathlib import Path
import sympy as s
root=Path(__file__).resolve().parents[1]
assert hashlib.sha256((root/'proof.md').read_bytes()).hexdigest()=='8eaefe63d3f523abc9b1b7900dc154dd905addbd8dc7656354df73c430765245'
assert hashlib.sha256((root/'frozen.patch').read_bytes()).hexdigest()=='0dff00f3c39ef92ff1e7afad4b64262f10bc972528c566d9468b7fd210a261c1'
x,v,w=s.symbols('x v w')
G=x*x*w-v*(v-1)
variables=(x,v,w)
def critical(f):
    J=s.Matrix([[s.diff(g,z) for z in variables] for g in (G,f)])
    minors=[J[:,[i,j]].det() for i,j in ((0,1),(0,2),(1,2))]
    return not s.groebner([G]+minors,v,x,w).contains(s.Integer(1))
assert not critical(w)
assert not critical(x+x*x*w)
assert critical(w*w+x) # plane gradient nowhere zero, ramification creates criticality
for name,p,k in [('pole-zero',w**3,0),('repeated', (w-1)**3,0),
                 ('zero-simple',w*w+w,1),('zero-unit',w*w+w+1,1),
                 ('high-m',w*w+w,4),('boundary',w*w,2)]:
    assert critical((1+4*x*x*w)*p+x*w**k),name
print('PASS: ambient Jacobian-minor oracle; 2 positive, 6 negative, branch mutation; frozen hashes verified')
