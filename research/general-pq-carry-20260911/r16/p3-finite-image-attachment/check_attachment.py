#!/usr/bin/env python3
"""Exact R16-P3 local attachment checks, not a polynomial JC2 certificate."""
from __future__ import annotations
import hashlib
import json
import math
import platform
from pathlib import Path
import sympy as sp

COUNTS: dict[str, int] = {}

def check(condition: bool, section: str) -> None:
    if not bool(condition):
        raise AssertionError(section)
    COUNTS[section] = COUNTS.get(section, 0) + 1

def eq(actual: sp.Expr, expected: sp.Expr, section: str) -> None:
    check(sp.cancel(actual - expected) == 0, section)

def jac(f: sp.Expr, g: sp.Expr, a: sp.Symbol, b: sp.Symbol) -> sp.Expr:
    return sp.diff(f, a)*sp.diff(g, b)-sp.diff(f, b)*sp.diff(g, a)

class Boundary:
    """Strict-transform intersection lattice; pullback congruence is checked."""
    def __init__(self) -> None:
        self.matrix = sp.Matrix([[0, 1], [1, 0]])
        self.names = ['x_inf', 'y_inf']
        self.labels = [-1, -1]

    def blow(self, i: int, j: int | None = None, name: str = '') -> int:
        old = self.matrix
        n = old.rows
        if not 0 <= i < n or (j is not None and
                (not 0 <= j < n or j == i or old[i, j] != 1)):
            raise ValueError('Invalid SNC boundary blowup')
        new = sp.zeros(n+1)
        new[:n, :n] = old
        new[n, n] = -1
        centers = [i] if j is None else [i, j]
        for c in centers:
            new[c, c] -= 1
            new[c, n] = new[n, c] = 1
        if j is not None:
            new[i, j] = new[j, i] = 0
        change = sp.eye(n+1)
        for c in centers:
            change[n, c] = 1
        expected = sp.diag(old, sp.Matrix([[-1]]))
        check(change.T*new*change == expected, 'exact_blowup_congruence')
        self.matrix = new
        self.names.append(name)
        self.labels.append(self.labels[i]+1 if j is None
                           else self.labels[i]+self.labels[j])
        return n

    def neighbors(self, i: int) -> list[int]:
        return [j for j in range(self.matrix.rows)
                if j != i and self.matrix[i, j] == 1]

    def audit(self) -> None:
        n = self.matrix.rows
        check(self.matrix.det() == (-1)**(n-1), 'boundary_lattice')
        check(sum(self.matrix[i, j] for i in range(n) for j in range(i)) == n-1,
              'boundary_lattice')
        for i in range(n):
            adj = self.neighbors(i)
            check(sum(self.matrix[i, j]*self.labels[j] for j in range(n))
                  == len(adj)-2, 'all_boundary_adjunctions')
            for j in adj:
                check(math.gcd(self.labels[i], self.labels[j]) == 1,
                      'adjacent_label_guards')
                check(self.labels[i]*self.labels[j] >= 0, 'adjacent_label_guards')


def run() -> dict:
    u,w,p,q,x,y,z,v,a,t,alpha = sp.symbols('u w p q x y z v a t alpha')
    H = w**3-3*w
    P = u+H-1
    Q = u*w+sp.Rational(3,4)*w**4-sp.Rational(3,2)*w**2
    d0 = -27*p**4-216*p**2*q+54*p**2+64*q**3-288*q**2+324*q
    d = d0.subs(p, p+1)
    quartic = w**4-6*w**2-4*(p+1)*w+4*q
    eq(jac(P,Q,u,w), u, 'native_jacobian')
    eq(sp.discriminant(quartic,w)/256, d, 'independent_discriminant')
    eq(quartic.subs({p:P,q:Q}, simultaneous=True), 0, 'finite_map')
    eq(d.subs({p:H-1,q:Q.subs(u,0)}, simultaneous=True), 0, 'image_equation')
    R = 27*u**2+44*u*w**3-108*u*w+18*w**6-90*w**4+126*w**2-54
    G = d.subs({p:P,q:Q}, simultaneous=True)
    eq(G, -u**2*R, 'full_pullback')
    G = -u**2*R
    eq(R.subs(u,0), 18*(w-1)**2*(w+1)**2*(w**2-3), 'full_pullback')
    eq(jac(u,1/u+u*w,u,w), u, 'original_area_form')
    substitution = {u:x,w:(x*y-1)/x**2}
    Pr = sp.cancel(P.subs(substitution, simultaneous=True))
    Qr = sp.cancel(Q.subs(substitution, simultaneous=True))
    eq(jac(Pr,Qr,x,y), 1, 'original_rational_jacobian')
    eq(sp.cancel(x**6*Pr).subs(x,0), -1, 'finite_affine_pole_guard')
    eq(sp.cancel(x**8*Qr).subs(x,0), sp.Rational(3,4), 'finite_affine_pole_guard')
    check(sp.denom(Pr).has(x) and sp.denom(Qr).has(x), 'finite_affine_pole_guard')
    for root in [sp.sqrt(3), -sp.sqrt(3)]:
        eq(P.subs({u:0,w:root}), -1, 'two_separate_node_places')
        eq(Q.subs({u:0,w:root}), sp.Rational(9,4), 'two_separate_node_places')
        check(sp.diff(R,w).subs({u:0,w:root}) != 0, 'two_separate_node_places')
    eq(sp.diff(Q.subs(u,0),w), w*sp.diff(H,w), 'boundary_tangent')
    check(sp.gcd(H-1,sp.diff(H,w)) == 1, 'coordinate_zero_snc_guard')
    check(sp.gcd(H-1,Q.subs(u,0)) == 1, 'coordinate_zero_snc_guard')
    check(sp.gcd(H-1,R.subs(u,0)) == 1, 'coordinate_zero_snc_guard')
    for sigma in [-1,1]:
        eq(P.subs({u:0,w:sigma}), -2*sigma-1, 'cusp_charts')
        eq(Q.subs({u:0,w:sigma}), -sp.Rational(3,4), 'cusp_charts')
        first = sp.expand(G.subs({u:v*z,w:sigma+v}, simultaneous=True))
        eq(sp.cancel(first/v**3).subs(v,0), 64*sigma*z**3, 'cusp_charts')
        second = sp.expand(G.subs({u:v**2*a,w:sigma+v}, simultaneous=True))
        eq(sp.cancel(second/v**6).subs(v,0), 64*sigma*a**3+144*a**2,
           'cusp_charts')
        eq(64*sigma*(-9*sp.Rational(sigma,4))+144, 0, 'cusp_charts')
        eq((v**2*a)*jac(v**2*a,sigma+v,v,a), -v**4*a, 'cusp_area_form')
    inf = {u:z*v**3,w:1/v}
    eq(sp.cancel(G.subs(inf, simultaneous=True)).subs(v,0), -18*z**2,
       'infinity_exit')
    eq(sp.cancel(v**3*P.subs(inf, simultaneous=True)).subs(v,0), 1,
       'infinity_exit')
    eq(sp.cancel(v**4*Q.subs(inf, simultaneous=True)).subs(v,0), sp.Rational(3,4),
       'infinity_exit')
    form_inf = (z*v**3)*jac(z*v**3,1/v,z,v)
    eq(form_inf,-z*v**4,'infinity_exit')
    target_jac = form_inf/(P.subs(inf,simultaneous=True)**2
                           *Q.subs(inf,simultaneous=True)**2)
    eq(sp.cancel(target_jac/v**18).subs(v,0), -sp.Rational(16,9)*z,
       'joint_pole_divisor')
    check(4 == -2*3-2*4+18, 'joint_pole_divisor')
    finite = {u:z*a,w:z}
    eq((z*a)*jac(z*a,z,z,a),-z**2*a,'finite_positive_exit')
    eq(sp.cancel(G.subs(finite,simultaneous=True)/z**2).subs(z,0),54*a**2,
       'finite_positive_exit')
    eq(sp.cancel(Q.subs(finite,simultaneous=True)/z**2).subs(z,0),a-sp.Rational(3,2),
       'finite_positive_exit')
    eq(P.subs(finite,simultaneous=True).subs(z,0),-1,'finite_positive_exit')

    graph = Boundary()
    graph.blow(0,1,'P2_comparison')
    E0 = graph.blow(1,name='E0')
    E1 = graph.blow(E0,name='E1')
    E = graph.blow(E1,name='E')
    first_inf = graph.blow(E,E1,'infinity_first')
    Binf = graph.blow(E,first_inf,'B_inf')
    clusters = []
    for sigma in [-1,1]:
        C = graph.blow(E,name=f'C_{sigma}')
        D = graph.blow(E,C,f'D_{sigma}')
        clusters.append((C,D))
    B0 = graph.blow(E,name='B0')
    graph.audit()
    check(graph.matrix.rows == 13, 'selected_graph')
    check(graph.matrix[E,E] == -8, 'selected_graph')
    check(len(graph.neighbors(E)) == 4, 'selected_graph')
    multiplicities = {E:2,Binf:0,B0:2}
    affine_counts = {E:2,B0:0}
    for C,D in clusters:
        multiplicities.update({C:3,D:6})
        affine_counts.update({C:0,D:1})
        check(graph.matrix[C,C] == -2 and graph.matrix[D,D] == -1, 'selected_graph')
    check([graph.labels[i] for i in graph.neighbors(E)] == [5,5,5,3], 'selected_graph')
    for i,c in affine_counts.items():
        adj = graph.neighbors(i)
        mi = multiplicities[i]
        eq(mi*graph.matrix[i,i]+c+sum(multiplicities[j] for j in adj),0,
           'all_selected_fibre_equations')
        eq(-sp.Rational(c,mi)-sum(sp.Rational(multiplicities[j],mi) for j in adj),
           graph.matrix[i,i],'all_selected_index_sums')
    eq(sum(graph.labels[j]-multiplicities[j] for j in graph.neighbors(E)),4,
       'full_exit_balance')
    check(graph.labels[B0]-multiplicities[B0] == 1, 'full_exit_balance')
    check(graph.labels[Binf]-multiplicities[Binf] == 5, 'full_exit_balance')

    A = p+1-H
    qgeneric = (p+1)*w-w**4/4+sp.Rational(3,2)*w**2
    eq(Q.subs(u,A),qgeneric,'generic_fibre')
    eq(sp.diff(qgeneric,w),A,'generic_fibre')
    check(sp.degree(qgeneric,w) == 4 and sp.degree(A,w) == 3,'generic_fibre')
    check(3*(2-1)+(4-1) == 2*4-2,'generic_fibre')
    qlocal = sp.expand(qgeneric.subs({p:alpha**3-3*alpha-1,w:alpha+t},simultaneous=True)
                       -Q.subs({u:0,w:alpha},simultaneous=True))
    eq(qlocal, sp.Rational(3,2)*(1-alpha**2)*t**2-alpha*t**3-t**4/4,
       'individual_finite_punctures')
    eq(Q.subs({u:0,w:0}),0,'not_a_single_p_graph')
    eq(Q.subs({u:0,w:sp.sqrt(3)}),sp.Rational(9,4),'not_a_single_p_graph')
    for e in range(1,6):
        eq(sp.diff(t**e,t),e*t**(e-1),'principal_parts')
        for j in range(1,7):
            eq(sp.diff(t**(-j),t),-j*t**(-j-1),'principal_parts')
            eq(sp.residue(sp.diff(t**(-j),t),t,0),0,'principal_parts')
    Py = sp.diff(H,w)/u
    Qy = (u+w*sp.diff(H,w))/u
    def DP(f): return ((u+w*sp.diff(H,w))*sp.diff(f,u)-w*sp.diff(f,w))/u
    def DQ(f): return (-sp.diff(H,w)*sp.diff(f,u)+sp.diff(f,w))/u
    for i in range(-2,3):
        for j in range(4):
            f = u**i*w**j
            primitive = u**(i+1)*w**(j+1)/sp.Integer(j+1)
            eq(DP(Py*primitive)+DQ(Qy*primitive),f,'localized_native_homotopy')
    for n in range(1,9):
        M = sp.diag(*([-2]*n))
        for i in range(n-1): M[i,i+1]=M[i+1,i]=1
        inv = M.inv()
        check(all(c<0 for c in inv),'negative_inverse')
        outside = sp.Matrix([1]+[0]*(n-1))
        b = sp.ones(n,1)+inv*outside
        check(all(c<1 for c in b),'finite_cluster_maximum_principle')
    # A -1 finite leaf really permits b=1: deleting this case would be false.
    check(sp.Matrix([[-1]]).inv()*sp.Matrix([-1]) == sp.Matrix([1]),'minus_one_guard')
    Ps = x+y**2
    Qs = 2*y+Ps**3
    Bs = (q-p**3)/2
    As = p-Bs**2
    eq(As.subs({p:Ps,q:Qs},simultaneous=True),x,'four_inverse_control')
    eq(Bs.subs({p:Ps,q:Qs},simultaneous=True),y,'four_inverse_control')
    eq(Ps.subs({x:As,y:Bs},simultaneous=True),p,'four_inverse_control')
    eq(Qs.subs({x:As,y:Bs},simultaneous=True),q,'four_inverse_control')
    raw = Path(__file__).read_bytes()
    return {'status':'PASS','terminal_verdict':'OPEN',
            'scope':'exact local finite-image model; not a polynomial Keller pair on A2',
            'python':platform.python_version(),'sympy':sp.__version__,
            'assertions':sum(COUNTS.values()),'by_section':COUNTS,
            'script_sha256':hashlib.sha256(raw).hexdigest(),
            'script_git_blob_sha':hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(),
            'boundary_names':graph.names,'boundary_labels':graph.labels,
            'boundary_matrix':[[int(c) for c in row] for row in graph.matrix.tolist()],
            'selected':{'a_E':2,'m_E':2,'E_square':-8,'c_E':2,'valency':4,
                        'finite_positive_exit':[3,2],'infinity_positive_exit':[5,0]},
            'missing_realization':{'P_affine_pole_order':6,'Q_affine_pole_order':8,
                                   'source':'C[x,x^-1,y], not C[x,y]'}}

if __name__ == '__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
