import sympy as S

s, t = S.symbols('s t')
p = t**4 + t**3 - t + S.Rational(31, 64)
q = (t**6 + S.Rational(3, 2)*t**5 + S.Rational(3, 8)*t**4
     - S.Rational(25, 16)*t**3 + t/S.Integer(16))
r = -4*(876*t**2 + 1713*t + 1052)/2641
v = -3*(7008*t**4 + 17208*t**3 + 14392*t**2 - 571*t - 3872)/10564


def choose_linear_solution(equations, variables):
    solutions = S.linsolve(equations, variables)
    assert solutions != S.EmptySet and len(solutions) == 1
    values = list(solutions)[0]
    free = set().union(*(z.free_symbols for z in values)) & set(variables)
    return dict(zip(variables, (z.subs({x: 0 for x in free}) for z in values)))


# Second transverse jets jointly enforce J1 and every power-support row in W2.
u_coeff, v_coeff = S.symbols('u0:8'), S.symbols('v0:8')
U = sum(u_coeff[i]*t**i for i in range(8))
V = sum(v_coeff[i]*t**i for i in range(8))
J1 = S.Poly(S.expand(2*U*S.diff(q,t)-2*S.diff(p,t)*V
                      + r*S.diff(v,t)-S.diff(r,t)*v), t)
W2 = S.Poly(S.expand(v**2+2*q*V-3*p*r**2-3*p**2*U), t)
uv_solution = choose_linear_solution(
    J1.all_coeffs() + [W2.coeff_monomial(t**j) for j in range(9, 19)],
    list(u_coeff)+list(v_coeff))
U, V = S.expand(U.subs(uv_solution)), S.expand(V.subs(uv_solution))

# Third jets enforce J2 and every power-support row in W3.
a_coeff, b_coeff = S.symbols('a0:13'), S.symbols('b0:13')
A = sum(a_coeff[i]*t**i for i in range(13))
B = sum(b_coeff[i]*t**i for i in range(13))
Pjet, Qjet = p+s*r+s**2*U+s**3*(t*r+A), q+s*v+s**2*V+s**3*(t*v+B)
J2 = S.Poly(S.expand(S.diff(Pjet,s)*S.diff(Qjet,t)
                     - S.diff(Pjet,t)*S.diff(Qjet,s)-1).coeff(s,2), t)
W3 = S.Poly(S.expand(Qjet**2-Pjet**3).coeff(s,3), t)
ab_solution = choose_linear_solution(
    J2.all_coeffs() + [W3.coeff_monomial(t**j) for j in range(9, 21)],
    list(a_coeff)+list(b_coeff))
A, B = S.expand(A.subs(ab_solution)), S.expand(B.subs(ab_solution))

# Fourth jets enforce the next Jacobian and power-support rows.
g_coeff, h_coeff = S.symbols('g0:13'), S.symbols('h0:13')
C = sum(g_coeff[i]*t**i for i in range(13))
D = sum(h_coeff[i]*t**i for i in range(13))
Pjet = (p+s*r+s**2*U+s**3*(t*r+A)+s**4*(2*t*U+C))
Qjet = (q+s*v+s**2*V+s**3*(t*v+B)+s**4*(2*t*V+D))
J3 = S.Poly(S.expand(S.diff(Pjet,s)*S.diff(Qjet,t)
                     - S.diff(Pjet,t)*S.diff(Qjet,s)-1).coeff(s,3), t)
W4 = S.Poly(S.expand(Qjet**2-Pjet**3).coeff(s,4), t)
cd_solution = choose_linear_solution(
    J3.all_coeffs() + [W4.coeff_monomial(t**j) for j in range(9, 25)],
    list(g_coeff)+list(h_coeff))
C, D = S.expand(C.subs(cd_solution)), S.expand(D.subs(cd_solution))

# Fifth jets enforce the next Jacobian and power-support rows.
e_coeff, f_coeff = S.symbols('e0:13'), S.symbols('f0:13')
E = sum(e_coeff[i]*t**i for i in range(13))
F = sum(f_coeff[i]*t**i for i in range(13))
Pjet = (p+s*r+s**2*U+s**3*(t*r+A)+s**4*(2*t*U+C)
        + s**5*(3*t*A+E))
Qjet = (q+s*v+s**2*V+s**3*(t*v+B)+s**4*(2*t*V+D)
        + s**5*(3*t*B+F))
J4 = S.Poly(S.expand(S.diff(Pjet,s)*S.diff(Qjet,t)
                     - S.diff(Pjet,t)*S.diff(Qjet,s)-1).coeff(s,4), t)
W5 = S.Poly(S.expand(Qjet**2-Pjet**3).coeff(s,5), t)
ef_solution = choose_linear_solution(
    J4.all_coeffs() + [W5.coeff_monomial(t**j) for j in range(9, 25)],
    list(e_coeff)+list(f_coeff))
E, F = S.expand(E.subs(ef_solution)), S.expand(F.subs(ef_solution))

# Realize the passing finite prefix in I=C[t,st,s^2*t,c], c=s+s^3*t.
c = s+s**3*t
P = S.expand(p+c*r+s**6*t**12+c**2*U+c**3*A+c**4*C+c**5*E)
Q = S.expand(q+c*v+s**9*t**18+c**2*V+c**3*B+c**4*D+c**5*F)
J = S.Poly(S.expand(S.diff(P,s)*S.diff(Q,t)-S.diff(P,t)*S.diff(Q,s)-1),s,t)
W = S.Poly(S.expand(Q**2-P**3),s,t)

assert P.subs(s,0) == p and Q.subs(s,0) == q
assert p.subs(t,1) == p.subs(t,-1) == S.Rational(95,64)
assert q.subs(t,1) == q.subs(t,-1) == S.Rational(11,8)
assert S.Poly(P,t).degree() == 12 and S.Poly(Q,t).degree() == 18
assert S.Poly(P,t).coeff_monomial(t**12) == s**6
assert S.Poly(Q,t).coeff_monomial(t**18) == s**9
for i in range(5):
    Ji = S.Poly(J.as_expr().coeff(s,i), t)
    assert Ji.is_zero
for i in range(6):
    Wi = S.Poly(W.as_expr().coeff(s,i), t)
    assert Wi.degree() <= 8

# Membership certificates: p,q,U,V,A,B are in C[t]; all c-terms lie in (c);
# s^6*t^12=(s^2*t)^3*t^9 and s^9*t^18=(s^2*t)^4*(s*t)*t^13.
assert S.expand(r*S.diff(q,t)-S.diff(p,t)*v) == 1
print('PASS: collision endpoints; exact J=1 on s=0; J rows s^0..s^4;')
print('      all power support rows s^0..s^5; full literal-I membership; deg_t(P,Q)=(12,18).')

# Test every row-six repair with the preceding jets fixed. The prescribed leading
# coefficient [s^6*t^12]P=1 forces deg(G)<=11; deg_t(Q)=18 and [s^i*t^18]Q=s^9
# force deg(H)<=17 at s^6. The unknowns therefore cover all degree-compatible
# order-six changes, while retaining the exact simple-root leading profile.
g6, h6 = S.symbols('g6_0:12'), S.symbols('h6_0:18')
G = sum(g6[i]*t**i for i in range(12))
H = sum(h6[i]*t**i for i in range(18))
Pjet = (p+s*r+s**2*U+s**3*(t*r+A)+s**4*(2*t*U+C)
        +s**5*(3*t*A+E)+s**6*(t**2*U+4*t*C+G+t**12))
Qjet = (q+s*v+s**2*V+s**3*(t*v+B)+s**4*(2*t*V+D)
        +s**5*(3*t*B+F)+s**6*(t**2*V+4*t*D+H))
J5 = S.Poly(S.expand(S.diff(Pjet,s)*S.diff(Qjet,t)
                     -S.diff(Pjet,t)*S.diff(Qjet,s)-1).coeff(s,5), t)
W6 = S.Poly(S.expand(Qjet**2-Pjet**3).coeff(s,6), t)
equations = J5.all_coeffs() + [W6.coeff_monomial(t**j) for j in range(9,24)]
variables = list(g6)+list(h6)
matrix, rhs = S.linear_eq_to_matrix(equations, variables)
rank, augmented_rank = matrix.rank(), matrix.row_join(rhs).rank()
assert (rank, augmented_rank) == (27, 28)
print('PASS: order-six repair obstruction, exact matrix ranks:', rank, augmented_rank)
