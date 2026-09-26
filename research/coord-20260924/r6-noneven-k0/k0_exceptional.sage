R.<h,v,x,y,t>=QQ[]
H=load('research/coord-20260924/r6-next-i2-carrier/H.sobj')
h,v,x,y,t=H.parent().gens()
vK=(4*h^3+126*h)/27
H0=H.subs({v:vK})
fac=H0.factor()
print('factor unit:',fac.unit())
print('factor terms:',list(fac))
C=list(fac)[-1][0]
Lm=8*h+3*x+3; Lp=-8*h+3*x+3; Lf=h^4-6*h^2+3*x
print('C deg/lead:',C.degree(x),C.coefficient({x:3}).factor())
print('disc C:',C.discriminant(x).factor())
for n,L in [('Lm',Lm),('Lp',Lp),('Lf',Lf)]:
    print('Res(C,%s):'%n,C.resultant(L,x).factor())
print('Res lines:',[A.resultant(B,x).factor() for A,B in [(Lm,Lp),(Lm,Lf),(Lp,Lf)]])
# Exact rational exceptional samples tied to rational factors.
for name,h0 in [('3/2',QQ(3)/2),('-3/2',-QQ(3)/2),('27/7',QQ(27)/7),('-27/7',-QQ(27)/7),('3/7',QQ(3)/7),('-3/7',-QQ(3)/7)]:
    print('sample',name,'C factor:',C(h=h0).factor(),'crit roots:',[L(h=h0) for L in [Lm,Lp,Lf]])
