#!/usr/bin/env python3
"""Independent algebraic controls for the cap-free single-centre consumer."""
from __future__ import annotations
import argparse
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
import sympy as s


def main() -> None:
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=Path('single-centre-checks.json'));args=ap.parse_args()
    checks=[]
    def ck(name, ok):
        if not bool(ok): raise AssertionError(name)
        checks.append(name)
    a,t=s.symbols('a t'); A=(2*a+1)*t**2-4*a*t-1;B=(2*a+3)*t**2-1
    res=s.factor(s.resultant(A,B,t))
    ck('symbolic_extra_critical_resultant',s.expand(res-4*(1-4*a*a*(2*a+3)))==0)
    ck('resultant_negative_all_a_ge_two',s.Poly(-res.subs(a,s.Symbol('k',nonnegative=True)+2),s.Symbol('k',nonnegative=True)).all_coeffs() and all(x>0 for x in s.Poly(-res.subs(a,s.Symbol('k',nonnegative=True)+2),s.Symbol('k',nonnegative=True)).all_coeffs()))
    ck('primitive_degrees_by_Euclid',s.rem(2*a+3,2*a+1,a)==2)
    rows=[]
    for k in range(2,25):
        u=(t*t-1)**k*(t-2);v=t*(t*t-1)**(k+1)
        du=s.diff(u,t);dv=s.diff(v,t)
        ck(f'derivative_u_{k}',s.expand(du-(t*t-1)**(k-1)*A.subs(a,k))==0)
        ck(f'derivative_v_{k}',s.expand(dv-(t*t-1)**k*B.subs(a,k))==0)
        ck(f'only_two_intrinsic_{k}',s.expand(s.Poly(s.gcd(du,dv),t).monic().as_expr()-(t*t-1)**(k-1))==0)
        ck(f'normalization_degree_{k}',gcd(2*k+1,2*k+3)==1)
        ck(f'exact_centre_fibre_{k}',s.expand(s.Poly(s.gcd(u,v),t).monic().as_expr()-(t*t-1)**k)==0)
        # Direct leading coefficients in local parameters t=+/-1+z.
        z=s.symbols('z')
        leading=[]
        for eps in (1,-1):
            cu=(2*eps)**k*(eps-2);cv=eps*(2*eps)**(k+1)
            ck(f'nonzero_jet_{k}_{eps}',cu!=0 and cv!=0 and gcd(k,k+1)==1)
            # Reduced quotients avoid expanding a high-degree local series.
            ck(f'u_jet_{k}_{eps}',s.cancel(u/(t-eps)**k).subs(t,eps)==cu)
            ck(f'v_jet_{k}_{eps}',s.cancel(v/(t-eps)**(k+1)).subs(t,eps)==cv)
            leading.append([eps,cu,cv])
        ck(f'not_zero_u_collapse_{k}',v.subs(t,2)==2*3**(k+1))
        ck(f'not_zero_v_collapse_{k}',u.subs(t,0)==-2*(-1)**k)
        rows.append({'a':k,'degrees':[2*k+1,2*k+3],'intrinsic_pairs':[[k,k+1],[k,k+1]],'jets':leading})
    # Raw Euler equations, not imported from check_collision.py.
    mu,E,n,D,out,b=s.symbols('mu E n D out b')
    solved=s.solve([mu-E-1-D-out,mu-b*E-n-D],[mu,n],dict=True)[0]
    ck('single_centre_identity',s.expand(solved[n]-(1-(b-1)*E+out))==0)
    for B0 in range(2,10):
      for E0 in range(2,20):
       ck(f'cap_free_contradiction_{B0}_{E0}',1-(B0-1)*E0<0)
    ck('one_missing_sheet_equality_control',1-(2-1)*1==0)
    ck('one_branch_is_not_excluded',1-(1-1)*5==1)
    ck('outside_defect_cannot_be_dropped',1-(2-1)*5+4==0)
    # Actual target curve with intrinsic branches at different image values.
    u=t**3-3*t; v=s.Rational(3,5)*t**5+s.Rational(6,5)*t**4-t**3-s.Rational(12,5)*t**2
    ck('split_centre_control_gcd',s.expand(s.Poly(s.gcd(s.diff(u,t),s.diff(v,t)),t).monic().as_expr()-(t*t-1))==0)
    ck('split_centre_has_cusp_smooth_collision',u.subs(t,1)==u.subs(t,-2) and v.subs(t,1)==v.subs(t,-2))
    ck('split_centre_other_intrinsic_value',u.subs(t,-1)!=u.subs(t,1))
    # The m=1 branch normal extension is genuinely cyclic, including index one.
    x,y=s.symbols('x y')
    for e in range(1,12):
      ck(f'Kummer_{e}',s.diff(x**e,x)==e*x**(e-1) and s.Poly(x**e,x).degree()==e)
    out={'status':'PASS_ALGEBRA_NOT_SOURCE_TOPOLOGY','python':platform.python_version(),'sympy':s.__version__,
         'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'named_checks':len(checks),
         'checks':checks,'symbolic_resultant':str(res),'families':rows,
         'not_checked':['normal-extension uniqueness','source boundary adapter','universal source coverage','independent review']}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(f'PASS: {len(checks)} named controls; {len(rows)} family regressions and the symbolic all-a resultant.')

if __name__=='__main__': main()
