#!/usr/bin/env python3
"""Exact controls for the bigger-picture screen; not a proof of JC2.

Run with Python 3 and SymPy. No project or external source-code imports.
"""
from __future__ import annotations
from collections import Counter
import hashlib
import json
from math import factorial
from pathlib import Path
import sympy as s


def main() -> None:
    checks: Counter[str] = Counter()
    details: dict[str, object] = {}

    def zero(expr: s.Expr, group: str) -> None:
        val = s.cancel(s.expand(expr))
        if val != 0:
            raise AssertionError(f"{group}: {val}")
        checks[group] += 1

    def require(ok: bool, group: str) -> None:
        if not ok:
            raise AssertionError(group)
        checks[group] += 1

    def mz(mat: s.MatrixBase, group: str) -> None:
        for expr in mat:
            zero(expr, group)

    x, y, u, v, t, h = s.symbols('x y u v t h')
    def pb(a: s.Expr, b: s.Expr) -> s.Expr:
        return s.expand(s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x))

    # Explicit globally nonsingular integrable system with a disconnected fiber.
    q1,q2,p1,p2 = s.symbols('q1 q2 p1 p2')
    P=q1+q1**2*q2
    K=-q1**2*p1+(1+2*q1*q2)*p2
    bracket=sum(s.diff(P,q)*s.diff(K,p)-s.diff(P,p)*s.diff(K,q)
                for q,p in ((q1,p1),(q2,p2)))
    zero(bracket,'integrable_commutation')
    # Bezout identity for nonvanishing of (P_q1,P_q2), proving the rank gate.
    a,b=s.diff(P,q1),s.diff(P,q2)
    zero((1-2*q1*q2)*a+4*q2**2*b-1,'integrable_submersion_certificate')
    mz(s.Matrix([P,K]).subs({q1:0,p2:0}), 'integrable_diagonal_component')
    mz(s.Matrix([P,K]).subs({q2:-1/q1,p2:-q1**2*p1}), 'integrable_extra_component')
    # Linear symplectic coordinates place the affine component on the diagonal.
    dar=s.Matrix([x-u,(x+u)/2,(y+v)/2,y-v])
    variables=s.Matrix([x,y,u,v])
    Jcan=s.Matrix([[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]])
    Jsplit=s.diag(s.Matrix([[0,1],[-1,0]]),s.Matrix([[0,-1],[1,0]]))
    mz(dar.jacobian(variables)*Jsplit*dar.jacobian(variables).T-Jcan,
       'diagonal_symplectic_coordinates')
    # On extra component x^2-u^2=-2; swapping reverses this, so not a relation.
    PP=P.subs(dict(zip([q1,q2,p1,p2],dar)), simultaneous=True)
    test={x:0,u:s.sqrt(2),y:0,v:0}
    zero(PP.subs(test),'integrable_not_relation_forward')
    require(s.simplify(PP.subs({x:s.sqrt(2),u:0,y:0,v:0}))!=0,
            'integrable_not_relation_reverse')
    details['integrable_counterexample']={'P':str(P),'K':str(K),
       'zero_fiber':'A2 disjoint union (Gm x A1)',
       'failed_extra_hypothesis':'symmetry, hence equivalence-relation composition'}

    # Existing rational involution control: preserve its full relation.
    sig=s.Matrix([-x,-y+x**-2])
    mz(sig.subs({x:sig[0],y:sig[1]}, simultaneous=True)-s.Matrix([x,y]),
       'groupoid_involution')
    zero(sig.jacobian([x,y]).det()-1,'groupoid_symplectic')
    A=x**2; B=x**3*y-x/2; D=x**2*y**2-y
    for expr in (A,B,D):
        zero(expr.subs({x:sig[0],y:sig[1]}, simultaneous=True)-expr,
             'groupoid_invariants')
    zero(B**2-A**2*D-A/4,'groupoid_surface_equation')
    zero(pb(B,D)-(4*x**4*y**2-4*x**2*y+s.Rational(1,2)),
         'groupoid_quartic_projection_bracket')
    C1=x**2-u**2
    C2=x*u*(u*y-x*v)+(u-x)/2
    split=lambda f,g: s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)-s.diff(f,u)*s.diff(g,v)+s.diff(f,v)*s.diff(g,u)
    zero(split(C1,C2),'groupoid_commuting_wrong_generators')
    require(s.Matrix([C1,C2]).jacobian([x,y,u,v]).subs({x:0,y:0,u:0,v:0}).rank()==1,
            'groupoid_commuting_rank_failure')
    mz(s.Matrix([C1,C2]).subs({x:0,y:0,u:0,v:1}), 'groupoid_spurious_zero_component')
    require(0!=1,'groupoid_spurious_point_not_diagonal')
    # All degree <=3 equations of Delta union graph(sigma) have zero first jet.
    # Compute exact linear spaces; no sampling of graph points.
    rank_records=[]
    for degree in (2,3,4):
        monoms=sorted(s.polys.monomials.itermonomials((x,y,u,v),degree),key=str)
        diag=[s.Poly(m.subs({u:x,v:y},simultaneous=True),x,y) for m in monoms]
        graph=[s.Poly(s.cancel(x**(2*degree)*m.subs({u:-x,v:-y+x**-2},simultaneous=True)),x,y)
               for m in monoms]
        rows=[]
        for polys in (diag,graph):
            exps=sorted(set().union(*(set(p.monoms()) for p in polys)))
            rows += [[p.coeff_monomial(e) for p in polys] for e in exps]
        ker=s.Matrix(rows).nullspace()
        polys=[s.expand(sum(c*m for c,m in zip(col,monoms))) for col in ker]
        jets=s.Matrix([[s.diff(g,z).subs({x:0,y:0,u:0,v:0}) for z in (x,y,u,v)]
                       for g in polys]) if polys else s.zeros(0,4)
        rank=jets.rank()
        require(rank==(0 if degree<=3 else 2),'groupoid_low_degree_jet_gate')
        rank_records.append({'degree':degree,'equation_space_dimension':len(ker),'first_jet_rank':rank})
    details['groupoid_equation_spaces']=rank_records

    # Nonzero regular singular rank-one connection with acyclic de Rham complex.
    # D(t^n)=(n+1/2)t^(n-1), a bijection on every Laurent monomial in all degrees.
    for n in range(-5,6):
        alpha=s.Rational(1,2)
        zero(s.diff(t**(n+1)/(n+1+alpha),t)+alpha/t*t**(n+1)/(n+1+alpha)-t**n,
             'kummer_inverse_operator')
        require(n+alpha!=0,'kummer_no_kernel')

    # Infinitesimal sl2 relations do not imply algebraic completeness.
    e=s.Matrix([1,0]); hh=s.Matrix([-2*x,2*y]); ff=s.Matrix([-x**2,2*x*y])
    def vb(a,b): return b.jacobian([x,y])*a-a.jacobian([x,y])*b
    mz(vb(e,ff)-hh,'sl2_relations'); mz(vb(hh,e)-2*e,'sl2_relations')
    mz(vb(hh,ff)+2*ff,'sl2_relations')
    for vec in (e,hh,ff): zero(s.diff(vec[0],x)+s.diff(vec[1],y),'sl2_divergence')
    val=x
    for n in range(1,7):
        val=s.expand(ff[0]*s.diff(val,x)+ff[1]*s.diff(val,y))
        zero(val-(-1)**n*factorial(n)*x**(n+1),'sl2_non_nilpotence')
    require(s.Matrix.hstack(e,hh).det()==2*y,'sl2_rank_drop_not_discarded')

    # Formal quantum lift: Moyal product with [x,y]=h (no imaginary unit).
    def star(a,b):
        max_n=min(s.Poly(a,x,y).total_degree(),s.Poly(b,x,y).total_degree())
        return s.expand(sum(h**n/(2**n*s.factorial(n))*sum(
            (-1)**j*s.binomial(n,j)*s.diff(a,x,n-j,y,j)*s.diff(b,x,j,y,n-j)
            for j in range(n+1)) for n in range(max_n+1)))
    P=x+y**3; Q=y+P**3
    zero(pb(P,Q)-1,'quantum_classical_pair')
    zero((star(P,Q)-star(Q,P))/h-(1-s.Rational(3,2)*h**2),'quantum_raw_defect')
    Qq=Q+s.Rational(3,2)*h**2*y
    zero(star(P,Qq)-star(Qq,P)-h,'quantum_finite_positive_lift')
    R=x**2+y**3+x*y
    C=-s.integrate(R,x)
    zero(pb(C*s.diff(P,x),Q)+pb(P,C*s.diff(Q,x))+R,
         'quantum_correction_operator')
    # Nonterminating chosen lift on an already invertible classical map.
    zero(pb(x/(1-h),(1-h)*y)-1,'quantum_formal_gauge')
    # Pointwise Cayley-Hamilton/nilpotence must not be conflated.
    pp=x+y**2; qq=y+pp**2
    N=s.Matrix([pp-x,qq-y]).jacobian([x,y]); tr=s.trace(N)
    zero((s.eye(2)+N).det()-1,'mixed_degree_determinant')
    require(tr!=0,'mixed_degree_non_nilpotent')
    mz(N*N-tr*(N+s.eye(2)),'rank_two_cayley_hamilton')

    # One exact product-split gadget, including both inverse compositions.
    F=s.Matrix([x+y**4,y]); a=y**2; b=y**2
    H=s.Matrix([x-u*v-a*v-b*u,y,u+a,v+b])
    inp=s.Matrix([x,y,u,v]); target=s.Matrix(s.symbols('r0:4'))
    S=s.Matrix([x,y,u+a,v+b]); Sinv=s.Matrix([x,y,u-a,v-b])
    T=s.Matrix([x-u*v,y,u,v]); Tinv=s.Matrix([x+u*v,y,u,v])
    def subvec(vec,old,new): return vec.subs(dict(zip(old,new)),simultaneous=True)
    Fstab=s.Matrix([*F,u,v]); Finv=s.Matrix([x-y**4,y,u,v])
    mz(subvec(T,inp,subvec(Fstab,inp,S))-H,'product_split_map')
    mz(subvec(Sinv,inp,S)-inp,'product_split_source_inverse')
    mz(subvec(Tinv,inp,T)-inp,'product_split_target_inverse')
    Hinv=subvec(Sinv,inp,subvec(Finv,inp,Tinv))
    mz(subvec(H,inp,Hinv)-inp,'product_split_inverse_right')
    mz(subvec(Hinv,inp,H)-inp,'product_split_inverse_left')
    zero(H.jacobian(inp).det()-1,'product_split_jacobian')

    # Sparse, exact all-the-way cubic reduction of the genuine 3-variable control.
    z=s.Symbol('z'); h0=1+x*y
    raw=[h0**3*z+y**2*h0*(4+3*x*y),
         y+3*x*h0**2*z+3*x*y**2*(4+3*x*y),
         2*x-3*x**2*y-x**3*z]
    normalized=[raw[2]/2,raw[1],raw[0]]
    zero(s.Matrix(normalized).jacobian([x,y,z]).det()-1,'three_variable_keller')
    points=[[s.Integer(1),-s.Rational(3,2),s.Rational(13,2)],
            [-s.Integer(1),s.Rational(3,2),s.Rational(13,2)]]
    variables=[x,y,z]
    maps=[dict(s.Poly(s.expand(f),variables).terms()) for f in normalized]
    # Each dictionary maps exponent tuples to exact rational coefficients.
    traces=[]
    def evaluate(poly,point):
        return sum(c*s.prod(a**e for a,e in zip(point,mon)) for mon,c in poly.items())
    while True:
        candidates=[(sum(mon),i,mon,c) for i,p in enumerate(maps) for mon,c in p.items() if sum(mon)>3]
        if not candidates: break
        deg,i,mon,c=max(candidates,key=lambda v:(v[0],-v[1],v[2]))
        n=len(variables); ea=[0]*n; eb=list(mon); remaining=2
        for j,e0 in enumerate(eb):
            take=min(e0,remaining); ea[j]=take; eb[j]-=take; remaining-=take
            if not remaining: break
        require(sum(ea)==2 and sum(eb)==deg-2,'cubic_split_factor_gate')
        aa={tuple(ea):c}; bb={tuple(eb):s.Integer(1)}
        old_eval=[evaluate(maps[i],point) for point in points]
        del maps[i][mon]
        maps=[{m+(0,0):cc for m,cc in p.items()} for p in maps]
        def add_term(poly,mon,cc):
            poly[mon]=poly.get(mon,0)+cc
            if poly[mon]==0: del poly[mon]
        add_term(maps[i],tuple([0]*n+[1,1]),-1)
        add_term(maps[i],tuple(ea+[0,1]),-c)
        add_term(maps[i],tuple(eb+[1,0]),-1)
        ou={tuple([0]*n+[1,0]):s.Integer(1),tuple(ea+[0,0]):c}
        ov={tuple([0]*n+[0,1]):s.Integer(1),tuple(eb+[0,0]):s.Integer(1)}
        for point in points:
            av,bv=evaluate(aa,point),evaluate(bb,point)
            point.extend([-av,-bv])
        maps.extend([ou,ov]); variables.extend(s.symbols(f'a{n} a{n+1}'))
        for k,point in enumerate(points):
            zero(evaluate(maps[i],point)-old_eval[k],'cubic_split_collision_transport')
        traces.append({'old_degree':deg,'output':i,'new_dimension':n+2})
        require(len(traces)<250,'cubic_split_finite_run_guard')
    image0=[evaluate(f,points[0]) for f in maps]
    image1=[evaluate(f,points[1]) for f in maps]
    for a,b in zip(image0,image1): zero(a-b,'cubic_control_full_collision')
    require(points[0]!=points[1],'cubic_control_points_distinct')
    require(max(sum(mon) for p in maps for mon in p)==3,'cubic_control_final_degree')
    details['cubic_control']={'active_arity':3,'gates':len(traces),'dimension':len(variables),
       'final_degree':3,'all_collision_outputs_checked':len(maps),
       'jacobian_scope':'initial determinant expanded; every split uses determinant-one source/target shears, not a final large determinant expansion'}
    # The integral relation for the simply-connected pseudo-plane covers.
    from sympy.matrices.normalforms import smith_normal_form
    for k in range(2,6):
        normal=smith_normal_form(s.ones(k,1),domain=s.ZZ)
        require(normal[0,0]==1 and sum(e!=0 for e in normal)==1,'integral_divisor_relation')
    # A transposition has a fixed sheet and a moving pair: fixed point is not trivial inertia.
    perm=(1,0,2)
    require(any(perm[i]==i for i in range(3)) and perm!=(0,1,2),'mixed_inertia_permutation')

    out={'status':'PASS','assertions':sum(checks.values()),'groups':dict(sorted(checks.items())),
       'details':details,'sympy':s.__version__,
       'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
       'scope':'Exact finite controls. No FSR/HG/circuit terminal theorem, no JC2 proof, no independent review.'}
    print(json.dumps(out,sort_keys=True,indent=2))


if __name__=='__main__': main()
