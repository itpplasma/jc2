"""Independent numeric oracle (mpmath): growth exponents of P_y and of the mate
along the branches at infinity of the generic fibre P(x,y)=T, computed from the
ORIGINAL polynomials in x=s+t, y=t by root finding only (no parametrisation,
no genus computation).  For a branch with |P_y| ~ |x|^alpha, ord omega >= 0 iff
alpha > 1; a mate Q needs |Q| ~ |x|^(1-alpha) where alpha < 1."""
import mpmath as mp
mp.mp.dps = 900
T = mp.mpc('0.7', '0.3')
def make(Pst):
    def P(x, y): return Pst(x - y, y)
    return P
def roots_y(P, x, deg):
    ys = [mp.mpf(j) for j in range(deg + 1)]
    V = mp.matrix([[yy**i for i in range(deg, -1, -1)] for yy in ys])
    b = mp.matrix([P(x, yy) - T for yy in ys])
    c = mp.lu_solve(V, b)
    return mp.polyroots([c[i] for i in range(deg + 1)], maxsteps=2000, extraprec=2000)
def Py(P, x, y):
    # exact derivative via Taylor coefficient: mpmath differentiates the polynomial
    return mp.diff(lambda yy: P(x, yy), y)
def exponents(P, deg, extra=None):
    out = []
    xs = [mp.mpc(10)**12*mp.expjpi(mp.mpf('0.123')), mp.mpc(10)**18*mp.expjpi(mp.mpf('0.123'))]
    data = []
    for x in xs:
        r = roots_y(P, x, deg)
        # sort by the direction y/x then by |P_y| to align the two radii
        rows = sorted([(mp.nint(mp.re(yy/x)*10)/10, mp.log(abs(Py(P, x, yy))),
                        (mp.log(abs(extra(x, yy))) if extra else 0), yy/x) for yy in r],
                      key=lambda z: (z[0], z[1]))
        data.append(rows)
    L = mp.log(abs(xs[1])) - mp.log(abs(xs[0]))
    for a, b in zip(*data):
        out.append((float(mp.re(a[3])), float((b[1]-a[1])/L), float((b[2]-a[2])/L) if extra else None))
    return out
def main():
    print('R1 rational control: (y/x, alpha, beta_Q)')
    for row in exponents(P1, 7, Q1): print('   %.3f  alpha=%.4f  beta=%.4f' % row)
    print('R2 (8,12) control: (y/x, alpha)')
    for row in exponents(P2, 8): print('   %.3f  alpha=%.4f' % row[:2])
K = lambda s, t: 1 + s**2*t
P1 = make(lambda s, t: s*K(s, t)*(3*K(s, t) - 2))
Q1 = lambda x, y: y/(3*K(x - y, y) - 2)**2
g = lambda s, t: s**3*t + s
P2 = make(lambda s, t: g(s, t)**2 + t)
if __name__ == "__main__":
    main()
