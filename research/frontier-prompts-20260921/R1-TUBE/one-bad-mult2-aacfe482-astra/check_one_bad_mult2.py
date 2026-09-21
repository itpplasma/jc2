#!/usr/bin/env python3
import json
from math import gcd
import sympy as sp

t,u,b,sig,pi=sp.symbols('t u b sig pi')
checks=[]
def ck(name, cond, value=None):
    if cond is not True and cond != True:
        raise AssertionError(f'{name}: {value!r}')
    checks.append(name)

pairs=[]
for p in range(2,80):
    for q in range(p+1,160):
        if gcd(p,q)!=1: continue
        D=2*(p+q)-p*q
        if D>0 and 2%D==0:
            k=2//D
            if k>0:
                pairs.append((p,q,k,D))
ck('degree_pair_scan', pairs==[(3,4,1,2),(3,5,2,1)], pairs)

p = t**3+t**2
A=sp.cancel((p-p.subs(t,u))/(t-u))
A_sym=sp.expand(sig**2-pi+sig)
ck('p_divided_difference', sp.expand(A.subs(u, sig-t) - A_sym.subs(pi,t*(sig-t)))==0)

q4=t**4
B4=sp.cancel((q4-q4.subs(t,u))/(t-u))
res4=sp.factor(sp.resultant(A, B4, u))
checks.append('q4_resultant_recorded')
loc4=sp.expand(q4-p**2)
ck('q4_A4_lead', sp.Poly(loc4,t).terms()[-1][0][0] >= 5 and sp.expand(loc4/t**5).subs(t,0)==-2, loc4)
x_sig=-sig*(sig+1)**2
ck('q4_node_x', sp.expand(x_sig.subs(sig,-2))==2)

q5=t**5+b*t**4
B5=sp.cancel((q5-q5.subs(t,u))/(t-u))
Q=sp.expand(sig**2+(b+1)*sig+(2*b-1))
B5_reduced=-sig**2*Q
checks.append('q5_offdiag_formula_symbolic')
expr=sp.expand(B5.subs(u,sig-t)-B5_reduced)
rem=sp.rem(sp.Poly(expr,t),sp.Poly(t**2-sig*t+(sig**2+sig),t)).as_expr()
ck('q5_offdiag_formula', sp.expand(rem)==0, sp.factor(rem))

loc=sp.expand(q5-b*p**2)
ck('q5_local_formula', sp.expand(loc-((1-2*b)*t**5-b*t**6))==0, loc)
locA6=sp.expand(loc.subs(b,sp.Rational(1,2))+sp.Rational(1,2)*p**3)
ck('q5_A6_lead', sp.expand(locA6/t**7).subs(t,0)==sp.Rational(3,2), locA6)

disc=sp.factor(sp.discriminant(Q,sig))
ck('Q_discriminant', disc==(b-1)*(b-5), disc)
foldQ=sp.factor(Q.subs(sig,sp.Rational(-4,3)))
ck('extra_fold_parameter', sp.solve(sp.Eq(foldQ,0),b)==[sp.Rational(5,6)], foldQ)
ck('A6_parameter', sp.solve(sp.Eq(1-2*b,0),b)==[sp.Rational(1,2)])

S=-(b+1); P=2*b-1
xdiffq=sp.expand(-(S**2-P)-2*S-1)
ck('node_x_separation', sp.factor(xdiffq)==-(b-1)**2, xdiffq)

xnode=sp.simplify(x_sig.subs(sig,sp.Rational(-3,2)))
ck('A6_node_x', xnode==sp.Rational(3,8), xnode)
ck('A6_corridor_node_free', xnode>sp.Rational(4,27))

q0=t**5
ck('seed_derivative_nonnegative', sp.factor(sp.diff(q0,t))==5*t**4)
pprime=sp.factor(sp.diff(p,t))
ck('pprime', pprime==t*(3*t+2), pprime)
ck('fold_x', sp.simplify(p.subs(t,sp.Rational(-2,3)))==sp.Rational(4,27))

Qhalf=sp.factor(Q.subs(b,sp.Rational(1,2)))
ck('A6_Q_factor', Qhalf==sig*(2*sig+3)/2, Qhalf)

regular_controls=[]
for Aint in range(2,30):
  for Bint in range(Aint+1,30):
    if gcd(Aint,Bint)!=1: continue
    L=2*Aint*Bint-Aint-Bint
    for n in range(1,30):
      D0=Aint*Bint*n-2*L
      if D0<=0: continue
      for alpha in range(1,20):
        if n==alpha*D0+2:
          z=sp.symbols('z')
          roots=sp.solve(sp.Eq(z**2-L*z+Aint*Bint*n,0),z)
          ints=[r for r in roots if r.is_integer is True]
          if len(ints)==2 and min(ints)>=2:
            regular_controls.append((Aint,Bint,n,alpha,L,ints))
ck('regular_cap_no_small_solution', regular_controls==[], regular_controls)

out={
 'status':'PASS',
 'checks':checks,
 'check_count':len(checks),
 'degree_pairs':pairs,
 'q4_resultant':str(res4),
 'q5_Q':str(Q),
 'q5_Q_discriminant':str(disc),
 'A6_node_x':str(xnode),
 'fold_x':'4/27',
 'scope':'Exact algebra/arithmetic controls only; local-cover and topological theorems are paper arguments.'
}
print(json.dumps(out,indent=2,sort_keys=True))
