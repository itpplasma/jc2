#!/usr/bin/env python3
"""Exact falsification checks for the separated-Wronskian inverse theorem.

The finite checks are not the universal proof.  The symbolic identities and
countercontrols guard the algebra used in result.md, including the r=2, k=1
exception.  Run: python3 verify.py --output checks.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import platform
import sys
import sympy as sp

CHECKS: list[dict[str, str]] = []


def record(name: str, condition: bool, detail: str = "") -> None:
    if not condition:
        raise AssertionError(f"FAILED: {name}: {detail}")
    CHECKS.append({"name": name, "status": "PASS", "detail": detail})


def zero(name: str, expression: sp.Expr, detail: str = "") -> None:
    record(name, sp.cancel(sp.expand(expression)) == 0, detail)


def run() -> None:
    x, y, t, v = sp.symbols("x y t v")
    r, k, ell = sp.symbols("r k ell", integer=True, positive=True)
    lam, kap, rho, aa, bb = sp.symbols("lambda kappa rho a b")
    n = (r + 1) * ell
    B = k * (n-r) + 1
    T = t**(r+1) - (r+1)*t + r
    U = (t-1)*(t**r-1)
    Tp = (r+1)*(t**r-1)

    zero("universal_T_derivative", sp.diff(T, t)-Tp)
    zero("universal_leading_kernel", k*ell*Tp + k*n*(1-t**r))
    zero("universal_forcing_operator",
         k*T+(t-1)*(k*(ell-1)*Tp+B*(1-t**r))
         -(k*T-(k+1)*U))
    zero("universal_double_root_bound",
         k*(r+1)*(ell-1)-B-(-k-1))
    zero("universal_simple_root_bound",
         k*(r+1)*(ell-2)-B-(-k*(r+2)-1))
    zero("universal_k1_polynomial_relation", t*(T-U)-T+r*(t-1)**2)
    k1_operator = T*((t-1)*aa+aa*t+bb)-2*U*(aa*t+bb)
    zero("universal_k1_reduced_operator", k1_operator-
         ((aa+bb)*T-2*bb*U-2*aa*r*(t-1)**2))
    # Both cofactor comparisons must be used, not just the leading term.
    C = n*kap/k
    zero("universal_cofactor_residual", C*(k*T-(k+1)*U)
         -n*(kap*T-lam*U)-n*(lam-(k+1)*kap/k)*U)
    zero("universal_epsilon_degree",
         ((r-1)*(r*k-1)+1)-(r-1)*(r*k-1)-(r-1)*k
         -(1-(r-1)*k))

    # The resultant derivative identity retains all middle coefficients.
    a, d, c, ap, dp, cp = sp.symbols("alpha d c alpha_prime d_prime c_prime")
    for rr in range(2, 8):
        coeffs = sp.symbols(f"a0:{rr}")
        A = x**rr+sum(coeffs[i]*x**i for i in range(rr))
        z = -d/a
        H = sp.cancel(a**rr*(A.subs(x,z)+c))
        Hp = sp.diff(H,a)*ap+sp.diff(H,d)*dp+sp.diff(H,c)*cp
        det = -a*cp+sp.diff(A,x).subs(x,z)*(ap*z+dp)
        zero(f"resultant_derivative_r{rr}", a*Hp+a**rr*det-rr*ap*H)
        K = sp.symbols("K", nonzero=True)
        p = (x+dp/ap)**rr-K/(rr*ap)
        zero(f"exceptional_fibre_ode_r{rr}", (ap*x+dp)*sp.diff(p,x)-rr*ap*p-K)
        zero(f"exceptional_fibre_center_r{rr}",
             sp.expand(p).coeff(x,rr-1)-rr*dp/ap)

    # The exact Hamiltonian is crucial: retain all constant middle coefficients.
    for rr in range(2, 8):
        coeffs = sp.symbols(f"b1:{rr-1}")
        A = t**rr+sum(coeffs[i-1]*t**i for i in range(1,rr-1))
        Apr = sp.diff(A,t)
        for kk in (1,2):
            u = v**kk
            Ax, Au = A.subs(t,x), A.subs(t,u)
            primitive = sp.integrate(A,t)
            G = (rr+1)*(primitive.subs(t,x)-primitive.subs(t,u)-(x-u)*Au)
            Dx = -kk*v**(kk-1)*Apr.subs(t,u)*(x-u)
            Dv = -(Ax-Au)
            zero(f"exact_Hamiltonian_r{rr}_k{kk}",
                 Dx*sp.diff(G,x)+Dv*sp.diff(G,v))
            zero(f"Hamiltonian_monic_r{rr}_k{kk}", sp.expand(G).coeff(x,rr+1)-1)

    # Deliberate hypothesis mutation: y-dependent middle coefficients break
    # the naive exact-Hamiltonian reuse. They cannot be silently substituted.
    for rr in (3,4,5):
        A=t**rr+v*t
        u=v
        primitive=sp.integrate(A,t)
        G=(rr+1)*(primitive.subs(t,x)-primitive.subs(t,u)-(x-u)*A.subs(t,u))
        Dx=-sp.diff(A,t).subs(t,u)*(x-u)
        Dv=-(A.subs(t,x)-A.subs(t,u))
        record(f"mixed_middle_mutation_r{rr}",
               sp.expand(Dx*sp.diff(G,x)+Dv*sp.diff(G,v))!=0,
               "The separated-field Hamiltonian identity must fail after this mutation.")

    # Direct exact linear-algebra oracle for the first cofactor equation.
    # r=2,k=1 is deliberately NOT ruled out by this equation alone.
    for rr, kk, ll in [(r0,k0,l0) for r0 in range(2,7)
                       for k0 in (1,2) for l0 in (1,2)]:
        nn=(rr+1)*ll
        mm=nn+(rr+1)
        TT=t**(rr+1)-(rr+1)*t+rr
        UU=(t-1)*(t**rr-1)
        BB=kk*(nn-rr)+1
        degree=nn-rr+(1 if kk==1 else 0)
        coeffs=sp.symbols(f"z0:{degree+1}")
        R=sum(coeffs[i]*t**i for i in range(degree+1))
        eq=sp.Poly(sp.expand(kk*TT*sp.diff(R,t)+BB*(1-t**rr)*R
                            -nn*(TT-(nn+mm)*UU)*TT**(ll-1)),t)
        sol=sp.linsolve(eq.all_coeffs(),coeffs)
        expected_feasible=(rr==2 and kk==1)
        record(f"cofactor_oracle_r{rr}_k{kk}_ell{ll}",
               (sol != sp.EmptySet)==expected_feasible,
               "Low quadratic resonance must survive; all other tested equations are inconsistent.")

    # Independence used at k=1 fails for r=2, and holds for every r>=3.
    for rr in range(2,12):
        polys=[t**(rr+1)-(rr+1)*t+rr,(t-1)*(t**rr-1),(t-1)**2]
        matrix=sp.Matrix([[sp.expand(p).coeff(t,i) for p in polys]
                          for i in range(rr+2)])
        record(f"k1_independence_r{rr}",matrix.rank()==(2 if rr==2 else 3))

    # The low quadratic exceptional-fibre control passes the scalar identity
    # and fails the individual-equilibrium test: dropping that test is unsound.
    L,K,e,tau=sp.symbols("L K e tau", nonzero=True)
    alpha=-2*y+L
    dd=-2*y**2+L*y+e
    cc=-y**2+tau
    H=sp.expand(dd**2+cc*alpha**2)
    expected=(-4*e+4*tau)*y**2+(2*L*e-4*L*tau)*y+L**2*tau+e**2
    zero("quadratic_low_H",H-expected)
    H2=H.subs({tau:K/4,e:0})
    zero("quadratic_false_scalar_control",sp.diff(H2,y)+K*alpha)
    zero("quadratic_false_control_double_root",H2-K*(y-L/2)**2)
    zero("quadratic_false_control_dprime",sp.diff(dd,y).subs({y:L/2,e:0})+L)
    H1=H.subs(e,tau)
    G1=sp.diff(H1,y)+K*alpha
    zero("quadratic_degree_one_contradiction",
         G1-K/(L*tau)*H1+tau*(2*L**2+K)/L)

    # Actual Keller sources, with explicit two-sided inverses, attain every r.
    p,q=sp.symbols("p q")
    for rr in range(2,8):
        for ll in (1,2,3):
            P=x**rr+y
            Q=P**ll+x
            J=sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
            W=rr*P*sp.diff(Q,x)-rr*ll*sp.diff(P,x)*Q
            zero(f"Keller_positive_J_r{rr}_ell{ll}",J+1)
            zero(f"Keller_positive_W_r{rr}_ell{ll}",
                 W-rr*y-rr*(1-rr*ll)*x**rr)
            ix=q-p**ll
            iy=p-ix**rr
            zero(f"inverse_target_P_r{rr}_ell{ll}",ix**rr+iy-p)
            zero(f"inverse_target_Q_r{rr}_ell{ll}",(ix**rr+iy)**ll+ix-q)
            zero(f"inverse_source_x_r{rr}_ell{ll}",Q-P**ll-x)
            zero(f"inverse_source_y_r{rr}_ell{ll}",P-(Q-P**ll)**rr-y)

    # Same separated shape, but missing constant J: must not be excluded.
    for rr in (2,3,5):
        for ss in (2,3,4):
            P=x**rr+y**ss
            Q=P**2+x
            J=sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
            W=rr*P*sp.diff(Q,x)-2*rr*sp.diff(P,x)*Q
            zero(f"nonKeller_control_J_r{rr}_s{ss}",J+ss*y**(ss-1))
            zero(f"nonKeller_control_W_r{rr}_s{ss}",
                 W-rr*y**ss-rr*(1-2*rr)*x**rr)
            record(f"nonKeller_hypothesis_failure_r{rr}_s{ss}",sp.diff(J,y)!=0)

    # Even genuine monic Keller sources need not be separated in a chosen frame.
    for rr in (2,3,5):
        z=x+y**2
        P=z**rr+y
        Q=P**2+z
        J=sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
        W=rr*P*sp.diff(Q,x)-2*rr*sp.diff(P,x)*Q
        zero(f"mixed_Keller_J_r{rr}",J+1)
        zero(f"mixed_Keller_W_r{rr}",W-rr*y-rr*(1-2*rr)*z**rr)
        record(f"mixed_Keller_not_a_selector_r{rr}",sp.expand(sp.diff(W,x,y))!=0)

    # Resonance obstruction: only the linear eta coefficient contributes to X^j.
    X,eta,g,res=sp.symbols("X eta g res")
    for j in range(2,8):
        coeffs=sp.symbols("c0:7")
        f=coeffs[0]+coeffs[1]*X+coeffs[2]*eta+coeffs[3]*X**j+coeffs[4]*eta**2+coeffs[5]*X*eta+coeffs[6]*X**(j+1)
        op=X*sp.diff(f,X)+(j*eta-g*X**j)*sp.diff(f,eta)-j*f
        zero(f"resonance_linear_eta_j{j}",sp.expand(op).coeff(X,j).coeff(eta,0)+g*coeffs[2])


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=None)
    args=parser.parse_args()
    run()
    receipt={
        "status":"PASS",
        "scope":"Exact identity and hostile-control checks, not a proof or independent mathematical review.",
        "python":platform.python_version(),"sympy":sp.__version__,
        "checks_passed":len(CHECKS),
        "check_records_sha256":hashlib.sha256(
            json.dumps(CHECKS,sort_keys=True,separators=(",",":")).encode("utf-8")
        ).hexdigest(),
        "includes":["symbolic all-degree identities", "full separated resultant",
                    "exact Hamiltonian with every constant middle coefficient",
                    "mixed-coefficient hypothesis mutation", "cofactor linear systems",
                    "quadratic resonance and exceptional-fibre countercontrol",
                    "actual two-sided polynomial inverses", "non-Keller controls",
                    "mixed-W Keller controls", "triangular resonance test"],
    }
    if args.output:
        args.output.write_text(json.dumps(receipt,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(receipt,indent=2))
    return 0


if __name__=="__main__":
    sys.exit(main())
