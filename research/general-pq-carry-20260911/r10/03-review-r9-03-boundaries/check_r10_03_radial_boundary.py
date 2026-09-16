#!/usr/bin/env python3
"""Independent exact regressions for the R10-03 radial boundary repair.

Predictions were committed in 002-radial-boundary-replacement-proof.md,
commit 0887bafab0f6a8d536e7f62e4aebf99c4dbde33c, before execution.
This does not import or run the R9-03 author's checker. Finite regressions
are falsifiers, not a proof of universal termination or marked emptiness.
Requires SymPy. Run: python3 check_r10_03_radial_boundary.py
"""
from collections import Counter
from fractions import Fraction
from math import gcd
import json
import sympy as s

counts = Counter()

def require(condition, label):
    if not condition:
        raise AssertionError(label)
    counts[label] += 1

def equal(actual, expected, label):
    require(s.cancel(actual - expected) == 0, label)

def jac(f, g, x, y):
    return s.diff(f, x)*s.diff(g, y) - s.diff(f, y)*s.diff(g, x)

def substitute(expr, mapping):
    return s.expand(expr.subs(mapping, simultaneous=True))

def laurent_coeffs(expr, u, t):
    """Exact sparse extraction without dropping negative spectral rows."""
    ans = {}
    for term in s.Add.make_args(s.expand(expr)):
        powers = term.as_powers_dict()
        i, j = powers.get(u, s.Integer(0)), powers.get(t, s.Integer(0))
        require(i.is_Integer and j.is_Integer and i >= 0,
                'integral_polynomial_coefficient_support')
        c = s.cancel(term / (u**i * t**j))
        require(not c.has(u, t), 'exact_coefficient_extraction')
        key = (int(i), int(j))
        ans[key] = s.expand(ans.get(key, 0) + c)
    return {key: c for key, c in ans.items() if c != 0}

def face(expr, u, t, a, b):
    terms = laurent_coeffs(expr, u, t)
    weight = max(-a*i + b*j for i, j in terms)
    return s.expand(sum(c*u**i*t**j for (i,j),c in terms.items()
                        if -a*i+b*j == weight)), weight

def arithmetic():
    pairs = [(2,3), (2,5), (3,4), (3,5), (4,5)]
    for m,n in pairs:
        L = m+n
        for E in range(1,7):
            for W in range(1,9):
                for p in range(11):
                    Z, B0 = (p+1)*E-W, L*W-p-1
                    if Z <= 0 or B0 <= 0:
                        continue
                    wc = Fraction(L*E-1, B0)
                    require(W*wc-E == Fraction(Z,B0) and wc>Fraction(E,W),
                            'contact_threshold')
                    for a in range(1,6):
                        for b in range(1,6):
                            if gcd(a,b) != 1:
                                continue
                            D, T = b*W-a*E, (p+1)*b-a
                            require(Fraction(L*D-T,a)==B0*(Fraction(b,a)-wc),
                                    'slope_gap_identity')
                            if D>0:
                                require(T>0,'positive_source_weight')
                                if b<=a:
                                    require(p>=1,'unit_and_subunit_source')
    for a in range(1,5):
        for b in range(1,5):
            if gcd(a,b)!=1:
                continue
            for R in range(1,5):
                for k in range(5):
                    for ell in range(6):
                        E,W = k+b*R,ell+a*R
                        D = b*W-a*E
                        if D<=0:
                            continue
                        require(ell>=1,'zero_lower_t_endpoint_impossible')
                        for p in range(9):
                            T,Z,Z0=(p+1)*b-a,(p+1)*E-W,(p+1)*k-ell
                            require(D*(p+1)-T*ell==-a*Z0,'zero_order_identity')
                            require(T*W-D*(p+1)==a*Z,'infinity_order_identity')
                            if Z<=0:
                                continue
                            for m,n in pairs:
                                L=m+n
                                Delta=L*D-T
                                if Delta<=0:
                                    continue
                                if Z0>0:
                                    require(0<k<E and 0<ell<W and k*ell<E*W,
                                            'strict_slide_decrease')
                                    Bnew=L*ell-p-1
                                    require(Bnew>0 and Fraction(b,a)>Fraction(L*k-1,Bnew),
                                            'slide_budget_and_exposing_interval')
                                for r in range(1,R+1):
                                    if T*r>D:
                                        require(r*D<E*W,'strict_radial_root_decrease')
                                        require(T-1>=0 and L*D-T>0,'root_state_budget')


def ode_and_roots():
    v=s.symbols('v')
    # Repeated and nonprimitive strict faces with actual polynomial ODE witnesses.
    for a in range(1,5):
        for g in range(1,5):
            h=v**g*(v**a-1)**g
            V=v**(a+2)*(v**a-1)
            D,T,p=g,2,a+1
            equal(D*s.diff(V,v)-T*s.diff(h,v)*V/h,-a*g*v**p,
                  'all_slope_nonprimitive_source_ode')
            equal(s.limit(h/(v-1)**g,v,1),a**g,
                  'angular_repeated_root_multiplicity')
            q=(v-1)**g
            require(s.degree(q,v)==g,'radial_repeated_root_multiplicity')
            require(T*g-D>0 and g*D<g*((a+1)*g),'repeated_root_successor')
    # Arbitrary a,b: root multiplicities at one survive both power maps.
    for a,b in [(1,1),(2,1),(1,2),(2,3),(3,2),(5,3)]:
        for r in range(1,5):
            psi=(v-1)**r*(v-2)
            ha=s.expand(psi.subs(v,v**a))
            qb=s.expand(psi.subs(v,v**b))
            equal(s.diff(ha,v,r).subs(v,1),-s.factorial(r)*a**r,
                  'angular_power_map_multiplicity')
            equal(s.diff(qb,v,r).subs(v,1),-s.factorial(r)*b**r,
                  'radial_power_map_multiplicity')
    # This witness has no positive nonzero-root successor: the slide is essential.
    h=v**5*(v-1); V=v**3*(v-1)
    equal(3*s.diff(V,v)-2*s.diff(h,v)*V/h,v**2,'slide_required_ode')
    require(3*2-5==1 and 2*1-3==-1 and 2*5<3*6,'slide_required_geometry')
    # Root-switch family: the toric root is negative, the other root positive.
    for r in range(2,7):
        M=v*(v-1)**r; V=v*(v-1); W=r+1; K=2
        equal(W*s.diff(V,v)-K*s.diff(M,v)*V/M,1-r,'initial_root_switch_ode')
        require(K-W<0 and K*r-W>0,'initial_root_switch_signs')
    # Resonant constant-source root cannot work: test arbitrary multiplier, not a degree cap.
    z=s.symbols('z')
    S=s.Function('S')(z)
    h=z**3*(z-1)**2; V=z*(z-1)*S
    residual=s.cancel(2*s.diff(V,z)-s.diff(h,z)*V/h)
    equal(residual.subs(z,1),0,'resonant_nonzero_root_cannot_supply_constant')


def actual_contacts_and_controls():
    d,t,v,tau=s.symbols('d t v tau')
    for a in range(1,5):
        F=d**2*t**(2*a+2)+t**2
        G=d**3*t**(3*a+3)+s.Rational(3,2)*d*t**(a+3)
        p=a+4
        equal(jac(F,G,d,t),-3*t**p,'actual_unit_subunit_contact')
        H,wF=face(F,d,t,a,1); K,wG=face(G,d,t,a,1)
        require(wF==2 and wG==3,'actual_complete_tied_face_weights')
        equal(H,F,'complete_contact_F'); equal(K,G,'complete_contact_G')
        Fs=substitute(F,{d:v*tau**(-a),t:tau})
        Gs=substitute(G,{d:v*tau**(-a),t:tau})
        equal(Fs,tau**2*(v*v+1),'radial_contact_F')
        equal(Gs,tau**3*(v**3+s.Rational(3,2)*v),'radial_contact_G')
        equal(jac(Fs,Gs,v,tau),-3*tau**4,'radial_contact_constant_source')
        B=s.expand((v**3+s.Rational(3,2)*v)**2-(v*v+1)**3)
        require(s.degree(B,v)==2,'complete_contact_defect_degree')
        equal(s.Poly(B,v).LC(),-s.Rational(3,4),'complete_contact_defect_coefficient')
        require(Fraction(4,5*(a+1)-(p+1))==Fraction(1,a),'actual_contact_threshold')
        # An omitted negative row does not affect these faces but destroys the exact source.
        Gbad=G+t**(-7)
        equal(face(Gbad,d,t,a,1)[0],G,'finite_prefix_contact_unchanged')
        require(s.cancel(jac(F,Gbad,d,t)+3*t**p)!=0,'finite_prefix_is_not_full_source')
    x,y=s.symbols('x y')
    P=x*x*y*(y+1)**3; Q=x*y*(y+1)
    equal(jac(P,Q,x,y),P,'abhyankar_nonconstant_source_control')
    require(s.diff(P,y)!=0,'abhyankar_not_constant_angular_source')
    # Exact inversion is not reciprocal positive slope.
    z=s.symbols('z')
    for p in range(6):
        equal(s.diff(z**-1,z)*(z**-1)**p,-z**(-p-2),'opposite_endpoint_source')


def radial_transport_and_image():
    u,t,v,tau,x,y=s.symbols('u t v tau x y')
    # a!=b distinguishes the old angular cover and the repaired radial cover.
    for a,b in [(1,1),(2,1),(1,2),(2,3),(3,2)]:
        old_u=2+v*tau**(-a); old_t=tau**b
        equal(jac(old_u,old_t,v,tau),b*tau**(b-a-1),'radial_adapter_determinant')
        angular_u=tau**(-a); angular_t=tau**b*(2+v)
        equal(jac(angular_u,angular_t,tau,v),-a*tau**(b-a-1),'old_angular_determinant')
        require(s.cancel(tau**(-b)/(2+v)-tau**(-b))!=0,'angular_radial_interface_control')
        for i,j in [(0,-3),(1,-2),(3,-1),(2,4)]:
            image=substitute(u**i*t**j,{u:old_u,t:old_t})
            require(bool(laurent_coeffs(image,v,tau)),'radial_finite_support')
    # Two actual adapters, the first with a nonzero center and the second zero.
    rho,H0=5,2
    A,R,H=s.Integer(1),rho,H0
    X,Y=1+u*t**rho,t**(-H0)
    for a,b,alpha in [(1,2,3),(2,1,0),(1,2,-1)]:
        oldX,oldY=X,Y
        X=substitute(oldX,{u:alpha+v*tau**(-a),t:tau**b})
        Y=substitute(oldY,{u:alpha+v*tau**(-a),t:tau**b})
        A=s.expand(A.subs(t,tau**b)+alpha*tau**(b*R))
        R,H=b*R-a,b*H
        equal(X,A+v*tau**R,'composite_polynomial_center')
        equal(Y,tau**(-H),'composite_y')
        equal(jac(X,Y,v,tau),-H*tau**(R-H-1),'composite_source_determinant')
        require(R>H>0,'composite_positive_source_parameter')
        for exp,c in s.Poly(A,tau).terms():
            require(exp[0]==0 or exp[0]>R,'strict_center_exponent_ledger')
        X,Y=s.expand(X.subs({v:u,tau:t},simultaneous=True)),s.expand(Y.subs(tau,t))
        A=s.expand(A.subs(tau,t))
    # Coefficient-image and inverse oracles, independent direct substitution vs binomial matrix.
    A,R,H=1+2*t**7,4,2
    X=A+u*t**R; Y=t**(-H)
    support=[(0,0),(0,2),(1,0),(1,1),(2,0),(2,2)]
    for i,j in support:
        direct=s.expand(X**i*Y**j)
        entries={}
        for alpha in range(i+1):
            for (exp,),coef in s.Poly(A**(i-alpha),t).terms():
                key=(alpha,R*alpha-H*j+exp)
                entries[key]=entries.get(key,0)+s.binomial(i,alpha)*coef
        require(laurent_coeffs(direct,u,t)==entries,'finite_marked_image_matrix')
        recovered=substitute(direct,{u:(x-A)*t**(-R)})
        equal(recovered,x**i*t**(-H*j),'exact_inverse_polynomial_mark')
    # An actual automorphism verifies the whole Jacobian, not just its leading row.
    P=x+y*y; Q=y+P**3
    F=substitute(P,{x:X,y:Y}); G=substitute(Q,{x:X,y:Y})
    equal(jac(F,G,u,t),-H*t**(R-H-1),'whole_automorphism_source_transport')
    # Wrong source row survives the same injective transport.
    Qbad=Q+x*x
    Gbad=substitute(Qbad,{x:X,y:Y})
    expected=-H*t**(R-H-1)*substitute(jac(P,Qbad,x,y)-1,{x:X,y:Y})
    equal(jac(F,Gbad,u,t)+H*t**(R-H-1),expected,'whole_source_residual_transport')
    require(expected!=0,'nonzero_wrong_source_row_retained')
    # Composite degree two deck action, including the nontrivial center correction.
    sigma_u=s.Integer(-1)**(-R)*u+s.Integer(-1)**(-R)*t**(-R)*(A-A.subs(t,-t))
    equal(substitute(X,{u:sigma_u,t:-t}),X,'full_deck_x_invariance')
    equal(Y.subs(t,-t),Y,'full_deck_y_invariance')
    # Induced original endpoint data survive the inverse; not a guessed current bottom type.
    equal(substitute(F,{u:(x-A)*t**(-R)}),P.subs(y,t**(-H)),
          'original_endpoint_coefficients_recoverable')


def main():
    arithmetic()
    ode_and_roots()
    actual_contacts_and_controls()
    radial_transport_and_image()
    print('PASS: independent R10-03 exact regressions; no universal claim from counts')
    print(json.dumps(dict(sorted(counts.items())),indent=2))
    print('TOTAL_ASSERTIONS='+str(sum(counts.values())))

if __name__=='__main__':
    main()
