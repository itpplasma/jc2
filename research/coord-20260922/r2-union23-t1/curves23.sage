# Three (2,3) polynomial curves Gamma_j = (a t^2 + e, b t^3 + f t^2 + g t + k) sharing the
# weighted (2,3) end, distinct kappa_j = b^2/a^3.  g != 0 <=> nodal (node at t = +-sqrt(-g/b)).
# Usage: sage curves23.sage POS   (POS in {A, B, Ccusp}); prints the singular census.
import sys
R.<x,y> = QQ[]
T.<t> = QQ[]
POS = {
 # j: (a, e, b, f, g, k)
 'A': [(1, 0, 1, 0, -1, 0), (1, 3, 2, 1, -2, 1), (2, -1, 1, -1, 3, 2)],
 'B': [(1, 1, 1, 2, -3, 1), (3, -2, 1, 0, 2, -1), (1, 2, -3, 1, 1, 3)],
 'Ccusp': [(1, 0, 1, 0, -1, 0), (1, 3, 2, 1, -2, 1), (2, -1, 1, -1, 0, 5)],
 'Dcusp': [(1, 1, 1, 2, -3, 1), (3, -2, 1, 0, 2, -1), (1, 2, -3, 1, 0, 3)],
}
def implicit(p, q):
    S.<X,Y,tt> = QQ[]
    r = (p(tt) - X).resultant(q(tt) - Y, tt)
    return R(r(x, y, 0))
def setup(pos):
    fl = []; par = []
    for (a, e, b, f, g, k) in POS[pos]:
        p = a*t^2 + e; q = b*t^3 + f*t^2 + g*t + k
        fj = implicit(p, q); fj = R(fj * (1/QQ(fj.polynomial(y).leading_coefficient())))
        fl.append(fj); par.append((p, q, QQ(b^2)/QQ(a^3)))
    return fl, par
def census(pos):
    fl, par = setup(pos)
    print('kappa', [c for (_, _, c) in par])
    for j, fj in enumerate(fl):
        print('f%d =' % j, fj, ' irreducible', (len(fj.factor()) == 1 and fj.factor()[0][1] == 1))
    for i in range(3):
        for j in range(i+1, 3):
            J = R.ideal([fl[i], fl[j]])
            print('mutual', i, j, 'length', J.vector_space_dimension(), '#pts', len(J.variety(QQbar)))
    F = prod(fl)
    I = R.ideal([F, F.derivative(x), F.derivative(y)])
    pts = I.variety(QQbar)
    print('#singular points', len(pts), 'distinct x', len(set(p[x] for p in pts)))
    disc = F.polynomial(y).discriminant()
    rad = prod(fa for fa, _ in disc.factor())
    print('disc sqfree degree', rad.degree(), 'y-lc', F.polynomial(y).leading_coefficient())
if len(sys.argv) > 1 and 'curves23' in sys.argv[0]:
    census(sys.argv[1])
