R.<s,a1,b1,e1,x,u> = QQ[]
A = x^3+a1*x
B = u^3+b1*u
E = s^3+e1*s
xs = s+B.subs(u=E)
ys = A.subs(x=xs)+E
print("deg x(s) in s:", xs.degree(s))
print("deg y(s) in s:", ys.degree(s))
print("y odd check y(s)+y(-s):", (ys+ys.subs(s=-s)).is_zero())
