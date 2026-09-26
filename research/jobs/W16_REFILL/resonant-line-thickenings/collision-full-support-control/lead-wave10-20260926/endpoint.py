import sympy as S

t = S.symbols('t')
p = t**4 + t**3 - t + S.Rational(31, 64)
q = (t**6 + S.Rational(3, 2)*t**5 + S.Rational(3, 8)*t**4
     - S.Rational(25, 16)*t**3 + t/S.Integer(16))
l = S.symbols('l0:10')
lam = sum(l[i]*t**i for i in range(10))
r0 = -4*(876*t**2 + 1713*t + 1052)/2641
v0 = -3*(7008*t**4 + 17208*t**3 + 14392*t**2 - 571*t - 3872)/10564
r, v = r0 + lam*S.diff(p,t), v0 + lam*S.diff(q,t)
tau1, tau2 = S.symbols('tau1 tau2')
E1 = r.subs(t,1)-r.subs(t,-1)+S.diff(p,t).subs(t,1)*tau1-S.diff(p,t).subs(t,-1)*tau2
E2 = v.subs(t,1)-v.subs(t,-1)+S.diff(q,t).subs(t,1)*tau1-S.diff(q,t).subs(t,-1)*tau2
D = S.det(S.Matrix([[S.diff(p,t).subs(t,1), S.diff(p,t).subs(t,-1)],
                    [S.diff(q,t).subs(t,1), S.diff(q,t).subs(t,-1)]]))
assert D == -7
sol = S.solve([E1,E2], [tau1,tau2], dict=True)[0]
assert sol[tau1].subs({x:0 for x in l}) == S.Rational(13470,18487)
assert sol[tau2].subs({x:0 for x in l}) == S.Rational(7554,18487)
print('det(V1,V2)=',D)
print('E1=',S.factor(E1))
print('E2=',S.factor(E2))
print('tau1=',S.factor(sol[tau1]))
print('tau2=',S.factor(sol[tau2]))
