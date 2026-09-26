#!/usr/bin/env python3
"""Exact author calibrations for variable-leading-onset.md, not a proof audit."""
from __future__ import annotations
from math import gcd
from pathlib import Path
import hashlib
import platform
import sympy as s

x, v, a, z, c = s.symbols('x v a z c')


def zero(e: s.Expr, label: str) -> None:
    q = s.cancel(e)
    if q != 0:
        raise AssertionError(f'{label}: {s.factor(q)}')


def bracket(f: s.Expr, g: s.Expr) -> s.Expr:
    return s.cancel(x**2*(s.diff(f,x)*s.diff(g,v)-s.diff(f,v)*s.diff(g,x)))


def cleared_families() -> None:
    p=v*(v-a)
    for M,r,D in [(1,0,1),(1,1,4),(2,0,7),(2,1,5),(3,1,8)]:
        N=2*M+r
        # Include one root at the maximal permitted multiplicity and simple
        # roots of an arbitrarily higher-degree independent factor.
        L=(x-2)**N*(x**D+1)
        assert L.subs(x,0)!=0
        for _,multiplicity in s.factor_list(L,x)[1]:
            assert multiplicity<=N
        top=L if r==0 else L*v+x+x**5
        low=[(x**(j+2)+j+1)+(x**(2*j+1)+3)*v for j in range(M)]
        H=s.Poly(top*p**M+sum(x**(2*(M-j))*low[j]*p**j for j in range(M)),v)
        assert H.degree()==N
        zero(H.LC()-L,'literal leading coefficient')
        zero(H.as_expr().subs(x,0)-top.subs(x,0)*p**M,'full zero polynomial')
        # Work over Q(a) so the two retained roots stay distinct.
        fac=s.factor_list(H.as_expr().subs(x,0),v,extension=None)[1]
        assert max(power for _,power in fac)<=2*M
        assert 2*M-s.degree(L,x)<=N
        # Both source chart pullbacks remain polynomial; no normalization
        # by L is used to obtain the regular element.
        u=s.symbols('u')
        for vv,ww in [(x*x*u,x*x*u*u-a*u),(a+x*x*u,x*x*u*u+a*u)]:
            FF=top.subs(v,vv)*ww**M+sum(low[j].subs(v,vv)*ww**j for j in range(M))
            s.Poly(FF,x,u)
            zero(x*x*ww-vv*(vv-a),'actual chart relation')


def independent_kummer_orders() -> None:
    # For H=L(x)v^N and generic value, normalize via v^N=T*x^m/L.
    # These orders follow directly from tame Kummer ramification, not
    # by substituting into the onset bounds being calibrated.
    for N in range(1,13):
        m=N
        for r in range(1,2*N+1):
            g=gcd(N,r); e=N//g
            vz=-r//g
            derivative_order=e*r+(N-1)*vz
            eta_order=e-1-derivative_order
            assert eta_order==(N-r)//g-1
            if r<N: assert eta_order>=0
            if r==N: assert eta_order==-1
            if r>N: assert eta_order<=-2
        for D in range(0,2*N+2):
            g=gcd(N,m-D)
            e=N//g
            vz=-(m-D)//g
            hz=-e*D+(N-1)*vz
            eta=-e*(m-2)-e-1-hz
            assert eta==(N-m+D)//g-1
            assert eta>=-1


def explicit_controls() -> None:
    f=(x-1)**2*v/x**2
    g=1/(x-1)
    zero(bracket(f,g)-1,'high-multiplicity rational mate')
    for N in (1,2,3,5):
        F=f**N; G=g/(N*f**(N-1))
        zero(bracket(F,G)-1,'all-N mutation')
        assert 2*N>N
        # Equality case: exact generic component, and residues at both poles.
        H=(x-1)**N*v**N
        vv=c*x/(x-1)
        zero(H.subs(v,vv)-c**N*x**N,'equality generic component')
        eta=x**(N-2)/s.diff(H,v).subs(v,vv)
        zero(eta-1/(N*c**(N-1)*x*(x-1)),'exact equality time form')
        zero(s.residue(eta,x,0)+1/(N*c**(N-1)),'zero residue')
        zero(s.residue(eta,x,1)-1/(N*c**(N-1)),'finite leading residue')
    zero(bracket(v*(v-a),1/(x*(2*v-a)))-1,'distinguished-root guard')
    zero(bracket(x,v/x**2)-1,'regular versus rational control')
    assert s.cancel(bracket(f,-g)-1)!=0


def main() -> None:
    cleared_families()
    independent_kummer_orders()
    explicit_controls()
    print('PASS: nonconstant cleared coefficients, both source charts, Kummer orders,')
    print('      equality residues, high-multiplicity mates, distinguished-root and sign controls')
    print('Finite examples calibrate the proof; they are not a universal search.')
    print(f'Python {platform.python_version()}; SymPy {s.__version__}')
    print('sha256='+hashlib.sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=='__main__':
    main()
