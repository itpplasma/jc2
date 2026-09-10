#!/usr/bin/env python3
"""Exact supporting checks for the JC2 symmetry-lift lane.

No finite set of fixtures proves local finiteness for arbitrary Keller maps.
The universal arguments and source boundaries are in the accompanying papers.
"""
from __future__ import annotations
from collections import Counter
from pathlib import Path
import hashlib
import json
import sympy as s

x, y, u, v, t, z, eps = s.symbols('x y u v t z eps')
COUNTS: Counter[str] = Counter()

def zero(expr: s.Expr, group: str) -> None:
    value = s.cancel(s.expand(expr))
    if value != 0:
        raise AssertionError(f'{group}: {value}')
    COUNTS[group] += 1

def bracket(a: s.Expr, b: s.Expr) -> s.Expr:
    return s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x)

def act(field: tuple[s.Expr,s.Expr], f: s.Expr) -> s.Expr:
    return s.expand(field[0]*s.diff(f,x)+field[1]*s.diff(f,y))

def lift(P: s.Expr,Q: s.Expr,a:s.Expr=s.S.One,b:s.Expr=s.S.One) -> tuple[s.Expr,s.Expr]:
    c=bracket(P,Q)
    return (s.cancel((a*P*s.diff(Q,y)-b*Q*s.diff(P,y))/c),
            s.cancel((-a*P*s.diff(Q,x)+b*Q*s.diff(P,x))/c))

def compose(pair, args, variables=(x,y)):
    sub=dict(zip(variables,args))
    return tuple(s.expand(f.subs(sub, simultaneous=True)) for f in pair)

def phi(field, f, d, normal=lambda a:s.expand(a)):
    result=f
    for k in range(1,d+1):
        result=normal(act(field,result)-k*result)
    return result

def jet(f,d,variables=(x,y)):
    return s.Add(*(c*s.prod(v**p for v,p in zip(variables,alpha))
                   for alpha,c in s.Poly(s.expand(f),*variables).terms() if sum(alpha)<=d))

def homogeneous(f,d,variables=(x,y)):
    return s.expand(jet(f,d,variables)-jet(f,d-1,variables))

def truncated_inverse(P,Q,n):
    H=(P-x,Q-y); G=(x,y)
    for _ in range(n):
        hp,hq=compose(H,G)
        G=(jet(x-hp,n),jet(y-hq,n))
    return G

def canonical_identities():
    # Full rational identity for arbitrary input jets; constant-Jacobian
    # correction is retained rather than assuming it in a sampled map.
    P=s.Function('P')(x,y);Q=s.Function('Q')(x,y)
    a,b=s.symbols('alpha beta'); c=bracket(P,Q)
    field=lift(P,Q,a,b)
    zero(act(field,P)-a*P,'unique_eigenlift')
    zero(act(field,Q)-b*Q,'unique_eigenlift')
    div=s.diff(field[0],x)+s.diff(field[1],y)
    zero(div+act(field,c)/c-a-b,'jacobian_divergence_identity')
    f=s.Function('f')(x,y);g=s.Function('g')(x,y)
    A=s.Function('A')(x,y);B=s.Function('B')(x,y);delta=(A,B)
    zero(act(delta,bracket(f,g))-bracket(act(delta,f),g)-bracket(f,act(delta,g))
         +(s.diff(A,x)+s.diff(B,y))*bracket(f,g),'poisson_divergence_identity')

def polynomial_actions():
    fixtures=[(x+y*y,y+ (x+y*y)**2,(u-(v-u*u)**2,v-u*u),4),
              (x+y**3,y,(u-v**3,v),3)]
    for P,Q,G,d in fixtures:
        zero(bracket(P,Q)-1,'keller')
        for residual in (a-b for a,b in zip(compose((P,Q),G),(u,v))):zero(residual,'inverse_right')
        for residual in (a-b for a,b in zip(compose(G,(P,Q),(u,v)),(x,y))):zero(residual,'inverse_left')
        field=lift(P,Q)
        for f in (x,y):zero(phi(field,f,d),'finite_euler_annihilator')
        for k in range(1,d+1):
            for f,Gi in zip((x,y),G):
                result=f
                denom=s.S.One
                for j in range(1,d+1):
                    if j!=k:
                        result=act(field,result)-j*result; denom*=k-j
                projector=s.expand(result/denom)
                expected=compose((homogeneous(Gi,k,(u,v)),),(P,Q),(u,v))[0]
                zero(projector-expected,'spectral_inverse_components')
                zero(act(field,projector)-k*projector,'spectral_eigenvalue')
        action=compose(G,(t*P,t*Q),(u,v))
        second=tuple(expr.subs(t,z) for expr in action)
        comp=compose(action,second)
        for left,right in zip(comp,(f.subs(t,t*z) for f in action)):
            zero(left-right,'polynomial_group_law')
        equiv=compose((P,Q),action)
        for left,right in zip(equiv,(t*P,t*Q)):zero(left-right,'polynomial_equivariance')
    P=x+y*y;Q=y+P*P
    field=lift(P,Q,s.S.One,s.Integer(2))
    zero(field[0]-(x-3*y*y),'resonant_weight_cancellation')
    zero(field[1]-2*y,'resonant_weight_cancellation')
    zero(s.diff(field[0],x)+s.diff(field[1],y)-3,'nonhamiltonian_lift')

def nilpotent_control():
    normal=lambda f:s.expand(f).coeff(eps,0)+eps*s.expand(f).coeff(eps,1)
    P=x+y*y+2*eps*x*x*y;Q=y+eps*x*x
    zero(normal(bracket(P,Q))-1,'dual_number_keller')
    G=(u-v*v,v-eps*(u-v*v)**2)
    for residual in (a-b for a,b in zip(compose((P,Q),G),(u,v))):zero(normal(residual),'dual_number_inverse_right')
    for residual in (a-b for a,b in zip(compose(G,(P,Q),(u,v)),(x,y))):zero(normal(residual),'dual_number_inverse_left')
    field=(normal(P*s.diff(Q,y)-Q*s.diff(P,y)),normal(-P*s.diff(Q,x)+Q*s.diff(P,x)))
    ux=phi(field,x,3,normal);uy=phi(field,y,3,normal)
    zero(normal(ux),'nilpotent_operator_x')
    zero(normal(uy+6*eps*y**4),'nilpotent_operator_y')
    G3=tuple(jet(f,3,(u,v)) for f in G)
    residual=normal(compose((P,Q),G3)[1]-v)
    r=s.Poly(residual,u,v).coeff_monomial(v**4)
    zero(r-eps,'first_tail_nilpotent')
    zero(normal(s.Poly(uy,x,y).coeff_monomial(y**4)+s.factorial(3)*r),'tail_operator_factor')
    if s.expand(uy).coeff(eps,1)==0:raise AssertionError('nonzero nilpotent lost')
    COUNTS['nonzero_nilpotent_retained']+=1

def radial_not_finite():
    # Constant divergence and a radial linear part do NOT establish local
    # finiteness. This is a vector-field control, not a Keller map.
    field=(x-2*x*x*y,y+2*x*y*y)
    zero(s.diff(field[0],x)+s.diff(field[1],y)-2,'radial_divergence')
    zero(act(field,x*y)-2*x*y,'radial_invariant_weight')
    val=x
    for n in range(1,8):
        val=act(field,val)
        zero(homogeneous(val,2*n+1)-(-2)**n*x**(n+1)*y**n,'radial_degree_growth')
    # The stationary equations imply u=xy=0, then x=y=0.
    gb=s.groebner(field,x,y)
    zero(gb.reduce(x)[1],'radial_unique_zero')
    zero(gb.reduce(y)[1],'radial_unique_zero')

def leading_symbol():
    # Arbitrary leading exponents are covered by the written proof; retain
    # several two-line powers to check its monomial recurrence and sign.
    for a,b,p,q in [(2,1,3,2),(1,3,2,3),(2,3,3,4)]:
        H=x**a*y**b;P=H**p;Q=H**q
        alpha,beta=s.symbols('alpha beta')
        tx=s.expand(alpha*P*s.diff(Q,y)-beta*Q*s.diff(P,y))
        ty=s.expand(-alpha*P*s.diff(Q,x)+beta*Q*s.diff(P,x))
        zero(tx-(alpha*q-beta*p)*H**(p+q-1)*s.diff(H,y),'leading_lift_symbol')
        zero(ty+(alpha*q-beta*p)*H**(p+q-1)*s.diff(H,x),'leading_lift_symbol')
    H=x*x*y;K=H**2
    X=(-s.diff(K,y),s.diff(K,x))
    val=x
    for n in range(1,5):
        val=act(X,val)
        # X_(x^4y^2)^n x has factors -2-2j: none is zero.
        target=(-2)**n*s.factorial(n)*x**(1+3*n)*y**n
        zero(val-target,'two_line_hamiltonian_non_nilpotence')

def first_tail_on_formal_control():
    # This NON-Keller input has constant normalized linear part but variable
    # determinant. Use the true rational inverse frame, truncate consistently.
    # It illustrates the universal first-tail coefficient without assuming JC.
    P=x+y*y;Q=y+y*y+y**3
    n=4;G=truncated_inverse(P,Q,n)
    field=tuple(jet(s.series(a.subs({x:t*x,y:t*y},simultaneous=True),t,0,n+1).removeO().subs(t,1),n)
                for a in lift(P,Q))
    vals=[phi(field,f,3,lambda a:jet(a,n)) for f in (x,y)]
    R=compose((P,Q),tuple(jet(f,3) for f in G))
    for val,rr,target in zip(vals,R,(x,y)):
        zero(homogeneous(val,4)+6*homogeneous(rr-target,4),'formal_first_tail_factor')

def three_shear_degree_controls():
    alpha,beta=s.symbols('alpha beta')
    for aa,bb,cc in [(2,2,2),(2,3,2),(3,2,2)]:
        U=x+y**aa; V=y+U**bb; P=U+V**cc; Q=V
        du=alpha*U+(alpha-cc*beta)*V**cc
        dy=beta*y+(beta-bb*alpha)*U**bb-bb*(alpha-cc*beta)*U**(bb-1)*V**cc
        dx=du-aa*y**(aa-1)*dy
        field=(s.expand(dx),s.expand(dy))
        zero(act(field,P)-alpha*P,'three_shear_eigenlift')
        zero(act(field,Q)-beta*Q,'three_shear_eigenlift')
        zero(s.diff(dx,x)+s.diff(dy,y)-alpha-beta,'three_shear_divergence')
        off=s.Poly(s.expand(dx.subs({alpha:1,beta:1})),x,y).total_degree()
        low=s.Poly(s.expand(dx.subs({alpha:cc,beta:1})),x,y).total_degree()
        zero(s.Integer(off-(aa*bb*(cc+1)-1)),'three_shear_off_resonant_degree')
        zero(s.Integer(low-(aa*(bb+1)-1)),'three_shear_resonant_degree')

def higher_dimension_gate():
    Z=s.symbols('Z'); h=1+x*y
    F=s.Matrix([h**3*Z+y**2*h*(4+3*x*y),
        y+3*x*h*h*Z+3*x*y*y*(4+3*x*y),2*x-3*x*x*y-x**3*Z])
    Jac=F.jacobian((x,y,Z))
    zero(Jac.det()+2,'three_variable_jacobian_control')
    values=[]
    for point in [(0,0,-s.Rational(1,4)),(1,-s.Rational(3,2),s.Rational(13,2))]:
        values.append(F.subs(dict(zip((x,y,Z),point))))
    for residual in values[0]-values[1]:zero(residual,'three_variable_collision_control')
    for residual in Jac*s.Matrix([x,-y,-2*Z])-s.diag(-2,-1,1)*F:
        zero(residual,'three_variable_mixed_weight_equivariance')

if __name__=='__main__':
    canonical_identities();polynomial_actions();nilpotent_control()
    radial_not_finite();leading_symbol();first_tail_on_formal_control()
    three_shear_degree_controls();higher_dimension_gate()
    print(json.dumps({'status':'PASS','sympy_version':s.__version__,
                      'assertions':sum(COUNTS.values()),'groups':dict(COUNTS),
                      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                      'scope':'Exact identities and explicitly scoped fixtures; no universal local-finiteness or JC2 proof.'},indent=2,sort_keys=True))
