R.<h,t>=QQ[]
v=(4*h^3+126*h)/27
p=t^4-4*h/3*t^3-2*t^2+4*h*t
q=t^6-2*h*t^5+(-3+2*h^2/3)*t^4+(v+10*h/3)*t^3+(3-4*h^2/3)*t^2-3*v*t
r=q^2-p^3
for j in range(9,3,-1):
    c=r.coefficient({t:j})
    print('coeff t^%d:'%j,c if c==0 else c.factor())
print('degree-8 drop polynomial:',r.coefficient({t:8}).numerator().factor())
print('degree-7 coefficient modulo degree-8 drop:',r.coefficient({t:7}).factor())
