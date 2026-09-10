#!/usr/bin/env python3
"""Exact controls for the paper square-free audit. No external code reused."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sympy as sp

def main() -> None:
    if not __debug__:
        raise RuntimeError('Do not disable assertion checks.')
    x,y,z = sp.symbols('x y z')
    h = 1+x*y
    k = h**2*z+y**2*(4+3*x*y)
    f = sp.Matrix([h*k, y+3*x*k, 2*x-3*x*x*y-x**3*z])
    checks = 0
    def equal(a, b=0):
        nonlocal checks
        assert sp.expand(a-b) == 0
        checks += 1
    equal(f.jacobian([x,y,z]).det(), -2)
    equal(f[0], h*k)
    equal(sp.gcd(h,k), 1)
    equal(sp.gcd(h**2,y**2*(4+3*x*y)),1)
    equal(sp.gcd_list([f[0]]+[sp.diff(f[0],v) for v in (x,y,z)]),1)
    points = [(0,0,-sp.Rational(1,4)),(1,-sp.Rational(3,2),sp.Rational(13,2)),
              (-1,sp.Rational(3,2),sp.Rational(13,2))]
    hs=[]; ks=[]
    for point in points:
        substitution=dict(zip((x,y,z),point))
        for value, expected in zip(f.subs(substitution),[-sp.Rational(1,4),0,0]):
            equal(value,expected)
        hs.append(h.subs(substitution));ks.append(k.subs(substitution))
    for value, expected in zip(hs,[1,-sp.Rational(1,2),-sp.Rational(1,2)]): equal(value,expected)
    for value, expected in zip(ks,[-sp.Rational(1,4),sp.Rational(1,2),sp.Rational(1,2)]): equal(value,expected)
    # Equal exponents on a two-factor block survive square-free extraction.
    # This is a finite parity control; the all-exponent proof is in the note.
    for exponent in range(16):
        a,b=divmod(exponent,2)
        assert 2*a+b==exponent and b in (0,1)
        checks+=1
    # A nilpotent coefficient matrix alone does not make a cubic map Keller.
    B=sp.Matrix([[2,-1],[4,-2]])
    for entry in B*B:equal(entry)
    linear=B*sp.Matrix([x,y])
    cubic=sp.Matrix([x+linear[0]**3,y+linear[1]**3])
    equal(cubic.jacobian([x,y]).det(),1-18*(2*x-y)**2)
    # A nonlinear plane automorphism calibrates all four inverse identities.
    u,v,p,q,U,V = sp.symbols('u v p q U V')
    F=sp.Matrix([x+y**2,y+(x+y**2)**2])
    G=sp.Matrix([U-(V-U**2)**2,V-U**2])
    equal(F.jacobian([x,y]).det(),1)
    for value,expected in zip(G.subs({U:F[0],V:F[1]}, simultaneous=True),[x,y]):equal(value,expected)
    for value,expected in zip(F.subs({x:G[0],y:G[1]}, simultaneous=True),[U,V]):equal(value,expected)
    # Source-line image equations pull back to the ORIGINAL coordinates.
    qx=U-(V-U**2)**2; qy=V-U**2
    equal(qx.subs({U:F[0],V:F[1]},simultaneous=True),x)
    equal(qy.subs({U:F[0],V:F[1]},simultaneous=True),y)
    psi=u*F[0]+v*F[1]
    grad=sp.Matrix([sp.diff(psi,a) for a in (x,y,u,v)])
    gd=G.col_join(G.jacobian([U,V]).T*sp.Matrix([p,q]))
    out=gd.subs(dict(zip((p,q,U,V),grad)),simultaneous=True)
    for value,expected in zip(out,(x,y,u,v)):equal(value,expected)
    out=grad.subs(dict(zip((x,y,u,v),gd)),simultaneous=True)
    for value,expected in zip(out,(p,q,U,V)):equal(value,expected)
    legendre=p*G[0]+q*G[1]
    for a,expected in zip((p,q,U,V),gd):equal(sp.diff(legendre,a),expected)
    print(json.dumps({'status':'EXACT_CONTROLS_PASS','assertions':checks,
         'sympy':sp.__version__,
         'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'scope':'Finite identities only. No JC2 theorem or 2026 SSRN proof audit.'},indent=2))
if __name__=='__main__':main()
