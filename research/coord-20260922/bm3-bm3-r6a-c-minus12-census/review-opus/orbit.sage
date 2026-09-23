R.<t,s,m,k,l,X,Y> = QQ[]
p = t^4+(2*m-2*s^2)*t^2+4*s*m*t
q = t^6+(4*s*m-2*s^3+k/3)*t^3+(3*s^2*m-3*m^2-s*k/2)*t^2+m*k*t
sub = {t:l*t, s:l*s, m:l^2*m, k:l^3*k}
print("p scales l^4:", p.subs(sub) == l^4*p, " q scales l^6:", q.subs(sub) == l^6*q)
c = -12; S.<u> = QQ[]
print("orbit rep (1,c,6(1+c)) =", (1,c,6*(1+c)), " sample = l=1/2 image:", (1/2, c/4, 6*(1+c)/8))
