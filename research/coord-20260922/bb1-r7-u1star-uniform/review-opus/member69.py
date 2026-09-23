# Reviewer exact check of the (6,9) member and of the critical-value count (sympy, exact).
import sympy as sp
x, u = sp.symbols('x u')
A = 4*x**3 - 4*x; B = u**3 - 2*u
T = sp.expand(B.subs(u, -A))
g0 = sp.expand(x - T)
print("g(x,0) factor:", sp.factor(g0))
Q = 8*x**4 - 12*x**2 + 3
print("x-T == c*x*Q^2 :", sp.simplify(g0 - sp.LC(g0, x)/64*x*Q**2) == 0, "c=", sp.LC(g0,x)/64)
print("disc Q != 0:", sp.discriminant(Q, x) != 0, " Q(0)=", Q.subs(x, 0))
# multiplier at each root of Q is exactly 1 and T'' != 0 there (order exactly 2)
Tp = sp.diff(T, x); Tpp = sp.diff(T, x, 2)
print("Q | T'-1 :", sp.rem(sp.expand(Tp - 1), Q, x) == 0, " gcd(Q,T''):", sp.gcd(Q, sp.expand(Tpp)))
# distinct finite critical values of T: resultant of T'(x) and c - T(x)
c = sp.symbols('c')
R = sp.resultant(sp.expand(Tp), sp.expand(c - T), x)
Rs = sp.sqf_part(sp.Poly(R, c))
print("distinct critical values: deg sqf(res) =", Rs.degree(), " bound k+m-2 =", 4)
