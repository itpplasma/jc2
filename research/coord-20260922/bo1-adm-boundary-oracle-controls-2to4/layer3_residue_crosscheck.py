import sympy as sp
w = sp.symbols("w")
B = w**3+1
r=sp.Rational(6)
a = B**6*(B-1)**4
b = -B**3*(B-1)**3*(B+3)/2
d = B**2*(B-1)**2
u = B*w**2
# Independently solve the forward-series substitution equations.
W, v1, v2, v3_symbol = sp.symbols("W v1 v2 v3_symbol")
p1, p2, U = sp.symbols("p1 p2 U")
t_series = v1*W + v2*W**2 + v3_symbol*W**3
forward = U + U*p1*t_series/6 + U*(p2/6-5*p1**2/72)*t_series**2
residual = sp.Poly(sp.expand(t_series-W*forward), W)
solution = sp.solve([residual.coeff_monomial(W**k) for k in (1,2,3)],
                    (v1,v2,v3_symbol), dict=True)[0]
assert sp.simplify(solution[v3_symbol]-U**3*(p2/6-p1**2/24)) == 0
v3 = solution[v3_symbol].subs({U:u,p1:b/a,p2:d/a})
omega3_w = sp.simplify(v3/B*3*w**2)

# independent route: Laurent series around w=-1 via shift eps=w+1
eps = sp.symbols("eps")
expr = omega3_w.subs(w, eps-1)
ser = sp.series(expr, eps, 0, 3)
print("series around w=-1:", ser)

assert sp.expand(ser.removeO()).coeff(eps,-1) == 0
