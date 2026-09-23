# Second engine for the j=15 example: birationality and a degree-5 element of C[p,q].
R.<s,t> = QQ[]
pp = lambda z: z^4 + z
qq = lambda z: z^10 + 5/2*z^7 + 15/8*z^4 + 5/16*z
print("gcd(p(s)-p(t), q(s)-q(t)) =", gcd(pp(s)-pp(t), qq(s)-qq(t)))
U.<z> = QQ[]
p = pp(z); q = qq(z)
G = q^2 - p^5 - (5/4)*0  # search the C[p]_{<=5} correction by linear algebra
V = [p^k for k in range(6)]
# find c_k with deg(q^2 - sum c_k p^k) minimal
import itertools
M = matrix(QQ, [[ (p^k)[i] for i in range(21)] for k in range(6)])
target = vector(QQ, [(q^2)[i] for i in range(21)])
# solve for coefficients of t^6..t^20 (force them to vanish)
A = M.matrix_from_columns(range(6,21)).transpose(); bvec = target[6:21]
c = A.solve_right(bvec)
Gpoly = q^2 - sum(c[k]*p^k for k in range(6))
print("degree-5 element of C[p,q]: q^2 - sum c_k p^k =", Gpoly, " degree", Gpoly.degree())
