"""The c2-free second-kind conditions at c2 = 0 equal the conditions with c2 = 0 imposed from the start.

For each n, a_k^free(c2 = 0) == a_k^0 as polynomials over QQ, where a_k^free are solved from (3.8) with
c2 = q1''(0)/2 free and a_k^0 with c2 = 0 (the conditions against which certificate_n4_N21 was verified).
Also compares the denominator-cleared f_k = L_k a_k of both routes.

Usage: sage -python check_slice.py n [n ...]
"""
import sys

from verify_certificate import conditions, check, checks


def main():
    for n in map(int, sys.argv[1:]):
        print("=== n = %d" % n)
        Rf, unf, wf, ff, Lf = conditions(n, free_c2=True)
        Rz, unz, wz, fz, Lz = conditions(n, free_c2=True, zero=('c2',))
        R0, un0, w0, f0, L0 = conditions(n, free_c2=False)
        check("same unknowns and weights after c2 = 0: %s %s" % (un0, w0), unz == un0 and wz == w0)
        check("no condition vanishes at c2 = 0, weights %s" % sorted(f0), sorted(ff) == sorted(fz) == sorted(f0))
        c2 = Rf('c2')
        for k in sorted(f0):
            sub = R0(str(ff[k].subs({c2: 0})))
            same_a = sub * L0[k] == f0[k] * Lf[k]
            same_f = fz[k] == f0[k]
            check("k = %d: a_k^free(c2 = 0) == a_k^0, cleared f_k equal (L^0 = %s, L^free = %s, f^free(c2 = 0) = %s f^0)"
                  % (k, L0[k], Lf[k], Lf[k] / L0[k]), same_a and same_f)
    ok = all(c for _, c in checks)
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
