# Keller iterates: exact dictionary and growth comparison

CLAIM: for a noninvertible Keller map F (mu>=2), the missing data of F^n are generated exactly by (I1)-(I4) below. They
  grow at most like mu^n, or linearly (s_n). Every comparison with degree growth reduces to mu<=lambda (already known).
STATUS: AUTHOR-PROOF for (I1)-(I4) given reviewed (A),(B). Contradiction: NONE (consistent growth pattern, Sec. 4).
BASE: d68ae960. Author: Opus frontier worker. No independent review.
DEPENDS: Theorem A/(B) of R/genus-drop-attack (IPWS); Razar/Friedland g>=2 (docs/irreducible-fiber-genus.md);
  (G1) of R/degree-realizability (IPWS); prior packet research/keller-iteration-discrepancy-20260909.md
  (mu<=lambda, A(nu*)=0, lambda integer, escaping orbit; reviewed 9 Sep) and its curve recursion (12).
CONTROLS: Henon (mu=1): Z=empty, every identity below is trivial (omega=0, chi_n=1); the only mu>=2 lower
  bounds are (I4) and mu^n<=D_n, satisfied by lambda=d. C* x C map E=(z^2,w/(2z)): Jac(E^n)=1, mu=2^n,
  E^n finite, no missing data (check_iterate_controls.py). A pseudo-plane (Dubouloz-Palka) passes (I1)-(I3).
FAILING LINES: none. (I1)-(I3) use only etale + quasi-finite. (I4) uses g>=1 of the plane, and its bound
  3mu^(n-1) <= D_n^2 is weaker than mu^n <= D_n.
FIRST GAP: a LOWER bound, linear in mu^n, on sum_{k<n} deg F^k(S_F) (or on the missing-place count n_n). With
  one, (G1)_n: mu^n + sum_k deg F^k(S_F) <= D_n would be tight when lambda=mu. None is available.

## 0. Setting

F=(P,Q), Jac=1, mu=[C(x,y):F^*C(x,y)]>=2, D_n=deg F^n, lambda=lim D_n^(1/n). X_n is the finite normalizer
of F^n (normalization of the target plane in K=C(x,y) via (F^n)^*). Z^(n)=X_n \ C^2, with components W,
ramification m_W, and pi_n(Z^(n))=S_{F^n}. Write F^n=F o F^(n-1): source -> middle -> target. L1 is the
middle function field; Z_1..Z_s are the missing curves of the last F, with multiplicities m_j.

## 1. The iteration dictionary

(I1) Nonproper set. S_{G o H} = S_G u G(S_H) for Keller G,H (closure of G(S_H) adds points of S_G only).
  Proof: take x_k -> oo with GH(x_k) -> y. Either H(x_k) -> oo, so y in S_G, or a subsequence has
  H(x_k) -> z in S_H, so y=G(z). Conversely, G(S_H) is contained in S_{GH} by the same sequences. For
  S_G in S_{GH}: the image of H contains a dense open set, and G is open, so an escaping sequence can be
  perturbed into Im H. Hence S_{F^n} = union_{k=0}^{n-1} F^k(S_F). This has at most n*s' components
  (s' = #components of S_F); F^k|_C: C -> F^k(C) is proper, because each C is a polynomial curve.

(I2) Missing curves. X_n is the normalization of X_1 in K. Over middle C^2 it restricts to X_{n-1}.
  Every prime divisor of X_n lies over middle C^2 or over some Z_j. A divisor over Z_j is not a curve of the
  source C^2, because its image valuation is at infinity of the middle plane. Therefore
     Z^(n) = Z^(n-1) (same m, same local degrees d_x)  disjoint-union  { W : W over Z_j, j=1..s },
     m_W = e_W m_j,  sum_{W|Z_j} e_W f_W = mu^(n-1),  A(ord_W) = e_W m_j   [(1) of the 9 Sep packet].
  f_W is the residue degree. By Theorem A applied to F^n, W and Z_j are homeomorphic to C and unibranch.
  So normalized W -> Z_j is a polynomial of degree f_W, branched only over the finite set
  Sigma_j in Z_j where N(Z_j)\Z_j is not a product. Old images are closed polynomial curves that avoid Z_j.
  In particular Sigma_j is empty (X_1 smooth along Z_j) => every f_W=1, and the W over Z_j correspond to the
  meridian orbits (pi_1(N\Z_j)=Z). Counting gives s_n = s_{n-1} + t_n with s <= t_n <= s mu^(n-1).
  Two applications of (B) (for F^n and F^(n-1)) give the excess on the new curves:
     X^new_n = mu^(n-1)(mu-1) - sum_j m_j E_j,   E_j = sum_{W|Z_j} e_W <= mu^(n-1),
  so X^new_n >= mu^(n-1)(mu-1-sum m_j) >= 0. (B)_n is thus a consequence of (B)_1 and the tower.

(I3) Escape weights. For a curve C and a generic y in C put omega_n(C) = mu^n - #F^{-n}(y). This is the
  sum of d_x over the missing points above y. Splitting F^{-n}(y) over F^{-1}(y) gives
     omega_n = mu^(n-1) omega_1 + T omega_{n-1},   (T w)(C) = sum_{F(C')=C} deg(C'->C) w(C'),
  and T1 = mu1 - omega_1. Consequently the surviving density rho(y) = lim mu^{-n} #F^{-n}(y) exists; it
  decreases monotonically in n. It satisfies T rho = mu rho, rho=1 off the forward orbit of S_F, and
  omega_inf = 1-rho = sum_k mu^{-k-1} T^k omega_1 in [0,1]. Example: an F-invariant C with F|_C of degree r
  and missing weight w, with all other preimage curves outside the orbit, has rho(C) = (mu-r-w)/(mu-r);
  this is consistent because r+w <= mu. On a non-periodic orbit, omega_inf(F^k D) = mu^{-k-1} r_k w_D with
  prod r_k <= a(D) (packet (12)).

(I4) Euler characteristic of a generic fibre Gamma_n = (l o F^n)^{-1}(c):
     chi(Gamma_n) = mu^(n-1) chi(Gamma_1) - sum_{W' in Z^(n-1)} m_{W'} deg(l o F o gamma_{W'}),
  (Gamma_n -> Gamma_1 is etale of degree mu^(n-1) with omega-many missing sheets.) By Razar/Friedland,
  g(Gamma_1) >= 2. Hence 2g_n - 2 + n_n >= 3 mu^(n-1). The places at infinity satisfy
  n_n >= sum_{W in Z^(n)} l_W >= sum over distinct C in S_{F^n} of deg C >= s_n.

## 2. Growth comparison

Quantities forced to grow like mu^n: -chi(Gamma_n) >= 3mu^(n-1); the total missing weight
sum_W m_W l_W = mu^n - chi_n; omega_n(C) = mu^(n-1) omega_1(C) + ...
Quantities forced to grow only linearly: s_n >= n s (not mu^n: a Z_j inert in the tower keeps t_n = s)
and #components(S_{F^n}) <= n s'.
Degree side: (MU)/(5) give mu^n <= D_n, i.e. mu <= lambda. The plane-curve bound gives
-chi_n <= (D_n-1)(D_n-2) - 2 + D_n < D_n^2. (G1) for F^n gives
     mu^n + n_n^hor + sum_{distinct C in orbit of S_F, k<n} deg C <= D_n.            (G1)_n
Comparison: 3mu^(n-1) <= D_n^2 needs only mu <= lambda^2, which is weaker than mu <= lambda.
(G1)_n is compatible with deg F^k(D) ~ c_D lambda^k and D_n ~ c lambda^n whenever lambda > mu and
sum_D c_D/(lambda-1) < c. At lambda = mu it needs the constants only. No growth rate conflicts.

## 3. Valuative dynamics (task 3)

M_n = the missing divisors of F^n = union_{k<n} F_.^{-k}(M_1) (I2 in valuative form). Each has
A = e m_j > 0 and d(F^n, .) = 0. The eigenvaluation nu* (A=0, lambda integer; the 9 Sep packet) lies in an
F_.-invariant open basin U where d>0. Hence M_n is disjoint from U for every n. Backward orbits of M_1 can
approach nu* only through branches off U, and A is not continuous in the weak topology there. So
"A(nu)=A(z) prod d(F,.) -> oo near nu* with A(nu*)=0" is not a contradiction. This is the same bridge that
was retired on 9 Sep (escaping orbit (4) vs nu*), now for backward orbits. It is also retired.

## 4. Verdict and consistent growth pattern

No contradiction. Every iterate constraint derived here, (B)_n, (I3), (I4) and (MU)_n, is implied by the
level-1 data, the tower identities (I1)-(I2), and the single inequality mu <= lambda. The one exception is
(G1)_n, which couples the orbit degrees of S_F to D_n but is satisfiable with lambda > mu. Consistent pattern:
all Z_j inert (t_n=s, f_W=1, e_W=mu^(n-1)); S_F components non-periodic with deg F^k(D) ~ lambda^k and
r_k -> 1; s_n = ns; omega_inf(F^k D) = w_D mu^(-k-1); -chi_n ~ mu^(n-1)(-chi_1) + sum_k w mu^(n-1-k) deg F^k(D)
~ lambda^n; D_n ~ lambda^n with lambda >= mu an integer.
Plane entry: (I1)-(I3) hold for any etale quasi-finite self-map of a normal affine surface with O^*=C^*.
So they hold for Dubouloz-Palka pseudo-plane self-maps (Q-acyclic, chi=1, nonproper, iterable; quoted from
docs/literature.md line 481 only, not re-read). An iteration contradiction must therefore use a fact beyond
rational homology, such as pi_1=1 or Lin-Zaidenberg. On C* x C units are c z^k, so every constant-Jacobian
etale endomorphism is (c z^k, a z^(1-k) w + h(z)) and is finite. The suggested control has no missing data.

## 5. Scope notes

- (I2) uses Theorem A for X_n, which holds for any normal affine X containing C^2 as an open set, as reviewed.
- The Kaliman direction u of F need not remain one for F^n, so (D) for F^n needs a new direction. (D) is
  linear in g_n and adds nothing beyond (I4).
- The claim "image of F^n is cofinite" is not used. (I3) needs only omega_n <= mu^n.
