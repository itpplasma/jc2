#!/usr/bin/env python3
"""Exact controls, not a proof of topology or a universal degree enumeration.

Python >= 3.11; SymPy 1.14.0. All arithmetic is rational. Run with --write
only to regenerate the deterministic certificate beside this file.
Conductor cutoffs are supplied from the proofs in proof.md, never inferred
from matrix stabilization. Deliberately short cutoffs are negative controls.
"""
from __future__ import annotations
import argparse
import json
import math
import platform
from pathlib import Path
from functools import lru_cache
import sympy as S

t, x, y, u, w = S.symbols('t x y u w')
QQ = S.QQ
RESULTS: dict[str, object] = {}
COUNT = 0


def check(name: str, truth: bool) -> None:
    global COUNT
    if not bool(truth):
        raise AssertionError(name)
    COUNT += 1
    print('PASS', name)


def pp(expr, var=t):
    return S.Poly(expr, var, domain=QQ)


def coeffvec(expr, size):
    f = pp(expr)
    return S.Matrix([f.nth(j) for j in range(size)])


def spans(kernel, exprs, size):
    a = S.Matrix.hstack(*kernel)
    b = S.Matrix.hstack(*(coeffvec(e, size) for e in exprs))
    return a.rank() == b.rank() == a.row_join(b).rank()


@lru_cache(None)
def power_coeffs(p_expr, alpha, length):
    """Coefficients of (w^n p(1/w))^alpha via its differential equation."""
    p = pp(p_expr)
    n = p.degree()
    assert p.LC() == 1
    P = [p.nth(n-i) for i in range(n+1)]
    a = [S.Integer(1)]
    for j in range(1, length+1):
        a.append(S.cancel(sum((((alpha+1)*i)-j)*P[i]*a[j-i]
                              for i in range(1, min(n,j)+1))/j))
    return tuple(a)


def inverse_coeff(p, f, exponent):
    """[z^k] f(T(z)), p(T)=z^n, for k!=0, by formal residues."""
    k = int(exponent)
    if k == 0:
        raise ValueError('constant coefficient not needed for separation')
    n = pp(p).degree()
    f = pp(f)
    L = max(0, f.degree()-k)
    a = power_coeffs(S.expand(p), -S.Rational(k,n), L)
    return S.cancel(sum(j*f.nth(j)*a[j-k]/k
                        for j in range(1, f.degree()+1) if j >= k))


def separation(p, q):
    n, s = pp(p).degree(), pp(q).degree()
    assert 2 <= n < s and pp(p).LC() == pp(q).LC() == 1
    # Universal bound is proved via the discriminant-index formula.
    low = (n-1)-(n-2)*s
    bs = {}
    for d in S.divisors(n):
        if d == 1:
            continue
        for k in range(s, low-1, -1):
            if k % d and inverse_coeff(p, q, k) != 0:
                bs[int(d)] = k
                break
        else:
            raise ValueError('primitivity not certified by separation scan')
    rows = []
    for d, b in bs.items():
        for k in range(b, s):
            if k % d:
                rows.append([inverse_coeff(p, t**j, k) if j else 0 for j in range(s)])
    M = S.Matrix(rows) if rows else S.zeros(0,s)
    return bs, M


def series_mul(a, b, c):
    out = [S.Integer(0)]*c
    for i, av in enumerate(a):
        if av:
            for j, bv in enumerate(b[:c-i]):
                if bv:
                    out[i+j] += av*bv
    return out


def infinity_matrix(p, q, c):
    """Literal embedded ring jets; caller must separately certify c."""
    if c < 1:
        raise ValueError('positive cutoff needed')
    n, s = pp(p).degree(), pp(q).degree()
    invq = power_coeffs(S.expand(q), S.Integer(-1), c)
    Z = [S.Integer(0)]*c
    for i in range(s,c):
        Z[i] = invq[i-s]
    X = [S.Integer(0)]*c
    for j, co in enumerate([pp(p).nth(j) for j in range(n+1)]):
        for i in range(max(0,s-j),c):
            X[i] += co*invq[i-(s-j)]
    one = [S.Integer(1)]+[S.Integer(0)]*(c-1)
    cols = []
    xa = one
    for a in range((c-1)//(s-n)+1):
        zab = xa
        for b in range((c-1-a*(s-n))//s+1):
            cols.append(S.Matrix(zab))
            zab = series_mul(zab,Z,c)
        xa = series_mul(xa,X,c)
    A = S.Matrix.hstack(*cols)
    B = S.Matrix(c,s,lambda i,j: invq[i-(s-j)] if i >= s-j else 0)
    null = A.T.nullspace()
    return S.Matrix.hstack(*null).T*B if null else S.zeros(0,s)


def accepted(M, m):
    if not pp(m).is_zero and pp(m).degree() >= M.cols:
        raise ValueError('direction outside this fixed-degree matrix')
    return M*coeffvec(m,M.cols) == S.zeros(M.rows,1)


def map_degree(p,q):
    domain = QQ.frac_field(t)
    return S.gcd(S.Poly(p.subs(t,y)-p,y,domain=domain),
                 S.Poly(q.subs(t,y)-q,y,domain=domain)).degree()


def index_degree(p,q):
    n = pp(p).degree()
    modulus = S.Poly(p-u,t,domain=QQ[u])
    cols = []
    z = S.Poly(1,t,domain=QQ[u])
    qpol = S.Poly(q,t,domain=QQ[u])
    for _ in range(n):
        cols.append(S.Matrix([z.nth(j) for j in range(n)]))
        z = (z*qpol).rem(modulus)
    det = S.factor(S.Matrix.hstack(*cols).det(method='domain-ge'))
    if det == 0:
        return None
    return S.Poly(det,u).degree()


def node_certificate(a,c,exception_factor,expected_nodes):
    H=t**3+a; p=S.expand(H**2); q=S.expand(H**3+c*t**2)
    f=S.cancel((p.subs(t,x)-p.subs(t,y))/(x-y)).expand()
    g=S.cancel((q.subs(t,x)-q.subs(t,y))/(x-y)).expand()
    sub=S.subresultants(f,g,y)
    elim=pp(sub[-1],x).primitive()[1]
    R=elim.exquo(pp(exception_factor,x)).monic()
    lin=S.Poly(sub[-2],y)
    A,B=pp(lin.nth(1),x),pp(lin.nth(0),x)
    common=S.gcd(A,B); A=A.exquo(common); B=B.exquo(common)
    check(f'{a},{c}: residual squarefree', S.gcd(R,R.diff()).degree()==0)
    check(f'{a},{c}: residual degree', R.degree()==2*expected_nodes)
    check(f'{a},{c}: subresultant common factor is unit on residual',
          S.gcd(R,common).degree()==0)
    check(f'{a},{c}: unique residual partner', S.gcd(R,A).degree()==0)
    Y=(-B*S.invert(A,R)).rem(R)
    def ev(f0,z):
        out=pp(0,x)
        for co in pp(f0).all_coeffs():
            out=(out*z+pp(co,x)).rem(R)
        return out
    check(f'{a},{c}: equal p values', (ev(p,Y)-pp(p.subs(t,x),x)).rem(R).is_zero)
    check(f'{a},{c}: equal q values', (ev(q,Y)-pp(q.subs(t,x),x)).rem(R).is_zero)
    check(f'{a},{c}: no diagonal residual pair', S.gcd(R,Y-pp(x,x)).degree()==0)
    jac=(pp(S.diff(p,t).subs(t,x),x)*ev(S.diff(q,t),Y)
         -pp(S.diff(q,t).subs(t,x),x)*ev(S.diff(p,t),Y)).rem(R)
    check(f'{a},{c}: every residual pair transverse', S.gcd(R,jac).degree()==0)
    check(f'{a},{c}: sole singular parameter', pp(S.gcd(S.diff(p,t),S.diff(q,t))).monic()==pp(t))
    return {'p':str(p),'q':str(q),'eliminant':str(elim.as_expr()),
            'exception_factor':str(exception_factor),'residual':str(R.as_expr()),
            'partner_A':str(A.as_expr()),'partner_B':str(B.as_expr()),
            'subresultant_common':str(S.factor(common.as_expr())),
            'residual_nodes':expected_nodes}


def main():
    for a,c in [(S.Integer(1),S.Integer(1)),(S.Rational(1,2),S.Rational(1,4))]:
        H=t**3+a; p=S.expand(H**2); q=S.expand(H**3+c*t**2)
        label='ordinary' if a==1 else 'mixed'
        bs,M=separation(p,q)
        check(label+': exact separation levels',bs=={2:9,3:2,6:9})
        check(label+': complete V_infinity basis',spans(M.nullspace(),[1,t,t**3,t**6],9))
        cusp=S.Matrix([[0,1,0,0,0,0,0,0,0]])
        branch=M.col_join(cusp)
        check(label+': branchwise H allowed',accepted(branch,H))
        check(label+': H not a p-shear',pp(H).degree()<pp(p).degree())
        Winf=infinity_matrix(p,q,30)
        check(label+': certified c=30 protected space',spans(Winf.nullspace(),[1,p],9))
        check(label+': H rejected by literal infinity ring',not accepted(Winf,H))
        check(label+': finite delta via index',index_degree(p,q)==13)
        check(label+': original primitive',map_degree(p,q)==1)
        for lam in [-2,1,3]:
            check(label+f': parameter {lam} primitive',map_degree(p,S.expand(q+lam*H))==1)
        if label=='mixed':
            residue=S.Matrix([[S.Integer(0)**j-S.Integer(-1)**j for j in range(9)]])
            full=branch.col_join(residue)
            check('mixed: residue plus cusp exhausts V to shears',spans(full.nullspace(),[1,p],9))
            check('mixed: H fails common residue',not accepted(full,H))
            check('mixed: 0 and -1 share the actual image',
                  p.subs(t,0)==p.subs(t,-1)==S.Rational(1,4)
                  and q.subs(t,0)==q.subs(t,-1)==S.Rational(1,8))
            fibers=S.gcd(pp(p-p.subs(t,0)),pp(q-q.subs(t,0))).monic()
            check('mixed: exactly the cusp and smooth branch',fibers==pp(t**2*(t+1)))
            check('mixed: smooth branch not cusp tangent',S.diff(p,t).subs(t,-1)!=0)
            # The full mixed conductor is (4 on cusp, 2 on smooth branch).
            # H has opposite residues; the old full-ring adapter cannot apply.
        RESULTS[label+'_spaces']={'separation':bs,'Vinf_dimension':len(M.nullspace()),
                                  'Winf_dimension':len(Winf.nullspace())}
    RESULTS['ordinary_nodes']=node_certificate(S.Integer(1),S.Integer(1),x**2,12)
    RESULTS['mixed_nodes']=node_certificate(S.Rational(1,2),S.Rational(1,4),x**4*(x+1)**2,10)
    p=t**4+t; q=t**6+S.Rational(3,2)*t**3
    full=infinity_matrix(p,q,14); short=infinity_matrix(p,q,7)
    check('deep control: conductor-14 space is shear-only',spans(full.nullspace(),[1,p],6))
    check('mutation: cutoff-7 wrongly admits t^2',accepted(short,t**2) and not accepted(full,t**2))
    bs,M=separation(p,q)
    check('deep control: negative separation detected',bs=={2:-3,4:6})
    check('deep control: separation also shear-only',spans(M.nullspace(),[1,p],6))
    check('mutation: dropping negative Laurent jets enlarges space',
          inverse_coeff(p,t**2,-1)==-S.Rational(1,2))
    check('strictness mutation: finite delta changes',index_degree(p,q)==3 and index_degree(p,q+t**2)==4)
    p=t**4+t;q=t**6+t**5
    pos=infinity_matrix(p,q,6)
    check('original positive calibration retained',accepted(pos,t**2-t+1) and not accepted(pos,t**2))
    p=t**2;q=t**7
    W=infinity_matrix(p,q,24)
    check('not a C[p] module, certified cutoff',accepted(W,p) and not accepted(W,p**2))
    p=t**3;q=t**6+t**4
    check('finite-only mutation becomes nonbirational',map_degree(p,q)==1 and map_degree(p,q-t**4)==3)
    # q(lambda)=p^2+(1+lambda^2)t^4 degenerates at lambda=i: polynomial
    # non-linear reparametrization is not a way around all-parameter primitivity.
    check('nonlinear mutation cancels at lambda=i',S.expand(q+S.I**2*t**4-p**2)==0)
    check('infinity-only mutation fails finite semigroup',4 not in {9*a+10*b for a in range(10) for b in range(10)})
    check('r=1 mutation is a cuspidal target shear',S.expand((t**3+1)**2+t**2-(t**3+1)**2)==t**2)
    # Witness for the explicit conductor-multiplier construction, r=2,l=7:
    H=t**3+1; mult=(H**2-1)**2*H
    check('conductor multiplier remains below q degree',pp(mult).degree()==15<21)
    check('conductor multiplier is not a p-shear',pp(mult).degree()%6!=0)
    from sympy.combinatorics import Permutation, PermutationGroup
    a12=Permutation(0,1,size=3); a23=Permutation(1,2,size=3)
    check('wrong-frame control: aligned repeated local image',PermutationGroup(a12,a12).order()==2)
    check('wrong-frame control: independent rewhiskering changes image',PermutationGroup(a12,a23).order()==6)
    cyc=Permutation(0,1,2)
    check('retention mutation: a transitive cyclic action has no fixed sheet',
          PermutationGroup(cyc).is_transitive() and all(cyc(i)!=i for i in range(3)))
    check('cusp quotient is nonabelian despite cyclic abelianization',
          a12**2==Permutation(size=3) and cyc**3==Permutation(size=3)
          and PermutationGroup(a12,cyc).order()==6 and a12*cyc!=cyc*a12)
    H=t**3+1
    check('c=0 mutation is nonprimitive',map_degree(S.expand(H**2),S.expand(H**3))==3)
    H=t**4+1
    check('noncoprime d,k mutation is nonprimitive',map_degree(S.expand(H**2),S.expand(H**3+t**2))==2)
    check('a=0 mutation loses individual-ring direction in low jets',
          S.series((t**2+t**9),t,0,4).removeO()==t**2
          and S.series(t**6,t,0,4).removeO()==0)
    H=t**3+t+1; p=S.expand(H**2-H);q=S.expand(H**3+t)
    check('general structural calibration: polynomial inverse on (H,q)',S.expand(q-H**3)==t)
    check('general structural calibration: critical A values immersed',
          S.gcd(pp(2*H-1),pp(S.diff(q,t))).degree()==0)
    H=t**2-1;p=S.expand(H**2);q=S.expand(H**3+t*H)
    check('G1 mutation: original pair still primitive',map_degree(p,q)==1)
    check('G1 mutation: persistent same-H collision',H.subs(t,1)==H.subs(t,-1)==q.subs(t,1)==q.subs(t,-1)==0)
    check('G1 mutation: smooth branches with common p-tangent',
          S.diff(p,t).subs(t,1)==S.diff(p,t).subs(t,-1)==0
          and S.diff(q,t).subs(t,1)==S.diff(q,t).subs(t,-1)==2)
    check('G1 mutation: equal residues but incompatible H jets',
          (S.diff(H,t)/S.diff(q,t)).subs(t,1)==1
          and (S.diff(H,t)/S.diff(q,t)).subs(t,-1)==-1)
    H=t**3+4;p=S.expand(H**2);q=S.expand(H**5+512*t**2)
    bs,M=separation(p,q)
    check('L=5 mixed residual: complete infinity-separation space',
          spans(M.nullspace(),[S.Integer(1),H,H**2,H**3,H**4,t],15))
    def two_branch_jet(f):
        f=S.sympify(f)
        return S.Matrix([S.diff(f,t,j).subs(t,0)/math.factorial(j) for j in range(4)]
                        +[f.subs(t,-2),S.diff(f,t).subs(t,-2)])
    A=S.Matrix.hstack(two_branch_jet(1),two_branch_jet(p-16),two_branch_jet(q-1024))
    B=S.Matrix.hstack(*(two_branch_jet(t**j) for j in range(15)))
    I=S.Matrix.hstack(*A.T.nullspace()).T*B
    full=M.col_join(I)
    check('L=5 mixed residual: certified (4,2) conductor algebra',A.rank()==3)
    check('L=5 mixed residual: full separation space is shear-only',
          spans(full.nullspace(),[1,p,p**2],15))
    check('L=5 mutation: one vanishing factor is insufficient',not accepted(I,H*(p-16)))
    check('L=5: squared factor repairs full finite membership',
          A.row_join(two_branch_jet(H*(p-16)**2)).rank()==A.rank())
    rejected=False
    try:
        accepted(I,H*(p-16)**2)
    except ValueError:
        rejected=True
    check('L=5: fixed-degree matrix rejects the degree-s repair',rejected)
    check('L=5 mutation: repair cancels top degree at lambda=-1',
          pp(q-H*(p-16)**2).degree()==9 and pp(H*(p-16)**2).degree()==15)
    RESULTS['L5_mixed']={'H':str(H),'p':str(p),'q':str(q),
                         'conductor_exponents':[4,2],
                         'full_algebra_columns':[[str(A[i,j]) for j in range(A.cols)] for i in range(A.rows)],
                         'Vinf_dimension':len(M.nullspace()),'Vfull_dimension':len(full.nullspace()),
                         'Vfull_basis':[str(S.expand(z)) for z in [1,p,p**2]]}
    out={'python':platform.python_version(),'sympy':S.__version__,
         'assertions':COUNT,'scope':'rational algebra controls only; paper topology needs independent review',
         'data':RESULTS}
    args=argparse.ArgumentParser();args.add_argument('--write',action='store_true');opt=args.parse_args()
    dest=Path(__file__).with_name('certificate.json')
    text=json.dumps(out,indent=2,sort_keys=True)+'\n'
    if opt.write:
        dest.write_text(text)
        print('WROTE',dest.name)
    elif dest.exists():
        expected=json.loads(dest.read_text())
        # Version strings are provenance, not a mathematical certificate field.
        for k in ('assertions','scope','data'):
            if json.loads(json.dumps(out[k], sort_keys=True)) != expected[k]:
                raise AssertionError('certificate mismatch: '+k)
        print('CERTIFICATE MATCH')
    print(json.dumps({k:out[k] for k in ('python','sympy','assertions','scope')},sort_keys=True))

if __name__=='__main__':
    main()
