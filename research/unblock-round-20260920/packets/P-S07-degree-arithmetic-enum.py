#!/usr/bin/env python3
"""S07 degree arithmetic: exact feasibility enumeration for the assembled system.

Variables (all integers):
  K = gcd(deg P, deg Q) >= 16;  deg P = K r, deg Q = K s, 2 <= r < s, gcd(r,s)=1
  mu >= 2                       geometric degree (generic fibre cardinality)
  k >= 1 components h_i of S_F, weights m_i >= 1, Chau exponents m'_i >= 1
  M' = sum m'_i,  Sm = sum m_i,  W = sum m_i m'_i
  g_P,n_P  genus / number of places at infinity of the generic fibre of P
  g_Q,n_Q  same for Q

Constraints (labels used in the packet):
  (B)   mu <= K^2 r s                              Bezout
  (J)   mu <= K r s (K - M'),  1 <= M' <= K-1      Jelonek JEL93-T15 + Chau CHAU04-T1
  (E2)  Sm <= mu - 1                               R30_Y2 missing-sheet Euler
  (WR)  M' <= W <= M'(mu-1)                        relaxation of W = sum m_i m'_i with (E2)
  (RP)  r W = mu + 2 g_P - 2 + n_P                 (ESC)+(FIB) Riemann-Hurwitz, P side
  (RQ)  s W = mu + 2 g_Q - 2 + n_Q                 (ESC)+(FIB), Q side
  (GP)  2 <= g_P <= (Kr-1)(Kr-2)/2, 2 <= n_P <= Kr plane-curve genus formula + Friedland
  (GQ)  2 <= g_Q <= (Ks-1)(Ks-2)/2, 2 <= n_Q <= Ks
"""
from math import gcd, ceil


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def admissible_K(K):
    """Heitmann/GGV/ABH filters on the gcd (per-pair, r,s >= 2)."""
    if K < 16:
        return False
    if is_prime(K):
        return False                      # ABH94-T36: gcd not 1, prime or 4
    if K % 2 == 0 and is_prime(K // 2):
        return False                      # GGV17-B16: gcd != 2p
    return True


def side_ok(rr, W, mu, gmax, dd):
    """Does (RP)/(GP) admit integers (g,n)?  rr*W = mu + 2g - 2 + n."""
    t = rr * W - mu + 2                   # = 2g + n
    lo = max(2, t - 2 * gmax)
    hi = min(dd, t - 4)                   # n <= t-4 because g >= 2
    if hi < lo:
        return None
    # need n with (t-n) even, i.e. n = t mod 2
    par = t % 2
    n = lo if lo % 2 == par else lo + 1
    if n > hi:
        return None
    return (t - n) // 2, n                # (g, n)


def feasible(K, r, s, mu):
    """Exact search for M',W satisfying (J),(WR),(RP),(RQ),(GP),(GQ)."""
    dP, dQ = K * r, K * s
    gPmax = (dP - 1) * (dP - 2) // 2
    gQmax = (dQ - 1) * (dQ - 2) // 2
    for Mp in range(1, K):
        if mu > K * r * s * (K - Mp):
            continue
        Wlo = max(Mp, ceil((mu + 4) / r), ceil((mu + 4) / s))
        Whi = min(Mp * (mu - 1),
                  (mu + 2 * gPmax + dP - 2) // r,
                  (mu + 2 * gQmax + dQ - 2) // s)
        if Whi < Wlo:
            continue
        for W in range(Wlo, min(Whi, Wlo + 8) + 1):
            a = side_ok(r, W, mu, gPmax, dP)
            b = side_ok(s, W, mu, gQmax, dQ)
            if a and b:
                return dict(Mp=Mp, W=W, gP=a[0], nP=a[1], gQ=b[0], nQ=b[1])
    return None


def shapes(maxdeg):
    out = []
    K = 16
    while K * 3 <= maxdeg:
        if admissible_K(K):
            for r in range(2, maxdeg):
                if K * r * 2 > maxdeg:
                    break
                for s in range(r + 1, maxdeg):
                    if K * s > maxdeg:
                        break
                    if gcd(r, s) != 1:
                        continue
                    # GGHV22-125: max(deg) < 125 all discarded except (72,108)
                    if K * s < 125 and (K * r, K * s) != (72, 108):
                        continue
                    out.append((K, r, s))
        K += 1
    return sorted(out, key=lambda t: (t[0] * t[2], t[0], t[1]))


if __name__ == "__main__":
    MAXDEG = 200
    print("shape list: K>=16 composite, K!=2p, 2<=r<s, gcd(r,s)=1, "
          "GGHV filter, deg Q <= %d" % MAXDEG)
    print("%-12s %-9s %-11s %-11s %-11s %-9s %s" %
          ("(K,r,s)", "(dP,dQ)", "Bezout(B)", "Jelonek(J)", "max mu", "binds", "witness at max mu"))
    excluded = []
    for (K, r, s) in shapes(MAXDEG):
        B = K * K * r * s
        J = K * r * s * (K - 1)
        top = min(B, J)
        mu = top
        wit = None
        while mu >= 2:
            wit = feasible(K, r, s, mu)
            if wit:
                break
            mu -= 1
        if mu < 2:
            excluded.append((K, r, s))
            print("%-12s %-9s %-11d %-11d %-11s %-9s %s" %
                  (str((K, r, s)), str((K * r, K * s)), B, J, "NONE", "-", "EXCLUDED"))
            continue
        binds = "J" if J < B else ("B" if B < J else "B=J")
        if mu < top:
            binds = "genus/ESC"
        print("%-12s %-9s %-11d %-11d %-11d %-9s %s" %
              (str((K, r, s)), str((K * r, K * s)), B, J, mu, binds,
               "M'=%d W=%d gP=%d nP=%d gQ=%d nQ=%d" %
               (wit['Mp'], wit['W'], wit['gP'], wit['nP'], wit['gQ'], wit['nQ'])))
    print()
    print("shapes excluded by the assembled degree system:", excluded if excluded else "NONE")
