# Route A sanity check (numerical, 200-bit): Lemma S slice of the fixed-p stratum
# p = t^d (t+a), q = t^(d+2) + delta t^(d+1) + v at fixed u: lines v = xi^(d+2) + delta xi^(d+1).
# Report min |slope difference| and min |triple determinant| over the d+1 roots xi of p = u.
import itertools, sys
CC200 = ComplexField(200); P.<t> = CC200[]
for d in range(2, 10):
    a = CC200(2); u = CC200(sys.argv[1]) if len(sys.argv) > 1 else CC200(3, 1)
    xs = [r for r, m in (t^d*(t+a) - u).roots()]
    pts = [(x^(d+1), x^(d+2)) for x in xs]            # (slope, intercept) = dual points
    ds = min(abs(p1[0]-p2[0]) for p1, p2 in itertools.combinations(pts, 2))
    dt = min(abs(matrix(CC200, [[1,1,1],[A[0],B[0],C[0]],[A[1],B[1],C[1]]]).det())
             for A, B, C in itertools.combinations(pts, 3))
    print('d', d, 'roots', len(xs), 'min slope gap %.3e' % ds, 'min triple det %.3e' % dt)
