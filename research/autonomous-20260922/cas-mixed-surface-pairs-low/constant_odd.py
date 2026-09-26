import sympy as s,json
from pathlib import Path
x,w,b=s.symbols('x w b')
E=x-4*w*w-3*x**3*w**3
Fw=2*w+3*x**3*w*w
Q=(1+4*x*x*w)*Fw**2-4*b*b*x**4
R=s.factor(s.resultant(E,Q,w))
print('resultant_w=',R,flush=True)
P=s.cancel(R/(9*x**10))
assert s.Poly(P,x).degree()==19 and s.Poly(P,x).LC()==5184 and P.subs(x,0)==-1024
assert s.Poly(E,w).LC()==-3*x**3 and s.Poly(Q,w).LC()==36*x**8
# Independent ordinary-plane differential reconstruction in rational chart (x,z).
z=s.symbols('z'); wz=(z*z-1)/(4*x*x)
F=wz*wz+x+x**3*wz**3+b*z
# Derivatives agree with hand-derived equations after eliminating z².
red=lambda f:s.rem(s.Poly(s.together(f).as_numer_denom()[0],z),s.Poly(z*z-1-4*x*x*w,z)).as_expr()
Fx=1+3*x*x*w**3
assert red(s.diff(F,x)-(Fx-2*w*(2*w+3*x**3*w*w)/x))==0
assert red(s.diff(F,z)-(b+z*(2*w+3*x**3*w*w)/(2*x*x)))==0
Path(__file__).with_name('constant-odd-results.json').write_text(json.dumps({'E':str(E),'Q':str(Q),'resultant':str(R),'P':str(P),'degree':19,'leading_coefficient':5184,'constant_coefficient':-1024},indent=2)+'\n')
print('PASS degree, endpoint coefficients, finite common-root guard, independent rational-chart derivatives')
