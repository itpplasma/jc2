"""Common construction of the normal-form P for a sector (alpha,beta,p).

P has support in the rectangle [0,A]x[0,B] with A=alpha*p, B=beta*p,
corner coefficient 1, pure top row [y^B]P = x^A, pure right column
[x^A]P = y^B, and the signed strip j-i <= S with S = B-A = (beta-alpha)*p.

Free interior coefficients: c_{i,j} for 0<=i<=A-1, 0<=j<=B-1, j-i<=S.
"""
import sympy as sp


def sector_data(alpha, beta, p):
    A = alpha * p
    B = beta * p
    S = B - A
    free = [(i, j) for i in range(A) for j in range(B) if j - i <= S]
    return A, B, S, free


def build(alpha, beta, p, names=None):
    A, B, S, free = sector_data(alpha, beta, p)
    x, y = sp.symbols('x y')
    cs = {}
    for (i, j) in free:
        cs[(i, j)] = sp.Symbol('c%d_%d' % (i, j))
    P = x**A * y**B
    for (i, j) in free:
        P += cs[(i, j)] * x**i * y**j
    return dict(alpha=alpha, beta=beta, p=p, A=A, B=B, S=S, free=free,
                cs=cs, P=sp.expand(P), x=x, y=y, N=len(free))


if __name__ == '__main__':
    import sys
    for (a, b, pp) in [(1,2,2),(1,2,3),(1,3,2),(2,3,2),(1,2,4),(1,4,2),(1,3,3)]:
        d = build(a, b, pp)
        print((a,b,pp), 'A=%d B=%d S=%d' % (d['A'], d['B'], d['S']),
              'ambient N =', d['N'])
