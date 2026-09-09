#!/usr/bin/env python3
"""Exact controls for the universal diagonal-defect attempt, not a JC2 proof.

Python 3 / SymPy. Uses no project imports or external proof code.
"""
from __future__ import annotations
import hashlib
import json
from collections import Counter
from pathlib import Path
import sympy as s


def main() -> None:
    groups: Counter[str] = Counter()
    eps = s.Symbol('eps')
    def reduce_nil(expr: s.Expr, order: int = 2) -> s.Expr:
        expr = s.expand(expr)
        return s.expand(sum(c*eps**k[0] for k,c in s.Poly(expr,eps).terms() if k[0]<order))
    def zero(expr: s.Expr, group: str, order: int | None = None) -> None:
        rem = reduce_nil(expr,order) if order is not None else s.cancel(s.expand(expr))
        if rem != 0:
            raise AssertionError(f'{group}: {rem}')
        groups[group]+=1
    def matrix_zero(mat: s.MatrixBase, group: str, order: int | None = None) -> None:
        for entry in mat:
            zero(entry,group,order)
    def divided(polys, x, z):
        n=len(x); mat=s.zeros(len(polys),n)
        for i,f in enumerate(polys):
            for j in range(n):
                left=f.subs(dict(zip(x[:j],z[:j])),simultaneous=True)
                right=f.subs(dict(zip(x[:j+1],z[:j+1])),simultaneous=True)
                mat[i,j]=s.cancel((left-right)/(x[j]-z[j])).expand()
                if not mat[i,j].is_polynomial(*x,*z):
                    raise AssertionError('Divided difference not polynomial')
        return mat
    def subvec(vec, old, new):
        return vec.subs(dict(zip(old,new)),simultaneous=True)

    x,y,u,v,r,w,t = s.symbols('x y u v r w t')
    X=s.Matrix([x,y]); Z=s.Matrix([u,v]); Y=s.Matrix([r,w]); diff=X-Z
    # Nilpotent specialization from the existing exponent-obstruction paper.
    F=s.Matrix([x+y**2+2*eps*x**2*y,y+eps*x**2])
    G=s.Matrix([r-w**2,w-eps*(r-w**2)**2])
    G3=s.Matrix([r-w**2,w-eps*r**2+2*eps*r*w**2])
    zero(F.jacobian(X).det()-1,'nilpotent_keller',2)
    matrix_zero(subvec(F,X,G)-Y,'inverse_right',2)
    matrix_zero(subvec(G,Y,F)-X,'inverse_left',2)
    E=(subvec(F,X,G3)-Y).applyfunc(lambda e:reduce_nil(e,2))
    matrix_zero(E-s.Matrix([2*eps*w**5,eps*w**4]),'cutoff_obstruction',2)
    H=Y+E; K=Y-E
    matrix_zero(subvec(H,Y,K)-Y,'nilpotent_neumann_right',2)
    matrix_zero(subvec(K,Y,H)-Y,'nilpotent_neumann_left',2)
    matrix_zero(subvec(G3,Y,K)-G,'nilpotent_lift_exact',2)

    B=divided(F,X,Z).applyfunc(lambda e:reduce_nil(e,2))
    D=F-subvec(F,X,Z)
    bez=reduce_nil(B.det(),2)
    matrix_zero(B*diff-D,'divided_difference',2)
    matrix_zero(subvec(B,list(Z),list(X))-F.jacobian(X),'diagonal_jacobian',2)
    q=divided([bez],X,Z).applyfunc(lambda e:reduce_nil(e,2))
    # Here bez depends on both X and Z; divided() substitutes only X.
    zero(bez-1-(q*diff)[0],'diagonal_ideal',2)
    zero(bez*(bez-1)-(q*B.adjugate()*D)[0],'idempotent_certificate',2)
    BG=divided(G,Y,s.Matrix(s.symbols('R W')))
    C=BG.subs(dict(zip([r,w,*s.symbols('R W')],[*F,*subvec(F,X,Z)])),simultaneous=True)
    C=C.applyfunc(lambda e:reduce_nil(e,2))
    matrix_zero(C*D-diff,'inverse_divided_difference',2)
    zero(bez-(q*C*D)[0]-1,'unit_ideal_certificate',2)
    # Stabilization preserves exactly the diagonal determinant.
    M=s.diag(B,s.eye(2))
    zero(M.det()-bez,'stabilization',2)

    # Genuine three-variable Keller collision; normalized by the linear part.
    z=s.Symbol('z'); xx=s.Matrix([x,y,z]); h=1+x*y
    raw=s.Matrix([h**3*z+y**2*h*(4+3*x*y),
                  y+3*x*h**2*z+3*x*y**2*(4+3*x*y),
                  2*x-3*x**2*y-x**3*z])
    phi=s.Matrix([raw[2]/2,raw[1],raw[0]])
    J=phi.jacobian(xx)
    zero(J.det()-1,'rank_three_keller')
    matrix_zero(J.subs({x:0,y:0,z:0})-s.eye(3),'normalized_linear_part')
    A=s.Matrix([1,-s.Rational(3,2),s.Rational(13,2)])
    AA=s.Matrix([-1,s.Rational(3,2),s.Rational(13,2)])
    value=s.Matrix([0,0,-s.Rational(1,4)])
    matrix_zero(subvec(phi,xx,A)-value,'rank_three_collision')
    matrix_zero(subvec(phi,xx,AA)-value,'rank_three_collision')
    zz=s.Matrix(s.symbols('u0 u1 u2'))
    B3=divided(phi,xx,zz)
    Bpoint=subvec(subvec(B3,xx,A),zz,AA)
    matrix_zero(Bpoint*(A-AA),'collision_matrix_kernel')
    zero(Bpoint.det(),'nonzero_collision_algebra_point')

    # Exact homotopy F_t(X)=t^-1 F(tX), not amplitude scaling.
    phit=(subvec(phi,xx,t*xx)/t).applyfunc(s.expand)
    matrix_zero(phit.subs(t,0)-xx,'homotopy_identity_fiber')
    matrix_zero(phit.jacobian(xx)-subvec(J,xx,t*xx),'homotopy_jacobian_chain')
    matrix_zero(subvec(phit,xx,A/t)-value/t,'laurent_collision_section')
    matrix_zero(subvec(phit,xx,AA/t)-value/t,'laurent_collision_section')
    # Compare divided-difference matrices at the Laurent collision section,
    # avoiding a claim to have expanded a six-variable determinant.
    B3t=divided(phit,xx,zz)
    Btpoint=subvec(subvec(B3t,xx,A/t),zz,AA/t)
    matrix_zero(Btpoint-Bpoint,'homotopy_divided_difference_scaling')
    zero(Btpoint.det(),'laurent_defect_nonempty')

    # Exact Liouville-preserving polynomial cotangent lift is also noninjective.
    p=s.Matrix(s.symbols('p0 p1 p2'))
    adj=J.adjugate()
    matrix_zero(J*adj-s.eye(3),'cotangent_polynomial_inverse_matrix')
    eta=adj.T*p
    matrix_zero(J.T*eta-p,'cotangent_liouville_identity')
    matrix_zero(eta.subs(dict(zip(p,[0,0,0]))),'zero_momentum_collision')

    # A nonzero finitely presented algebra may vanish modulo every t^N.
    a=s.Symbol('a')
    for n in range(1,5):
        quotient=sum((t*a)**j for j in range(n))
        zero((t*a-1)*quotient-((t*a)**n-1),'finite_presentation_not_nakayama')
    out={
        'status':'PASS','assertions':sum(groups.values()),'groups':dict(sorted(groups.items())),
        'sympy':s.__version__,
        'nilpotent_example':{'input_degree':3,'inverse_degree':4,'cutoff_residual_second':str(E[1]),
                             'bezoutian':str(bez)},
        'control_collision_matrix':[[str(e) for e in row] for row in Bpoint.tolist()],
        'scope':'Exact finite controls only. No universal unit certificate, JC2 proof, independent review, or formal verification.',
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__=='__main__':
    main()
