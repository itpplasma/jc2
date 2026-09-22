# Curve configurations for the (CM) union-centrality falsification scan.
# Each Gamma_j = (p_j(t), q_j(t)); strands (deg_y of the plane model) = deg(p_j).
import sys
R.<x,y> = QQ[]
T.<t> = QQ[]
def implicit(p, q):
    S.<X,Y,tt> = QQ[]
    r = (p(tt) - X).resultant(q(tt) - Y, tt)
    f = R(r(x, y, 0)); return f / f.lc()

CONFIGS = {
 # control negative: two parabolas, line components after an automorphism (CHAU07-LINECOMP)
 'neg':   [(t, t^2), (t, t^2 + 1)],
 # case (a)(i): cuspidal (2,3) with a nodal (3,4) curve, mixed weight types, shared point at infinity
 'a1':    [(t^2, t^3), (t^3 - 3*t, t^4 - 5*t^2 + 4)],
 # case (a)(ii): nodal (2,3) cubic with the B4 curve (t^3-3t, t^4-2t^2), generic translate
 # of B4 to move its self-singular locus off the node of the (2,3) cubic (raw pair shares (0,0))
 'a2':    [(t^2 - 1, t^3 - t), (t^3 - 3*t + 1, t^4 - 2*t^2 + 3)],
 # case (b): nodal (2,3) cubic with a (2,5) curve
 'b':     [(t^2 - 1, t^3 - t), (t^2 - 4, t^5 - 5*t^3 + 4*t + 1)],
 # case (c): nodal (3,4) curve with a non-translate (3,4) curve of equal kappa (both lc(q)=lc(p)=1)
 'c':     [(t^3 - 3*t, t^4 - 5*t^2 + 4), (t^3 - t, t^4 - 4*t^2 + 3)],
}
def setup(kind):
    cs = CONFIGS[kind]
    return [implicit(p, q) for p, q in cs], cs
def census(kind):
    fs, cs = setup(kind)
    print('kappa', [q.lc()^2 / p.lc()^3 for p, q in cs], 'strands', [p.degree() for p, q in cs])
    F = prod(fs); I = R.ideal([F, F.derivative(x), F.derivative(y)])
    print('sing scheme length', I.vector_space_dimension(), '#points', len(I.variety(QQbar)))
    J = R.ideal(fs); print('mutual pair length', J.vector_space_dimension(), '#pts', len(J.variety(QQbar)))
    for i in range(2):
        fi = fs[i]; Ii = R.ideal([fi, fi.derivative(x), fi.derivative(y)])
        print('comp', i, 'deg', fi.degree(), 'self-sing length', Ii.vector_space_dimension(), 'pts', Ii.variety(QQbar))
if len(sys.argv) > 1 and sys.argv[1] in CONFIGS and 'curves' in sys.argv[0]:
    census(sys.argv[1])
