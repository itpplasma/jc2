R.<h,v,x,y,t>=QQ[]
H=load('research/coord-20260924/r6-next-i2-carrier/H.sobj')
h,v,x,y,t=H.parent().gens()
vK=(4*h^3+126*h)/27
H0=H.subs({v:vK})
Lm=8*h+3*x+3
Lp=-8*h+3*x+3
Lf=h^4-6*h^2+3*x
N0=Lm*Lp*Lf*H0
print('K0 H x degree, lead coefficient:',H0.degree(x),H0.coefficient({x:H0.degree(x)}).factor())
print('K0 H factorization:',H0.factor())
print('gcd(H, critical lines):',H0.gcd(Lm*Lp*Lf).factor())
print('disc_x(H) factorization:',H0.discriminant(x).factor())
print('disc_x(N) degree/leading:',N0.discriminant(x).degree(h),N0.discriminant(x).leading_coefficient().factor())
print('disc_x(N) factorization:',N0.discriminant(x).factor())
print('anchor specialization agrees with cubic H:',H0(h=QQ(1)/2).factor())
save(H0,'research/coord-20260924/r6-noneven-k0/H-K0.sobj')
save(N0,'research/coord-20260924/r6-noneven-k0/N-K0.sobj')
