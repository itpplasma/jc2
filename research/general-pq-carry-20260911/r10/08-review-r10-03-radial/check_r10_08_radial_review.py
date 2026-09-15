#!/usr/bin/env python3
"""R10-08 independent exact falsifier suite. No universal claim from counts.
Predictions: 001-working-packet.md, commit e15053a2ac7739a6cea00cda0222111b9a58546d.
No imported R9/R10 checker. Requires SymPy; no network or repository writes.
"""
from collections import Counter
from fractions import Fraction as Q
from math import gcd
import json
import sympy as S

counts = Counter()
def check(ok, label):
    if not ok:
        raise AssertionError(label)
    counts[label] += 1

def eq(f, g, label):
    check(S.cancel(f-g) == 0, label)

def jac(f, g, x, y):
    return S.diff(f,x)*S.diff(g,y)-S.diff(f,y)*S.diff(g,x)

def pull(f, mapping):
    return S.expand(f.subs(mapping, simultaneous=True))

def support(f, u, t):
    ans = {}
    for term in S.Add.make_args(S.expand(f)):
        if term == 0:
            continue
        pw = term.as_powers_dict()
        i,j = pw.get(u,S.Integer(0)),pw.get(t,S.Integer(0))
        assert i.is_Integer and j.is_Integer and i >= 0
        c = S.cancel(term/(u**i*t**j))
        assert not c.has(u,t)
        ans[(int(j),int(i))] = ans.get((int(j),int(i)),0)+c
    return {ji:c for ji,c in ans.items() if c != 0}

def exposed(f,u,t,w):
    sp=support(f,u,t)
    top=max(w*j-i for j,i in sp)
    return {ji for ji in sp if w*ji[0]-ji[1] == top}

def geometry():
    # Each point is inspected independently against the exact crossed support line.
    for a,b in [(1,1),(1,2),(2,1),(2,3),(3,2)]:
        w0=Q(b,a)
        for scale in [2,3]:
            J,I=5*scale,2*scale
            for j in range(-3,9*scale+1):
                for eta in range(0,10*scale+1):
                    gap0=Q(eta-I)-(j-J)*w0
                    if gap0 < 0:
                        continue
                    if j < J and gap0 == 0:
                        continue  # not a minimum-j endpoint of this exposed face
                    eps=w0/3
                    if j < J:
                        eps=min(eps,gap0/(2*(J-j)))
                    w=w0-eps
                    check(w>0,'positive_common_interval')
                    gap=Q(eta-I)-(j-J)*w
                    if j>J:
                        check(gap>gap0,'every_higher_row_no_reentry')
                    elif j==J:
                        check(gap==gap0,'same_row_constant_gap')
                    else:
                        check(gap>0,'every_lower_row_local_interval')
    d,t=S.symbols('d t')
    root=d**2*t**5*(d*t-1)
    F=root**2+d**8*t**13+t**-2
    G=root**3+d**11*t**19+t**-3
    for f,s in [(F,2),(G,3)]:
        check(exposed(f,d,t,Q(1))=={(s*5+r,s*2+r) for r in range(s+1)},'full_crossed_face')
        for w in [Q(99,100),Q(9,10),Q(3,4)]:
            check(exposed(f,d,t,w)=={(s*5,s*2)},'both_supports_after_slide')
    # A fake slide NOT on the supporting face lets a formerly non-face row dominate.
    w=Q(9,10)
    check(Q(13)-8 < Q(12)-6,'invalid_slide_old_nonface')
    check(13*w-8 > 9*w-5,'invalid_slide_rejected')
    check(S.expand(jac(F,G,d,t)) != t**2,'support_control_not_declared_Keller')

def arithmetic():
    for m,n in [(2,3),(2,5),(3,4),(3,5)]:
        L=m+n
        for W in range(1,6):
            for E in range(1,5):
                for p in range(8):
                    Z=(p+1)*E-W; B=L*W-p-1
                    if Z<=0 or B<=0: continue
                    wc=Q(L*E-1,B)
                    check(W*wc-E==Q(Z,B),'threshold_identity')
                    for a,b in [(1,1),(1,2),(2,1),(2,3),(3,2),(4,1)]:
                        D=b*W-a*E; T=(p+1)*b-a
                        check(Q(L*D-T,a)==B*(Q(b,a)-wc),'gap_identity')
                        if D>0: check(T>0,'source_positive_all_slopes')
    for a in range(1,4):
        for b in range(1,4):
            if gcd(a,b)>1: continue
            for r0 in range(1,4):
                for k in range(4):
                    for ell in range(1,6):
                        E=k+b*r0; W=ell+a*r0; D=b*ell-a*k
                        if D<=0: continue
                        for p in range(7):
                            T=(p+1)*b-a; Z=(p+1)*E-W; Z0=(p+1)*k-ell
                            if Z<=0 or 5*D-T<=0: continue
                            check(T>0,'strict_face_T_positive')
                            check(T*W-D*(p+1)==a*Z,'infinity_order')
                            check(D*(p+1)-T*ell==-a*Z0,'zero_order')
                            if Z0>0:
                                check(0<k*ell<E*W,'slide_decrease')
                                Bnew=5*ell-p-1
                                check(Bnew>0 and Q(b,a)>Q(5*k-1,Bnew),'slide_new_interval')
                            for r in range(1,r0+1):
                                if T*r>D:
                                    check(0<r*D<E*W,'root_decrease_including_full_multiplicity')
    check((3*1-1,5*1-3)==(2,2),'minimal_EW_one_state')

def roots_odes_contacts():
    v,d,t,z,tau=S.symbols('v d t z tau')
    for a,b in [(1,1),(1,2),(2,1),(2,3),(3,2)]:
        gamma=S.Integer(2)**b; beta=S.Integer(2)**a; c=S.Integer(2)**(a*b)
        for r in [1,2,3]:
            psi=(v-c)**r*(v+c)
            ha=psi.subs(v,v**a); qb=psi.subs(v,v**b)
            for j in range(r):
                eq(S.diff(ha,v,j).subs(v,gamma),0,'angular_lower_derivatives')
                eq(S.diff(qb,v,j).subs(v,beta),0,'radial_lower_derivatives')
            eq(S.diff(ha,v,r).subs(v,gamma),S.factorial(r)*2*c*(a*gamma**(a-1))**r,'angular_exact_multiplicity')
            eq(S.diff(qb,v,r).subs(v,beta),S.factorial(r)*2*c*(b*beta**(b-1))**r,'radial_exact_multiplicity')
            full=(v-c)**r
            eq(S.diff(full.subs(v,v**a),v,r).subs(v,gamma),S.factorial(r)*(a*gamma**(a-1))**r,'full_psi_angular_multiplicity')
            eq(S.diff(full.subs(v,v**b),v,r).subs(v,beta),S.factorial(r)*(b*beta**(b-1))**r,'full_psi_radial_multiplicity')
        eq(jac(d+z*tau**-a,tau**b,z,tau),b*tau**(b-a-1),'radial_determinant_sign')
        eq(jac(tau**-a,tau**b*(d+z),tau,z),-a*tau**(b-a-1),'angular_determinant_sign')
    h=v**5*(v-1); V=v**3*(v-1)
    eq(3*S.diff(V,v)-2*S.diff(h,v)*V/h,v**2,'slide_necessary_ODE')
    for a in range(1,4):
        for r in [1,2,3]:
            h=v**r*(v**a-1)**r; V=v**(a+2)*(v**a-1)
            eq(r*S.diff(V,v)-2*S.diff(h,v)*V/h,-a*r*v**(a+1),'nonprimitive_ODE')
        F=d**2*t**(2*a+2)+t**2
        G=d**3*t**(3*a+3)+S.Rational(3,2)*d*t**(a+3)
        eq(jac(F,G,d,t),-3*t**(a+4),'exact_subunit_contact')
        for f,s in [(F,2),(G,3)]:
            sp=support(f,d,t); W=a+1; E=1
            ties=[Q(s*E-eta,s*W-j) for j,eta in sp if j<s*W]
            check(max(ties)==Q(1,a),'first_event_from_full_support')
        fp=pull(F,{d:z*tau**-a,t:tau}); gp=pull(G,{d:z*tau**-a,t:tau})
        eq(jac(fp,gp,z,tau),-3*tau**4,'actual_terminal_source')
        check(exposed(G+t**-7,d,t,Q(1,a))==exposed(G,d,t,Q(1,a)),'negative_row_keeps_contact')
        check(S.expand(jac(F,G+t**-7,d,t)+3*t**(a+4))!=0,'negative_row_breaks_full_source')
    F=d*d*t*t+t; G=d**3*t**3+S.Rational(3,2)*d*t*t
    eq(jac(F,G,d,t),-S.Rational(3,2)*t*t,'minimal_EW_one_exact_contact')
    for r in range(2,6):
        M=v*(v-1)**r; V=v*(v-1)
        eq((r+1)*S.diff(V,v)-2*S.diff(M,v)*V/M,1-r,'root_switch_constant_source')
        check(2-(r+1)<0<2*r-(r+1),'root_switch_defect_signs')
    # The two-distinct-roots premise cannot be dropped.
    eq(2*S.diff(v,v)-v/v,1,'single_root_scope_negative_control')
    # Arbitrary analytic multiplier: resonance annihilates the constant source.
    c0,c1,c2=S.symbols('c0 c1 c2'); V=v*(c0+c1*v+c2*v*v)
    eq((3*S.diff(V,v)-3*V/v).subs(v,0),0,'Z_zero_resonance')

def transport_and_hostile_source():
    x,y,u,t,z,tau,q,beta=S.symbols('x y u t z tau q beta')
    for c in [0,1]:
        A=S.Integer(c); R,H=5,2; X=A+u*t**R; Y=t**-H
        for a,b,alpha in [(1,2,3),(2,1,0),(1,2,-1)]:
            X=pull(X,{u:alpha+z*tau**-a,t:tau**b})
            Y=pull(Y,{u:alpha+z*tau**-a,t:tau**b})
            A=S.expand(A.subs(t,tau**b)+alpha*tau**(b*R))
            R,H=b*R-a,b*H
            eq(X,A+z*tau**R,'complete_center_recurrence')
            eq(Y,tau**-H,'complete_y_recurrence')
            eq(jac(X,Y,z,tau),-H*tau**(R-H-1),'complete_source_recurrence')
            check(R>H and all(j==0 or j>R for (j,),c1 in S.Poly(A,tau).terms()),'center_exponents')
            X=pull(X,{z:u,tau:t}); Y=Y.subs(tau,t); A=A.subs(tau,t)
    for A in [S.Integer(0),S.Integer(1),1+2*t**7,1+2*t**7-2*t**7]:
        R,H=4,2; X=A+u*t**R; Y=t**-H
        for i,j in [(0,0),(0,3),(1,0),(1,2),(2,2),(3,1)]:
            f=S.expand(X**i*Y**j)
            eq(pull(f,{u:(x-A)*t**-R}),x**i*t**(-H*j),'all_source_monomials_recovered')
        vdeck=u+t**-R*(A-A.subs(t,-t))
        eq(pull(X,{u:vdeck,t:-t}),X,'affine_deck_x')
        eq(Y.subs(t,-t),Y,'affine_deck_y')
        P=x+y*y; Qp=y+P**2+x*x
        F=pull(P,{x:X,y:Y}); G=pull(Qp,{x:X,y:Y})
        residual=jac(F,G,u,t)+H*t**(R-H-1)
        eq(residual,-H*t**(R-H-1)*pull(jac(P,Qp,x,y)-1,{x:X,y:Y}),'complete_residual_identity')
        check(S.expand(residual)!=0,'wrong_source_not_erased')
    modulus=54*beta**2-36*beta+5
    def red(f):
        return S.Poly(S.expand(f),beta,domain='EX').rem(S.Poly(modulus,beta,domain='EX')).as_expr()
    c=S.Rational(4,3); dd=S.Rational(2,9)+4*beta/3; ee=4*beta/9-S.Rational(81,1)
    ee=4*beta/9-S.Rational(4,81)
    h=z**9+z**5+beta*z; k=z**12+c*z**8+dd*z**4+ee
    eq(red(4*S.diff(h,z)*k-3*h*S.diff(k,z)),4*red(beta*ee),'R9_02_contact_both_roots')
    check(S.gcd(S.Poly(modulus,beta),S.Poly(beta*ee,beta)).degree()==0,'R9_02_both_sources_nonzero')
    B=red(k**3-h**4)
    check(S.degree(B,z)==16,'R9_02_defect_degree')
    eq(S.Poly(B,z).LC(),red(beta*ee/5),'R9_02_defect_coefficient')
    # Independent q,y derivation of the COMPLETE source, without expanding x,y supports.
    XX=(q+1)/y**4
    P=XX**3*q**9+XX**2*y*q**5+beta*XX*y*y*q
    Qp=XX**4*q**12+c*XX**3*y*q**8+dd*XX**2*y*y*q**4+ee*XX*y**3
    eq(S.cancel(red(y**4*jac(P,Qp,q,y))),-red(beta*ee)*(q+1),'R9_02_full_source')
    X=1+t**16+z*t**11; Y=t**-4
    eq(jac(X,Y,z,t)*(-beta*ee*X*Y**4),4*beta*ee*(t**6+z*t+t**-10),'R9_02_both_missing_rows')
    for root in [(6+S.sqrt(6))/18,(6-S.sqrt(6))/18]:
        check(S.simplify((beta*ee).subs(beta,root))!=0,'R9_02_each_root_nonzero')

if __name__=='__main__':
    geometry(); arithmetic(); roots_odes_contacts(); transport_and_hostile_source()
    print(json.dumps(dict(sorted(counts.items())),indent=2))
    print('PASS: '+str(sum(counts.values()))+' exact checks; finite regressions only')
