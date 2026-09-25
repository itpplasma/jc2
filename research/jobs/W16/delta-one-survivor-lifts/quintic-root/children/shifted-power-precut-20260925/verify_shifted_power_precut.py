#!/usr/bin/env python3
"""Exact bounded oracle for the quintic-root R3/E2/E3 coefficient packet.

This expands the defining convolution and Jacobian sums in sparse Laurent
polynomials. It does not encode the packet's displayed closed-form recurrence.
"""
import sympy as s


class LP:
    """Laurent polynomial in x with exact SymPy coefficients."""
    def __init__(self, terms=None):
        self.t = {}
        for e, c in (terms or {}).items():
            c = s.cancel(c)
            if c:
                self.t[int(e)] = c

    @staticmethod
    def mon(e, c=1):
        return LP({e: c})

    def __add__(self, other):
        other = other if isinstance(other, LP) else LP({0: other})
        out = dict(self.t)
        for e, c in other.t.items():
            out[e] = s.cancel(out.get(e, 0) + c)
            if not out[e]:
                del out[e]
        return LP(out)

    __radd__ = __add__

    def __neg__(self):
        return LP({e: -c for e, c in self.t.items()})

    def __sub__(self, other):
        return self + (-other if isinstance(other, LP) else -s.sympify(other))

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        if not isinstance(other, LP):
            return LP({e: s.cancel(c * other) for e, c in self.t.items()})
        out = {}
        for e, c in self.t.items():
            for f, g in other.t.items():
                out[e + f] = s.cancel(out.get(e + f, 0) + c * g)
        return LP(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = LP.mon(0)
        for _ in range(n):
            out = out * self
        return out

    def dx(self):
        return LP({e - 1: e * c for e, c in self.t.items()})

    def shift_div(self, exponent, coefficient):
        return LP({e - exponent: s.cancel(c / coefficient)
                   for e, c in self.t.items()})

    def coeff(self, exponent):
        return s.cancel(self.t.get(int(exponent), 0))

    def order(self):
        return min(self.t) if self.t else None

    def __eq__(self, other):
        other = other if isinstance(other, LP) else LP({0: other})
        return self.t == other.t


ZERO = LP()


def power_coefficient(array, power, row):
    """Raw coefficient of z^row in (sum array[i] z^i)^power."""
    cur = [LP.mon(0)] + [ZERO] * row
    for _ in range(power):
        nxt = [ZERO] * (row + 1)
        for i, a in enumerate(cur):
            for j in range(row + 1 - i):
                b = array[j] if j < len(array) else ZERO
                nxt[i + j] = nxt[i + j] + a * b
        cur = nxt
    return cur[row]


def solve_b(A, h, k, M, N, alpha, beta):
    """Solve the exact zero-shift rows R1,R2,R3 by raw convolutions."""
    B = [LP.mon(N, beta)]
    lam = beta**h / alpha**k
    for m in range(1, 4):
        arow = power_coefficient(A, k, m)
        brow = power_coefficient(B, h, m)  # B_m is still zero padded
        numerator = lam * arow - brow
        B.append(numerator.shift_div((h - 1) * N,
                                     h * beta**(h - 1)))
        assert power_coefficient(B, h, m) == lam * arow
    return B


def jacobian_row(A, G, m, p, w, mutant=False):
    """Raw E_m left side; optional mutant changes one derivative weight."""
    out = ZERO
    for i in range(m + 1):
        j = m - i
        ai = A[i] if i < len(A) else ZERO
        gj = G[j] if j < len(G) else ZERO
        first_weight = w - j
        if mutant and (i, j) == (1, 1):
            first_weight += 1
        out += first_weight * ai.dx() * gj - (p - i) * ai * gj.dx()
    return out


def jacobian_rhs(B, h, kappa, m):
    return h * kappa * power_coefficient(B, h - 1, m - 1)


def g1_for(A1, C, M, p, w, alpha, c0, eta, sigma):
    return (w * c0 / (p * alpha)) * LP({e + C - M: c
                                        for e, c in A1.t.items()}) \
        - LP.mon(C - 4, c0 * eta / (3 * sigma))


def check_b3_closed_form(d, h, k, M, N, A, alpha, beta, a, b, c):
    B = solve_b(A, h, k, M, N, alpha, beta)
    ratio = LP.mon(N - M, beta / alpha)
    if (h, k) == (2, 3):
        expected = (s.Rational(3, 2) * ratio * A[3]
                    + s.Rational(3, 4) * LP.mon(N - 2 * M, beta / alpha**2)
                    * A[1] * A[2]
                    - s.Rational(1, 16) * LP.mon(N - 3 * M, beta / alpha**3)
                    * A[1]**3)
    else:
        expected = (s.Rational(2, 3) * ratio * A[3]
                    - s.Rational(2, 9) * LP.mon(N - 2 * M, beta / alpha**2)
                    * A[1] * A[2]
                    + s.Rational(4, 81) * LP.mon(N - 3 * M, beta / alpha**3)
                    * A[1]**3)
    assert B[3] == expected
    return B


def profile_arrays(d, pair, v, n, alpha, beta, a, b, c):
    if pair == (2, 3):
        h, k, p, q = 2, 3, 2*d, 3*d
    else:
        h, k, p, q = 3, 2, 3*d, 2*d
    M, N = 5*p//2, 5*q//2
    A = [LP.mon(M, alpha), LP.mon(v, a), LP.mon(n, b), LP.mon(0, c)]
    return h, k, p, q, M, N, A


def main():
    alpha, beta, a, b, c = s.symbols("alpha beta a b c", nonzero=True)
    c0, eta, sigma, kappa = s.symbols("c0 eta sigma kappa", nonzero=True)
    cases = 0

    # Raw R1-R3 convolution oracle and the (2,3) R3 lower-order cut.
    for d in (6, 8, 10, 12, 14):
        M = 5*d
        for v in range(M//2):
            data = profile_arrays(d, (2, 3), v, 0, alpha, beta, a, b, c)
            h, k, p, q, M, N, A = data
            B = check_b3_closed_form(d, h, k, M, N, A,
                                     alpha, beta, a, b, c)
            target = 3*v - 3*M + N
            expected = -s.Rational(1, 16) * beta * a**3 / alpha**3
            assert B[3].order() == target and B[3].coeff(target) == expected
            cases += 1

    # Direct E2 coefficient cancellation, then direct E3 nonzero lowest term.
    for d in (6, 8, 10, 12, 14):
        p, w = 2*d, d+2
        M, N, C = 5*d, 15*d//2, 5*d//2+5
        for eps in range((5*d + 5)//6):  # exactly eps < 5d/6
            v, n = M//2 + eps, 2*eps
            h, k, p0, q, M0, N0, A = profile_arrays(
                d, (2, 3), v, n, alpha, beta, a,
                (d-2)*a**2/(4*d*alpha), c)
            B = check_b3_closed_form(d, h, k, M0, N0, A,
                                     alpha, beta, a,
                                     (d-2)*a**2/(4*d*alpha), c)
            G0 = LP.mon(C, c0)
            G1 = g1_for(A[1], C, M0, p, w, alpha, c0, eta, sigma)
            G = [G0, G1, ZERO, ZERO]
            row2 = jacobian_row(A, G, 2, p, w) - jacobian_rhs(B, h, kappa, 2)
            target2 = C - 1 + 2*eps
            L2 = (d-2) * (s.Rational(5*(d-1), 2)-eps)
            F2 = (d+2) * (2*eps-5*(d-1))
            expected2 = c0 * (L2*w*a**2/(p*alpha)
                              + F2*(d-2)*a**2/(4*d*alpha))
            assert row2.coeff(target2) == s.cancel(expected2) == 0
            assert row2.order() is None or row2.order() > target2

            row3 = jacobian_row(A, G, 3, p, w) - jacobian_rhs(B, h, kappa, 3)
            target3 = 3*eps + 4
            lead3 = ((d-2)*a**2/(4*d*alpha)) * (w*c0*a/(p*alpha)) \
                    * (4*eps-10*(d-1))
            assert row3.order() == target3
            assert row3.coeff(target3) == s.cancel(lead3)
            assert s.cancel(lead3) != 0
            cases += 1

    # For (3,2), E2 and R3 demand incompatible exact leading coefficients.
    for d in (6, 8, 10, 12, 14):
        p, w = 3*d, d+2
        M, N, C = 15*d//2, 5*d, 5*d//2+5
        for delta in range(5):
            v = 5*d - 5 + delta
            n = 5*d//2 - 10 + 2*delta
            b_e2 = (d-1)*a**2/(3*d*alpha)
            h, k, p0, q, M0, N0, A = profile_arrays(
                d, (3, 2), v, n, alpha, beta, a, b_e2, 0)
            B = check_b3_closed_form(d, h, k, M0, N0, A,
                                     alpha, beta, a, b_e2, 0)
            G0 = LP.mon(C, c0)
            G1 = g1_for(A[1], C, M0, p, w, alpha, c0, eta, sigma)
            row2 = jacobian_row(A, [G0, G1, ZERO], 2, p, w) \
                   - jacobian_rhs(B, h, kappa, 2)
            t2 = 5*d - 6 + 2*delta
            C11 = (d-1) * (5*(d+1)-2*delta)
            F3 = (d+2) * (2*delta-5*(d+1))
            expected2 = c0 * (C11*w*a**2/(p*alpha) + F3*b_e2)
            assert row2.coeff(t2) == s.cancel(expected2) == 0

            t3 = -5*d//2 - 15 + 3*delta
            expected3 = 2*(3-d)*beta*a**3/(81*d*alpha**3)
            assert B[3].coeff(t3) == s.cancel(expected3)
            assert s.cancel(expected3) != 0
            cases += 1

    # Deliberately mutate one raw E2 derivative weight: the oracle must reject
    # the correct packet coefficient under that changed equation.
    d, eps = 6, 0
    p, w, M, C = 12, 8, 30, 20
    h, k, q, N = 2, 3, 18, 45
    v, n = 15, 0
    b_good = (d-2)*a**2/(4*d*alpha)
    _, _, _, _, _, _, A = profile_arrays(d, (2, 3), v, n, alpha,
                                          beta, a, b_good, 0)
    B = solve_b(A, h, k, M, N, alpha, beta)
    G0 = LP.mon(C, c0)
    G1 = g1_for(A[1], C, M, p, w, alpha, c0, eta, sigma)
    mutated = jacobian_row(A, [G0, G1, ZERO], 2, p, w, mutant=True) \
              - jacobian_rhs(B, h, kappa, 2)
    assert mutated.coeff(C-1) != 0

    print(f"PASS: {cases} exact raw-convolution/Jacobian cases; mutation rejected")
    print("d even in {6,8,10,12,14}; all (2,3) eps<5d/6; all (3,2) delta=0..4")
    print("Scope: coefficient identities and bounded exact checks only; no shifted rows or H/endpoints verified.")


if __name__ == "__main__":
    main()
