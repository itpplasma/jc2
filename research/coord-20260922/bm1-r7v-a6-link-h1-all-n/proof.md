# R7(v) sole-active A_6 at every reduced d: the A_4 cusp link is a lens space with H_1 = Z/(2n/3)

- CLAIM (Lemma SF, all n). Let n = 2k+1 = 3 mod 6, and let rho : pi_1(S^3 - T(2,n)) -> S_4 be transitive
  with every meridian sent to a 3-cycle. Then rho(fibre) = 1, and the 4-fold branched cover M_n is Seifert
  fibred over S^2 with fibres of multiplicities n/3 and n (the first is regular at n=3) and
  |e(M_n)| = 2/n.
  So M_n is a lens space and H_1(M_n) = Z/(2n/3). This group is finite, and its order is 2 mod 4.
  (Cor. EX-all) Together with LAT and EX (Opus IPWS) and PIN (IPWS), this excludes the sole-active
  A_6 PIN datum at EVERY reduced d, so R7(v) (audit hole H3) closes.
- STATUS: Lemma SF is AUTHOR-PROOF (s.1-s.2, standard Seifert theory). Its numerical corroboration is
  EXACT-COMPUTATION-SCOPED for all 167 values n = 3 mod 6 in 3..999 (s.3). Cor. EX-all is AUTHOR-PROOF,
  and needs a fresh review of s.1-s.2 and s.4. No review status is claimed.
- BASE: cd38ce690f49f54f976d10c424cb0df70f7a04f8 (main). Written only in this directory.
- CELL: FA/08 R7(v), sole-active A_6 PIN datum; FA/18 s.4 ranked attack 2.
- MECHANISM: T(2,n) is a regular fibre of the (2,n) Seifert fibration of S^3. Because 3 | n,
  rho kills the fibre h = (ab)^n. So M_n is the pull-back of that fibration along a degree-4 branched
  map of the base S^2. Riemann-Hurwitz gives base S^2, the local invariants pull back as beta/alpha ->
  r*beta/alpha, and so e(M_n) = 4 e(S^3) = +-2/n.
- DEPENDS-ON: LAT and EX, research/coord-20260922/bl3-r7v-a6-d10-dual-tree/proof.md s.1 and s.3
  (Opus IPWS, review-opus/review.md: LAT general, EX at the PIN datum). PIN (P2)-(P3),
  bl1-r7v-sole-active-a6-curve/proof.md (IPWS). Standard: the Seifert fibration of S^3 by
  T(2,n) fibres; the rational Euler number and its H_1 formula (Neumann-Raymond 1978;
  Jankins-Neumann, Lectures on Seifert manifolds); Riemann-Hurwitz. RF is not used.
- CONTROLS (first failing line):
  fold W=(z^3+wz,w): the cusp monodromy is S_3 by transpositions on 3 sheets. Hypothesis (H) of s.1 fails.
    The same machinery with N=3 and transposition meridians gives base S^2, one exceptional fibre of
    order 2 and |e| = 1/2, so H_1 = 0 = H_1(S^3) (logged, fox_xy_pari_small.log). This is consistent
    with the smooth fold: no contradiction arises, and none is claimed.
  C x C* pairs and RK maps: the source is not C^2, so LAT fails at (U) (bl3 s.1). Lemma SF is purely
    local and true, but it has no global consumer there.
  Danielewski A^2 -> Y_(l+1) (danielewski-general/review-luna): the target is not A^2, so there is no
    PIN datum and no A_4 cusp germ, and s.4 step (P) fails. LAT is not contradicted.
  Briancon: there is no mate, hence no Y and no Z, and the argument fails before s.4.
  3D control (docs/control-normalization.md): the normalization is smooth and has no singular points.
    The link computation needs a surface singularity (a 3-manifold link over a plane cusp). LAT needs
    H_2(V) to be unimodular and spanned by curves. Neither has a 3-dimensional analogue, so
    s.4 is vacuous there.
- FIRST GAP: none inside the stated scope. The next step is a fresh independent review of Lemma SF
  (s.1-s.2) and of the bookkeeping in s.4.
- NON-CLAIMS: no JC2 claim, and no statement outside the PIN datum. The symbolic Z[q] Smith-form route
  was not carried out; the Seifert route replaces it. The dispatch named directory bl4-..., and the
  harness assigned bm1-...; only bm1-r7v-a6-link-h1-all-n/ was written.

## 1. Representations (all n = 3 mod 6)
Use G = <a,b | (ab)^k a = b(ab)^k>, where a and b are meridians. Put y = ab and x = (ab)^k a. Then
x^2 = (ab)^k (a b)(ab)^k = y^n =: h, G = <x,y | x^2 = y^n>, and h is central: it is the regular fibre
of the Seifert fibration of S^3 whose exceptional fibres are the cores of orders 2 and n. The
meridian is mu = a = y^-k x. On the boundary torus of N = S^3 - nu(K), mu . h = +-1, because K is a
regular fibre and mu is the meridian disc boundary.
(H) Hypothesis: rho is transitive on 4 points and rho(a), rho(b) are 3-cycles. Then Im rho lies in
A_4 and is transitive, so it equals A_4. Since k = 1 mod 3:
- ord(ab) = 1 gives b = a^-1, which is cyclic and not transitive.
- ord(ab) = 2 with k even gives a = b, which is not transitive.
- ord(ab) = 2 with k odd gives aba = bab, so b = t a t with t = ab in V_4. Now a^-1 t a = t' is
  another involution in V_4, because a 3-cycle fixes no involution of V_4. So t a t = a t' t = a t'',
  where t'' is the third involution. Hence ab = a^2 t'' = t, so a^2 lies in V_4, which is impossible.
- ord(ab) = 3 gives (ab)^k = ab, and the relation becomes aba = bab.
So rho(y) = ab is a 3-cycle, and rho(h) = (ab)^n = 1 because 3 | n.
Also rho(x)^2 = rho(h) = 1. If rho(x) = 1, then a = (ab)^-1, so b = a^-2 = a, which is not transitive.
Hence rho(x) is a double transposition.
Cycle types: rho(x) is (2,2), rho(y) is (3,1), rho(mu) is (3,1). This holds for every n = 3 mod 6,
with the same 24 pairs as at n=3. This was enumerated at each tested n; see s.3.

## 2. Seifert invariants, Euler number, H_1 (Lemma SF)
Setup. Let N be Seifert fibred over the disc D(2,n) with fibre h. Let N~ -> N be the 4-fold cover
given by rho. Because rho(h) = 1, each fibre lifts to closed fibres of degree 1. So N~ is Seifert
fibred, with h~ -> h of degree 1, over the cover B~_0 of the base determined by rho mod h. On
S^2 - {3 points}, this cover has local monodromies conjugate to powers, coprime to their orders, of
rho(x), rho(y), rho(mu). (The cone loop at the y-point is y^(-beta) with gcd(beta,n) = 1.) Its
local cycle types are therefore (2,2), (3,1), (3,1).
Riemann-Hurwitz: chi(B~) = 4*2 - (2+2+2) = 2, so the base of M_n is S^2.
Filling: M_n = N~ u (solid tori). On each boundary torus of N~ the filling slope is the lift mu~ of
mu^e, where e = 1 or 3 is the orbit length. On the lifted torus, mu~ . h~ = (e*1)/e = 1. So each
filled core is a regular fibre, and the fibration extends over M_n.
Euler number. Take fibred solid tori V_p around the x-fibre, the y-fibre and K, and a section sigma
of the (trivial) circle bundle over B_0 = S^2 - discs. Write m_p = alpha_p s_p + beta_p h. Choose sigma
with s_K = mu, which is allowed since mu . h = 1, so (alpha_K, beta_K) = (1,0). Then
e(S^3) = -sum beta_p/alpha_p. The order formula (below) gives 1 = |H_1(S^3)| = 2n|e|, since e=0 would
give b_1 = 1. So |e(S^3)| = 1/(2n). The preimage sigma~ of sigma is a section over B~_0. Let q be a
preimage of p with local degree r_q. Then T~_q -> T_p sends s~ to r_q s and h~ to h, and the meridian
m~_q = alpha~ s~ + beta~ h~ maps to c m_p, where c = r_q/gcd(r_q, alpha_p). So
  alpha~_q = alpha_p/gcd(r_q, alpha_p),   beta~_q/alpha~_q = r_q beta_p/alpha_p,
and e(M_n) = -sum_p sum_q r_q beta_p/alpha_p = 4 e(S^3). Hence |e(M_n)| = 2/n.
Multiplicities. Over x (alpha = 2): two points with r = 2, giving alpha~ = 1, 1. Over y (alpha = n):
r = 3 gives n/3, and r = 1 gives n. Over K (alpha = 1): 1, 1.
H_1. For base S^2, H_1 = <s_q, h | sum s_q = 0, alpha~_q s_q + beta~_q h = 0>. Eliminate the
regular fibres (alpha~ = 1), keeping the n/3 fibre also at n=3. What remains is a 2x2 relation matrix [[n/3, b1],[-n, b2']] in (s_1, h),
with gcd(n/3, b1) = 1. So its first elementary divisor is 1, and H_1 is cyclic of order
(n/3) * n * |e| = 2n/3. Since n/3 is odd, the order is 2 mod 4. At n = 3 this gives Z/2
(fibres of orders 1 and 3, so L(2,1) = RP^3), which is bl3's G_4 / A_1 model. QED.
Consequence. H_1(M_n) is finite, so H_1(Gamma) = 0, and A(z) = coker G_Gamma = H_1(link) = Z/(2n/3).
This uses the sequence 0 -> coker G -> H_1(link) -> H_1(Gamma) -> 0, with H_1(Gamma) free (bl3 review s.1).

## 3. Independent numerical corroboration (EXACT-COMPUTATION-SCOPED, new code path)
fox_xy_pari.py uses the torus presentation <x,y | x^2 = y^n> with mu = y^-k x. This differs from the
<a,b> presentation used by link_h1*.g (GAP), link_h1_rs.py (RS) and the reviewer's cover_chain_oracle.py.
It enumerates every pair (X,Y) in S_4 with X^2 = Y^n, rho(mu) a 3-cycle, transitive. It builds the
covering-complex boundary by lifting the relator word from each sheet, adds one lifted mu^e loop per
<mu>-orbit, and takes the Smith form in PARI/GP (matsnf). It also prints the s.2 prediction
prod(alpha~) * N/(2n), computed from the cycle types of rho(x) and rho(y), when rho(h) = 1.
Calibration (fox_xy_pari_small.log): with N=2 it gives Z/n = H_1(L(n,1)) for n = 3,5,7,9. With N=3
and transposition meridians (the dihedral cover of T(2,n), the fold-type control) it gives 0 = H_1(S^3)
for n = 3,9,15. In both cases the Seifert prediction agrees.
Results. For odd n <= 61, there are 24 reps exactly when n = 3 mod 6, and 0 otherwise. For all 167 values
n = 3 mod 6 with 3 <= n <= 999 (logs fox_xy_pari_small.log, fox_xy_pari_big_*.log): every rep has
H_1 = Z/(2n/3), b_1 = 0, cycle types (2,2) and (1,3), and the Seifert prediction is 2n/3.
This agrees with the GAP and RS logs (n <= 39) and with the reviewer's n <= 201. Each chunk ran under
timeout 120 (at most 36 s). The computation is a falsifier, not the proof; the proof is s.1-s.2.

## 4. Corollary EX-all (bookkeeping at general reduced d)
(P) PIN (P2) holds at every d in the datum. x|W^nu has degree 3 and exactly two simple critical places.
After an affine change, x|W^nu = t^3 - 3t with critical places t = +-1 and critical values x = -+2,
which are distinct. Each critical place is a unibranch A_(2m) cusp with n = 2m+1 = 0 mod 3, so
n = 3 mod 6 (n odd), and its local image is A_4 on an orbit O with |O| = 4 and 3-cycle meridians.
u = 0 and f = 1 give Y \ X = Z. So both cusps occur at every reduced d, and neither is a node or
coincides with the other. Each Z-point z_+-, over x = -+2, is a singular point of Y on Z. Its link is
M_(n_+-), by the local cover of the ball cut out by O (EX s.3, reviewed).
There is no d with only one such point: PIN (P2) forces two simple critical places for the cubic
x|W^nu, and two distinct critical places of a cubic have distinct critical values.
(S) By Lemma SF, A(z_+-) = Z/(2n_+-/3), and both have even order (2 mod 4).
The cusp range n <= 2d-3 from EX is no longer needed. No bound on n is used.
(C) LAT (applied to the subset {z_+, z_-}, allowed by review s.1) embeds Z/(2n_+/3) + Z/(2n_-/3) in
Q/Z. That sum contains (Z/2)^2, which is not cyclic, a contradiction.
Hence the sole-active A_6 PIN datum is excluded at every reduced d (5 | d, 3 not dividing d). With PIN
(d=5) and EX (d=10, 20), R7(v) is closed at its reviewed PIN scope once s.1-s.2 pass review.
Dimension-two input: (U), Ramanujam's unimodular boundary lattice of C^2, inside LAT, plus the
planar cusp monodromy from PIN. Lemma SF itself is local topology and holds for any source. It excludes
nothing unless LAT applies, which is why the C x C*, RK and Danielewski controls survive.

## Files
proof.md; fox_xy_pari.py (NSHEET, MUTYPE env for calibration); fox_xy_pari_small.log (calibration and
odd n <= 61); fox_xy_pari_big_{63,351,669,987}.log (n = 3 mod 6, 63..999).
