#!/usr/bin/env python3
"""Exact checks supporting complete collision-action rigidity.

Run: python3 verify.py --output verification.json
Requires SymPy. These checks are not an independent mathematical review,
not a machine proof of the universal theorem, and not repository-wide CI.
"""
from __future__ import annotations

import argparse
import json
import platform
from pathlib import Path

import sympy as sp

CHECKS: list[str] = []


def zero(expr: sp.Expr, name: str) -> None:
    if sp.cancel(sp.expand(expr)) != 0:
        raise AssertionError(f"{name}: nonzero expression {expr}")
    CHECKS.append(name)


def require(condition: bool, name: str) -> None:
    if not condition:
        raise AssertionError(name)
    CHECKS.append(name)


def run() -> dict[str, object]:
    CHECKS.clear()
    t, s, u, v, w, x, y = sp.symbols("t s u v w x y")
    delta = u**2 + t*u - 1
    R = 11 + 65*t*u + 175*t**2*u**2 + 105*t**3*u
    h = 4 - 3*delta*R
    c = sp.expand(delta*h/8)
    P = t+s**2
    Q = s*c.subs(u, s**2)
    j = sp.diff(P, t)*sp.diff(Q, s)-sp.diff(P, s)*sp.diff(Q, t)
    A = sp.integrate(P*sp.diff(Q, s), s)
    K = sp.integrate(j, s)
    zero(sp.diff(A, s)-P*sp.diff(Q, s), "actual action uses P dQ")
    zero(sp.diff(K, s)-j, "Jacobian primitive is exact")
    zero(sp.diff(sp.diff(A,t)-P*sp.diff(Q,t)-K,s),
         "universal action identity before restricting the pair")
    zero(Q.subs(s,-s)+Q, "control Q is odd")
    zero(P.subs(s,-s)-P, "opposite endpoints have equal P")
    zero((Q-Q.subs(s,-s))/(2*s)-c.subs(u,s**2),
         "complete opposite-endpoint collision polynomial")
    zero(c.subs(u,0)+sp.Rational(37,8), "no fixed-point ramification: C(t,0)=-37/8")
    Qs=sp.diff(Q,s)
    Z=sp.cancel((Qs+sp.Rational(37,8))/s**2)
    require(sp.denom(Z)==1, "unramified Bezout multiplier is polynomial")
    zero(-sp.Rational(8,37)*Qs+sp.Rational(4,37)*s*Z*sp.diff(P,s)-1,
         "normalization unramified on the entire source")
    zero(sp.diff(Q.subs(t,x-s**2),s).subs(s,0)+sp.Rational(37,8),
         "every target P-fibre has nonconstant Q")
    zero(sp.rem(h-4,delta,u), "old and new conductors are disjoint")
    zero(h.subs(u,0)-37, "new conductor avoids u=0")

    # Smoothness is checked by two exact univariate certificates.
    av=11+65*v+175*v**2
    bv=37+162*v+330*v**2-840*v**3
    G=-3*av*w**2+bv*w-315*v**3*(v-1)
    zero((u**2*h).subs(t,v/u)-G.subs(w,u**2),
         "etale change (v,w)=(tu,u^2) produces the quadratic")
    D=44100*v**6-138600*v**5+40860*v**4+86340*v**3+50664*v**2+11988*v+1369
    zero(sp.discriminant(G,w)-D, "exact quadratic discriminant")
    res_ab=sp.resultant(av,bv,v)
    res_D=sp.resultant(D,sp.diff(D,v),v)
    require(res_ab==90873475, "leading and linear coefficients have no common root")
    require(res_D==-12976863327590945496089479808409902776320000000000,
            "discriminant is squarefree by nonzero exact resultant")
    ba,bb,bg=sp.gcdex(av,bv,v)
    da,db,dg=sp.gcdex(D,sp.diff(D,v),v)
    zero(ba*av+bb*bv-1, "independent Bezout certificate for coefficient gcd")
    zero(da*D+db*sp.diff(D,v)-1, "independent Bezout certificate for discriminant gcd")
    require(sp.gcd(h,sp.diff(h,t))==1, "new conductor is squarefree")
    require(list(sp.groebner([h,sp.diff(h,t),sp.diff(h,u)],t,u))==[1],
            "independent affine smoothness Groebner oracle")
    require(sp.gcd(delta,h)==1, "complete conductor has no repeated shared component")

    # The exact hypersurface and its pulled-back gradients.
    T,U,V=sp.symbols("T U V")
    H=V**2-(U-T)*c.subs({t:T,u:U-T}, simultaneous=True)**2
    pull={T:t,U:P,V:Q}
    zero(H.subs(pull,simultaneous=True), "normalization satisfies its hypersurface relation")
    zero(sp.diff(H,T).subs(pull,simultaneous=True)-c.subs(u,s**2)*j,
         "H_T retains the actual Jacobian factor")
    zero(sp.diff(H,U).subs(pull,simultaneous=True)+c.subs(u,s**2)*Qs,
         "H_U is minus conductor times Q_s")
    zero(sp.diff(H,V).subs(pull,simultaneous=True)-2*s*c.subs(u,s**2),
         "H_V supplies the odd conductor generator")

    # The actual primitive, not a freely substituted function, passes on delta.
    tD=s**-2-s**2
    a=sp.factor(A-A.subs(s,-s))
    aD=sp.factor(a.subs(t,tD))
    zero(delta.subs({u:s**2,t:tD}), "old conductor parameterization")
    zero(j.subs(t,tD)-1, "Jacobian is one on the whole inherited component")
    zero(aD-(4/s-sp.Rational(4,3)*s**3),
         "actual P dQ action matches the desired primitive on the inherited component")
    zero(sp.diff(aD,s)-2*s*sp.diff(tD,s), "complete old-component action law")
    zero((8/h).subs({u:s**2,t:tD})/s**2-2/s**2,
         "residue of the full conductor form on the inherited component")
    zero(sp.diff(-2/s,s)-2/s**2, "inherited full-conductor residue is exact")
    require(sp.expand(j.subs(s,0))==-sp.Rational(37,8), "control is not Keller")

    # All components are retained; one exact new-component failure suffices.
    M=sp.cancel((K-K.subs(s,-s))/(2*s))
    defect0=sp.factor((M-1).subs(t,0))
    zero(defect0-sp.Rational(15,8)*(s**4-1)**2*(2*s**4-3),
         "new-component action defect before reduction")
    zero(h.subs({t:0,u:s**2})-(37-33*s**4), "new component at t=0")
    residual=sp.rem(defect0,s**4-sp.Rational(37,33),s)
    zero(residual+sp.Rational(250,11979), "nonzero defect on the actual new conductor")
    zero(sp.diff(h.subs(u,s**2),s).subs(t,0)+132*s**3,
         "t is a local parameter at the tested new-component points")
    cp=sp.Poly(c,u)
    correction=sum(sp.diff(co,t)*u**int(power[0])/(2*int(power[0])+3)
                   for power,co in cp.terms())
    zero(M-(c-2*u*correction).subs(u,s**2), "all-degree quadratic operator formula")
    zero((1+2*u*correction).subs(u,0)-1, "degree-lowering obstruction is not the zero polynomial")
    require(sp.Poly(1+2*u*correction,t).degree()<sp.Poly(c,t).degree(),
            "exact strict t-degree lowering in the upgraded control")

    # Classical right-factor and noncancellation calibrations, not a census.
    r=s**2+s
    pp=r**3+2*r
    qq=r**2-1
    L=sp.integrate(sp.diff(pp,s)*qq,s)
    relation=u+v+1  # r(v)=r(u) off the diagonal.
    zero(sp.rem(qq.subs(s,v)-qq.subs(s,u),relation,v),
         "common-right-factor coefficient equality")
    zero(sp.rem(L.subs(s,v)-L.subs(s,u),relation,v),
         "integration preserves that entire component equality")
    for idx,(pp,qq) in enumerate([(s**2,s**3+s),(s**3-3*s,s**2+2),
                                  ((s**2+s)**3,s**4-s+1)],1):
        L=sp.integrate(sp.diff(pp,s)*qq,s)
        rpoly=sp.expand(L+s)
        require(sp.gcd(sp.diff(pp,s),sp.diff(rpoly,s))==1,
                f"noncancellation derivative certificate {idx}")
        pd=sp.cancel((pp.subs(s,v)-pp.subs(s,u))/(v-u))
        rd=sp.cancel((rpoly.subs(s,v)-rpoly.subs(s,u))/(v-u))
        require(sp.gcd(pd,rd)==1, f"independent pair-factor noncancellation oracle {idx}")

    # A full Keller automorphism defeats the proposed frozen-cover transfer.
    q=t+s**2
    p=s+q**2
    zero(sp.diff(p,t)*sp.diff(q,s)-sp.diff(p,s)*sp.diff(q,t)+1,
         "moving-cover control has constant Jacobian -1")
    inv_s=x-y**2
    inv_t=y-(x-y**2)**2
    zero(p.subs({t:inv_t,s:inv_s},simultaneous=True)-x, "first right inverse identity")
    zero(q.subs({t:inv_t,s:inv_s},simultaneous=True)-y, "second right inverse identity")
    zero(inv_s.subs({x:p,y:q},simultaneous=True)-s, "first left inverse identity")
    zero(inv_t.subs({x:p,y:q},simultaneous=True)-t, "second left inverse identity")
    E=1+(u+v)*(2*t+u**2+v**2)
    pu=p.subs(s,u);pv=p.subs(s,v)
    zero(pv-pu-(v-u)*E, "moving first-output pair relation")
    Pt=sp.diff(p,t)
    dPt=Pt.subs(s,v)-Pt.subs(s,u)
    zero(dPt-2*(v-u)*(v+u), "first-output t-derivatives do not coincide")
    require(sp.rem(E,u+v,v)==1, "u+v never vanishes on that pair component")
    LL=p**2/2
    dLt=sp.diff(LL,t).subs(s,v)-sp.diff(LL,t).subs(s,u)
    zero(dLt-pu*dPt-(pv-pu)*Pt.subs(s,v),
         "exact noncommuting-differentiation remainder")
    zero(sp.diff(LL,t)-sp.diff(p,t)/sp.diff(p,s)*sp.diff(LL,s),
         "correct horizontal derivative cancels only after including endpoint motion")

    return {
        "status":"PASS", "check_count":len(CHECKS),
        "scope":"Exact identities, certificates and controls; not a universal machine proof, independent review, or repository CI.",
        "python":platform.python_version(), "sympy":sp.__version__,
        "checks":CHECKS,
        "inherited_actual_action":str(aD),
        "new_component_mean_defect":str(residual),
        "resultants":{"coefficient_pair":str(res_ab),"discriminant":str(res_D)},
        "bezout_certificates":{
            "variable":"v", "coefficient_pair":[str(ba),str(bb)],
            "discriminant_pair":[str(da),str(db)]
        }
    }


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    report=json.dumps(run(),indent=2)+"\n"
    if args.output is not None:
        args.output.write_text(report,encoding="utf-8")
    print(report,end="")


if __name__=="__main__":
    main()
