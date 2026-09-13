"""Shared symbolic scaffolding for the T5 identity extraction.

Only used by the GENERATOR.  verify_identities.py never imports this.
"""
import sympy as S

r, w, v, s_ = S.symbols('r w v s')

# --- generic chart-coefficient ring -----------------------------------------
A0, A1, A2, W, K, U, Y = S.symbols('A0 A1 A2 W K U Y')
dA0, dA1, dA2, dW, dK, dU, dY = S.symbols('dA0 dA1 dA2 dW dK dU dY')

DERIV_FULL = ((A0, dA0), (A1, dA1), (A2, dA2), (W, dW), (K, dK), (U, dU), (Y, dY))


def make_D(pairs):
    def D(x):
        x = S.expand(x)
        out = S.diff(x, r)
        for var, dvar in pairs:
            out += S.diff(x, var) * dvar
        return S.expand(out)
    return D


def make_jac(D):
    def jac(x, y):
        return S.expand(D(x) * S.diff(y, w) - S.diff(x, w) * D(y))
    return jac


def ex(x):
    return S.expand(x)


def st(x):
    """Canonical fully expanded string for JSON storage."""
    return str(S.expand(x))


def nterms(x):
    x = S.expand(x)
    return len(S.Add.make_args(x)) if x != 0 else 0


def lean_of(text):
    return text.replace('**', '^')


def wrows(expr, var=w):
    p = S.Poly(S.expand(expr), var)
    return [S.expand(p.nth(i)) for i in range(p.degree() + 1)]
