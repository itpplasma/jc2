"""Exact polynomial checks, not a topological or Keller-source certificate."""
import sympy as S
t,a,x,y,w=S.symbols('t a x y w')
p=t**4+a*t
q=t**6+S.Rational(3,2)*a*t**3
u=t**3
U=8*q**2+6*a**2*q-8*p**3
assert S.expand(U-a**3*u)==0
assert S.expand(p**3-q**2-S.Rational(3,4)*a**2*q
                +S.Rational(1,8)*a**3*u)==0
W=S.diff(p,t)*S.diff(q,t,2)-S.diff(q,t)*S.diff(p,t,2)
expected=3*t*(16*t**6+4*a*t**3+3*a**2)
assert S.expand(W-expected)==0
domain=S.QQ.frac_field(a)
assert S.gcd(S.Poly(S.diff(p,t),t,domain=domain),
             S.Poly(S.diff(q,t),t,domain=domain)).degree()==0
assert S.gcd(S.Poly(W,t,domain=domain),
             S.Poly(S.diff(W,t),t,domain=domain)).degree()==0
V=8*y**2+6*a**2*y-8*x**3
H=(2*V**2+3*a**4*V-2*a**6*y)/128
assert S.expand(H.subs({x:p,y:q},simultaneous=True))==0
resultant=S.resultant(p-x,q-y,t)
assert S.expand(resultant-H)==0
assert S.Poly(H,y).LC()==1 and S.degree(H,y)==4
disc=S.factor(S.discriminant(H.subs(a,1),y))
ratio=S.cancel(disc/(x**6*(256*x**3+27)))
assert not ratio.free_symbols and ratio!=0
series=S.series(w**-6+S.Rational(3,2)*a*w**-3
                -w**-6*(1+a*w**3)**S.Rational(3,2),w,0,7).removeO()
assert series.coeff(w,0)==-S.Rational(3,8)*a**2
assert series.coeff(w,3)==S.Rational(1,16)*a**3
assert S.rem(W-45*a**2*t,t**3+a,t)==0
# Mutations / exact excluded wall.
badq=t**6+a*t**3
assert S.expand(8*badq**2+6*a**2*badq-8*p**3-a**3*u)!=0
assert S.gcd(S.diff(p.subs(a,0),t),S.diff(q.subs(a,0),t))!=1
print('PASS: primitive inverse identity; exact monic reduced-equation candidate')
print('PASS over Q(a), a!=0: immersion; squarefree flex Wronskian')
print('PASS: deepest-level expansion and nonflex triple branches')
print('disc_y at a=1 =',disc)
print('PASS: wrong coefficient rejected; a=0 nonbirational wall detected')
print('Scope: algebra only; real corridor and based local surjection require proof')
