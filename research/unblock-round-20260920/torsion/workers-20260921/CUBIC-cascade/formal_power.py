"""Closed form of the cascade: B = [sum_k c_k A^{k/3}]_+  (c_N = 1, c_k = 0 for 3|k), and
R_N = -3 [Z^{-1}] sum_k c_k A^{k/3},  J = -3 d/du [Z^{-2}] sum_k c_k A^{k/3},
where [Z^j] A^{k/3} := sum_{2i+3l = k-j} mult(k/3; i,l) F^i G^l with
mult(x; i,l) = x(x-1)...(x-i-l+1)/(i! l!)  (formal expansion of Z^k (1 + F/Z^2 + G/Z^3)^{k/3}).
Verifies against cascade.py for the given N (exact, sympy)."""
import sys
from sympy import symbols, Rational, S, factorial, expand, diff, ff, Symbol
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from cascade import cascade, F, G, fp, gp


def mult(x, i, l):
    return ff(x, i + l) / (factorial(i) * factorial(l))


def coeff_Zj_Akthird(k, j):
    """[Z^j] of A^{k/3}, A = Z^3 + F Z + G, as polynomial in F,G (exact rationals)."""
    x = Rational(k, 3)
    tot = S(0)
    w = k - j
    if w < 0:
        return tot
    for l in range(0, w // 3 + 1):
        if (w - 3 * l) % 2:
            continue
        i = (w - 3 * l) // 2
        tot += mult(x, i, l) * F**i * G**l
    return expand(tot)


def check(N):
    b, R, consts, J = cascade(N, verbose=False)
    lam = {N: S(1)}
    for k in range(N - 1, -1, -1):
        lam[k] = consts[k]
    ok = True
    for j in range(N - 1, -1, -1):
        bj = expand(sum(lam[k] * coeff_Zj_Akthird(k, j) for k in range(0, N + 1)))
        if expand(bj - b[j]) != 0:
            ok = False
            print(f"N={N}: mismatch at b_{j}")
    Rform = expand(-3 * sum(lam[k] * coeff_Zj_Akthird(k, -1) for k in range(0, N + 1)))
    okR = expand(Rform - R) == 0
    beta2 = expand(sum(lam[k] * coeff_Zj_Akthird(k, -2) for k in range(0, N + 1)))
    Jform = expand(-3 * (diff(beta2, F) * fp + diff(beta2, G) * gp))
    okJ = expand(Jform - J) == 0
    # constants c_k with 3|k must not appear in R (they are A^{k/3} polynomial shears)
    div3 = [consts[k] for k in consts if k % 3 == 0]
    okD = all(R.coeff(c) == 0 for c in div3) if div3 else True
    print(f"N={N}: b_k match={ok}  R_N match={okR}  J match={okJ}  R free of c_k(3|k)={okD}")
    return ok and okR and okJ and okD


if __name__ == '__main__':
    allok = True
    for N in [int(a) for a in sys.argv[1:]]:
        allok = check(N) and allok
    print("ALL OK" if allok else "FAILURE")
