"""Counting witnesses (r>0) that survive every constraint of chi-ramification-closure
PLUS the new/imported ones of this job:
  L1  mu >= 5            (BCW82 Thm 2.1 Galois => mu!=2; Orevkov 1986 mu!=3; Domrina 2000 mu!=4)
  L2  d  >= 125          (GGHV 2022; d = max(deg P,deg Q) for generic aP+bQ; (72,108) gives d=108, also covered)
  H   sum_{M over Gamma} a f <= mu-1   (every curve Gamma is hit: C^2 has no nonconstant units)
  VC  g(C_l) >= 1        (Nguyen Van Chau 2014: two rational coordinates => automorphism)
  AE  a_i = e_i          (Jacobian order e-1 along M_i in the BGV chart)
  MC  k_i(3q_i+a_i-1) <= d q_i   (M-cluster Bezout bound, section 3 of result.md)
Family: one Gamma of degree k=2 (normalisation A1), one M (f=1,q=1,a=mu-1),
W: one place (E=mu) or two places (E=mu-1, E=1), whichever makes 2g even."""
def check(mu, d):
    k, f, q, a = 2, 1, 1, mu - 1
    for Ws in ([(mu, 1)], [(mu - 1, 1), (1, 1)]):             # (E_j,F_j); odd / even mu
        sF = sum(F for _, F in Ws)
        mtot = d - q * f * k                                   # sum F_j m_j (infinity identity)
        ms = [mtot] if len(Ws) == 1 else [mtot - 2, 2]         # m_j >= E_j+1 checked below
        chi = mu - a * f * k                                   # (E)
        s = f * k + sF
        g2 = 2 - chi - s
        cM = (d - 3) * q - (a - 1)
        cW = [(d - 3) * m + E + 1 for (E, _), m in zip(Ws, ms)]
        n, S = 1, mu - 1 - a * f * (1 - 1)                     # (G) with n=1: sum_S(mu-c_s)=mu-1
        ok = (mu >= 5 and d >= 125 and a * f <= mu - 1 and g2 >= 2 and g2 % 2 == 0
              and all(m >= E + 1 for (E, _), m in zip(Ws, ms)) and sum(E * F for E, F in Ws) == mu
              and chi <= 0 and cM >= 0 and min(cW) >= 0 and S >= 1
              and k * (3 * q + a - 1) <= d * q
              and k * f * cM + sum(F * c for (E, F), c in zip(Ws, cW)) == d * (d - 3) + chi + s)
        if ok: return dict(mu=mu, d=d, W=Ws, m=ms, chi=chi, g=g2 // 2, s=s, cM=cM, cW=cW)
    return None
bad = [(mu, d) for mu in range(5, 41) for d in range(125, 2001) if check(mu, d) is None]
print("pairs (mu,d), 5<=mu<=40, 125<=d<=2000 without witness:", len(bad), bad[:6])
for mu, d in [(5, 125), (6, 128), (7, 1000), (40, 2000)]:
    print(check(mu, d))
# mutated control: the old witness (mu=2,d=4,k=1,a=2) against the new constraints
mu, d, k, a = 2, 4, 1, 2
print("old witness: L1", mu >= 5, "L2", d >= 125, "H", a <= mu - 1,
      "VC(g>=1)", (2 - (mu - a * k) - (k + 1)) >= 2, "MC", k * (3 + a - 1) <= d)
