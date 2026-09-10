"""A=2 (alpha=1,p=2, any beta) : complete exact classification, machine-checked.

P = x^2 y^B + x*g(y) + f(y),  deg g <= B-1 (B coeffs a_0..a_{B-1}),
                              deg f <= B-2 (B-1 coeffs b_0..b_{B-2}).
Ambient N = 2B-1.

P_x = 2 x y^B + g,   P_y = B x^2 y^{B-1} + x g' + f'.
For y != 0 :  x = -g/(2 y^B)  and  4 y^{B+1} P_y = E(y) with
    E = B g^2 - 2 y g g' + 4 y^{B+1} f'.
CLAIMED IDENTITY:
    [y^m] (B g^2 - 2 y g g') = (B-m) * [y^m](g^2).
so   E_m = (B-m)*g2_m          for 0<=m<=B-1,
     E_B = 0,
     E_{B+j} = j*(4 b_j - g2_{B+j})   for 1<=j<=B-2.
On y=0: P_x(x,0)=a_0, P_y(x,0)=a_1 x + b_1.

GOOD <=> (E is a nonzero monomial) and (a_0!=0 or (a_1=0 and b_1!=0)).
"""
import sympy as sp

y = sp.Symbol('y'); x = sp.Symbol('x')


def check_identity(B):
    a = sp.symbols('a0:%d' % B)
    b = sp.symbols('b0:%d' % (B - 1))
    g = sum(a[i] * y**i for i in range(B))
    f = sum(b[i] * y**i for i in range(B - 1))
    P = x**2 * y**B + x * g + f
    Px = sp.expand(sp.diff(P, x)); Py = sp.expand(sp.diff(P, y))
    # substitute x = -g/(2 y^B) and clear 4 y^{B+1}
    E = sp.expand(sp.simplify(sp.together(4 * y**(B + 1) * Py.subs(x, -g / (2 * y**B)))))
    E = sp.Poly(sp.cancel(E), y)
    g2 = sp.Poly(sp.expand(g**2), y)
    ok = True
    for m in range(0, 2 * B - 1):
        pred = (B - m) * g2.coeff_monomial(y**m)
        if m > B:
            j = m - B
            pred = pred + 4 * j * b[j] if j <= B - 2 else pred
        got = E.coeff_monomial(y**m)
        if sp.expand(pred - got) != 0:
            ok = False
            print('  MISMATCH m=%d pred=%s got=%s' % (m, pred, got))
    # also check E == Res_x(Px,Py)/y^{B-1} up to sign/constant
    R = sp.Poly(sp.expand(sp.resultant(sp.Poly(Px, x), sp.Poly(Py, x))), y)
    q, r = sp.div(R.as_expr(), E.as_expr(), y)
    return ok, sp.factor(q), sp.expand(r), E


if __name__ == '__main__':
    for B in [4, 6, 8]:
        ok, q, r, E = check_identity(B)
        print('B=%d identity %s ; Res_x(Px,Py) = (%s)*E, remainder %s ; deg E=%d'
              % (B, 'OK' if ok else 'FAIL', q, r, E.degree()))
