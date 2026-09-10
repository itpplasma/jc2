import json
import sympy as s
x,y,U,V=s.symbols('x y U V')
H=2*y+x*y*y
P=H*H+1+x*y
Q=H**3+s.Rational(3,2)*(1+x*y)*H+s.Rational(3,8)*x
D=4*V**2-(U-1)*(2*U+1)**2
E=8*x*y**3+24*y*y+9
J=s.factor(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))
assert J==-3*x/8
pull=s.factor(D.subs({U:P,V:Q}))
assert pull==x*x*E/16
assert s.gcd(8*y**3,24*y*y+9)==1
P0,Q0=s.expand(P.subs(x,0)),s.expand(Q.subs(x,0))
assert s.diff(P0,y)!=0
assert s.cancel(2*Q0/(2*P0+1))==2*y
xe=-(24*y*y+9)/(8*y**3)
Pe,Qe=s.factor(P.subs(x,xe)),s.factor(Q.subs(x,xe))
assert s.cancel(D.subs({U:Pe,V:Qe}))==0
assert s.diff(Pe,y)!=0
assert s.factor(E.subs(x,0))!=0
assert s.cancel(J.subs(x,xe))!=0
print(json.dumps(dict(jacobian=str(J),pullback=str(pull),
                     exceptional_image=[str(P0),str(Q0)],
                     extra_divisor_image=[str(Pe),str(Qe)],
                     multiplicities=dict(exceptional_line=2,extra_divisor=1),
                     conclusion='No rational target-only repair can have nonzero constant Jacobian.'),indent=2))
