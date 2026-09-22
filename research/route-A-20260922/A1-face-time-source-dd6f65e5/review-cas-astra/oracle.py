#!/usr/bin/env python3
"""Exact source-bracket and time-form oracle; finite samples are scoped replay only."""
import argparse,json
import sympy as S
parser=argparse.ArgumentParser(); parser.add_argument('--json',action='store_true'); args=parser.parse_args()
s,t,z,T,h,r,tau,Z,x,y=S.symbols('s t z T h r tau Z x y')
F=S.Function('F'); P=F(s*t)-s
J=lambda a,b,x,y:S.expand(S.diff(a,x)*S.diff(b,y)-S.diff(a,y)*S.diff(b,x))
# A functional identity, valid for every polynomial F, derived on the original plane.
assert S.simplify(J(P,s*t,s,t)+s)==0
# Thus delta(z)=-s, and omega(delta)=-1 forces omega=dz/s.
rows=[]
for a in (2,3,5,8):
 p=(s*t)**a-s; ss=z**a-T; tt=z/ss
 # Ring identities (not merely the substitution P=T) certify generic inverses.
 assert S.cancel((s*t)**a-p-s)==0
 assert S.cancel(ss*tt-z)==0
 # Compute relative differential using the OTHER local frame -dt/P_s.
 omega=S.cancel(-S.diff(tt,z)/S.diff(p,s).subs({s:ss,t:tt},simultaneous=True))
 assert S.cancel(omega-1/(z**a-T))==0
 residue=S.cancel(S.limit(h*omega.subs({z:r+h,T:r**a}),h,0))
 assert S.cancel(residue-1/(a*r**(a-1)))==0 and residue!=0
 assert S.cancel(residue+1/(a*r**(a-1)))!=0 # sign mutation
 # At z=infinity the rational differential is -tau^(a-2)/(1-T*tau^a).
 infinity=S.cancel(omega.subs(z,1/tau)*(-1/tau**2))
 assert S.limit(infinity/tau**(a-2),tau,0)==-1
 rows.append({'family_a':a,'finite_residue':str(residue),'infinity_order':a-2})
# Independent test of the exact exponent from the original time differential,
# using superelliptic sources. These do not import the onset characterization.
for d in (2,3,5):
 p=y**d-x**d
 source_y=tau**-1*(1+T*tau**d)**S.Rational(1,d)
 omega=S.diff(tau**-1,tau)/S.diff(p,y).subs({x:tau**-1,y:source_y})
 lead=S.limit(omega/tau**(d-3),tau,0)
 assert lead==-S.Rational(1,d)
 rows.append({'source':'y^d-x^d','d':d,'infinity_order':d-3,'leading':str(lead)})
# Actual polynomial mate has a double time-form pole, outside ST.
for d in (3,5):
 p=x+y**d; q=y
 assert J(p,q,x,y)==1
 # On its original generic source y=1/tau, x=T-tau^-d.
 omega=S.cancel(S.diff(T-tau**-d,tau)/(d*tau**(-(d-1))))
 assert omega==tau**-2
 assert S.cancel(-S.diff(1/tau,tau)-omega)==0
 rows.append({'source':'x+y^d','d':d,'infinity_order':-2})
# Rational-mate control, tested in (s,k) coordinates with source volume s^-2 ds dk.
k=S.symbols('k'); p=s*k*(3*k-2); q=(k-1)/(s*s*(3*k-2)**2)
assert S.cancel(s*s*J(p,q,s,k)-1)==0
assert S.cancel(s*s*J(p,q*(3*k-2),s,k)-1)!=0
print('PASS: functional source identity, alternate time frame, equality and strict-pole boundaries, actual polynomial/rational mate controls')
if args.json: print(json.dumps(rows,indent=2))
