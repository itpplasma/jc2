# Implementation 1 (literal transcription of Algorithm 9, p.23, arXiv:1708.07936v1)
# Independent code path: follows the pseudocode line-by-line, ceil/gcd/Bezout only,
# no use of Prop 3.2's separately-derived closed form.
from math import gcd, ceil
from fractions import Fraction

def bezout_coefficients(x, y):
    """Positive M,N with M*x - N*y = 1, N minimal positive. x,y coprime, y>0."""
    old_r, r = x, y
    old_s, s = 1, 0
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q*r
        old_s, s = s, old_s - q*s
    # old_s*x + t*y = 1
    M0 = old_s
    t = (1 - M0*x)//y
    N0 = -t
    while N0 < 1:
        N0 += x; M0 += y   # step by (x,y) direction of kernel: (M,N)->(M+y,N+x)... see below
    return M0, N0

def bezout_fixed(b, c):
    # solve M*b - N*c = 1, kernel direction (M,N) -> (M + c, N + b)
    old_r, r = b, c
    old_s, s = 1, 0
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q*r
        old_s, s = s, old_s - q*s
    M0 = old_s
    N0 = (M0*b - 1)//c
    # normalize N minimal positive
    while N0 < 1:
        M0 += c; N0 += b
    while N0 - b >= 1:
        M0 -= c; N0 -= b
    return M0, N0

def get_mn_families(a, l, b, jmax=6):
    """Literal Algorithm 9. Returns dict k -> list of (m0,n0,d1,d2) generator tuples."""
    out = {}
    kmax = ceil(l - Fraction(a, b)) - 1
    k = 1
    while k <= kmax:
        e = gcd(k, b*l - a)
        if gcd(b, (b*l - a)//e) == 1:
            M, N = bezout_fixed(b, (b*l - a)//e)
            n = N*e//k if k != 0 else None
            # NOTE: algorithm line "n <- N*e_k" then later "k <- k/e" -- careful re-reading:
            # pseudocode: n <- N e_k ; m <- M - n ; ... ; k <- k/e   (k reassigned AFTER use)
            n = N*e
            m = M - n
            d1 = (b*l - a - b*k)//e
            d2 = (b*k)//e
            if m == 1 or n == 1:
                m, n = m + d1, n + d2
            knew = k // e
            fams = []
            if knew == 1:
                fams.append((0, m, n, d1, d2))
            else:
                for i in range(knew):
                    mi, ni = m + i*d1, n + i*d2
                    if gcd(mi, ni) == 1:
                        fams.append((i, mi, ni, knew*d1, knew*d1))
            out[k] = fams
        k += 1
    return out

if __name__ == "__main__":
    import sys
    from table_data import TABLE
    for name, A0, (a,l,b), k_target, mstr, nstr in TABLE:
        fams = get_mn_families(a, l, b)
        entry = fams.get(k_target)
        print(name, A0, (a,l,b), "k=", k_target, "->", entry)
