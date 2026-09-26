import sympy as S

s, t, t1, t2 = S.symbols('s t t1 t2')
p = t**4 + t**3 - t + S.Rational(31, 64)
q = (t**6 + S.Rational(3, 2)*t**5 + S.Rational(3, 8)*t**4
     - S.Rational(25, 16)*t**3 + t/S.Integer(16))
assert p.subs(t, 1) == p.subs(t, -1) == S.Rational(95, 64)
assert q.subs(t, 1) == q.subs(t, -1) == S.Rational(11, 8)
endpoint_matrix = S.Matrix([
    [S.diff(p, t).subs(t, 1), -S.diff(p, t).subs(t, -1)],
    [S.diff(q, t).subs(t, 1), -S.diff(q, t).subs(t, -1)],
])
assert endpoint_matrix == S.Matrix([[6, 2], [S.Rational(83, 8), S.Rational(37, 8)]])
assert endpoint_matrix.det() == 7
F = (p.subs(t, t1) - p.subs(t, t2))/(t1-t2)
G = (q.subs(t, t1) - q.subs(t, t2))/(t1-t2)
quotient_matrix = S.Matrix([[S.diff(F, t1), S.diff(F, t2)],
                            [S.diff(G, t1), S.diff(G, t2)]])
assert quotient_matrix.subs({t1: 1, t2: -1}) == S.Matrix([
    [3, 1], [S.Rational(83, 16), S.Rational(37, 16)]])
assert quotient_matrix.subs({t1: 1, t2: -1}).det() == S.Rational(7, 4)
print('PASS: collision endpoints; raw endpoint determinant=7; divided-difference determinant=7/4.')
