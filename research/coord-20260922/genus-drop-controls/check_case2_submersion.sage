print("=== Case 2: u = x*(x*y-1)^2 + x  =  x*((xy-1)^2+1) ===")
R.<x,y> = QQ[]
u = x*(x*y-1)^2 + x
print("u expanded =", u)
ux, uy = u.derivative(x), u.derivative(y)
print("u_x =", ux)
print("u_y =", uy)
crit = R.ideal(ux, uy)
print("finite critical ideal dim (-1=empty):", crit.dimension())
if crit.dimension() >= 0:
    print("primary decomposition of critical locus:")
    for I in crit.radical().primary_decomposition():
        print("  ", I)
