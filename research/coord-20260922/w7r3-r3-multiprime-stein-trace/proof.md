# hM-prime Stein trace: consumer for FA/06 R3 (w7r3)

- Claim (Theorem T_hM): original Keller pair, actual X=A2 -> Y -> A2, complete irreducible C, coprime 2<=r<s, Y smooth, Y\X = hM>=3 disjoint smooth residue-one primes M_j=A1, C/201-202 + C/126, and the simultaneous hM-prime marked-cap interface. Then no such source exists.
- Status: AUTHOR-PROOF, CONDITIONAL on the hM-prime simultaneous cap interface (separate producer; not proved here). Lattice arithmetic EXACT-COMPUTATION-SCOPED (symbolic route and numerical Gauss-linking oracle agree; run.txt).
- Base commit: 827092b880452a8117444864cf4b86f4e44c39db (clean for all files read). Script sha256 f36279ff...709f.
- Depends on: C_20260921_R1_SMOOTH_TWO_PRIME_STEIN_TRACE_EXCLUSION (IPWS) sections 1, 3, 6 used verbatim with 2 -> hM; its section 4 is re-derived here for hM caps; Forstneric 2003 App. Thm II (QC in that packet); Seifert: a Seifert fibration of S3 has base S2 and <=2 exceptional fibres.
- New content: (4.2) for hM caps; hM-handle matrix (H.3); annulus sphere for any two regular caps; hM=3 two-exceptional pattern dies at e_i integrality.
- Control 1 (affine, three missing lines, Y={xz=y(y^2-1)(y-2)}): topology real (plane, B4, 3 handles, Q=-2 diag/-1 off, c1=0, adjunction equality). Fails at (H.1) = the Keller cap slope (2.4) of the two-prime packet: predicted diag 0 vs actual -2; Jac(x,z)=2(2tx-1)(t^2x^2-tx-1) not constant.
- Control 2 (punctured plane C*xC): source is not A2; fails at Step 0, the pair-level B4 (3.1): source boundary at infinity is not S3, so (4.2) and Pi|E|=1 are unavailable.
- Control 3 (C3, docs/control-normalization.md): no 4-dimensional trace; fails at Step 0 (no B4 / 2-handle picture, no surface adjunction for a 3-fold).
- Control 4 (Briancon): no Keller mate; fails at hypothesis line (no pair, no pi, no Y).
- Control 5 (RK factory, ideas.md section 3): Omega != C2; fails at Step 0 (3.1): the end of Omega is not S3 = boundary B4.
- Control 6 (Henon): mu=1, hM=0; hypotheses empty (no cap), theorem vacuous.
- First gap: the hM-prime simultaneous marked-cap/source-boundary interface (producer); then fresh independent review of this consumer.
- Stop: first checkpoint reached; no producer attempted; unrestricted JC2 remains OPEN.

## 0. What is reused verbatim

Notation of the two-prime packet P2 = research/frontier-prompts-20260921/R1-TUBE/
multi-prime-stein-e7d79aad-astra/proof.md. L0=r+s, e_j>=1 normal index of M_j,
d = mu - sum_j e_j retained degree.

* P2 section 1 (trivial regular-fibre action, o=1) never uses the number of missing
  primes: o divides mu, d, every n_p, and the source Euler identity forces o=1.
  The exterior cover has d + hM boundary tori; each missing prime is ONE torus
  (residue degree one) of cycle length e_j, kept even when e_j=1.
* The hM-prime interface (HYPOTHESIS) supplies what P2 section 2 supplies for two:
  hM disjoint one-ended closures Mbar_j meeting B_infty once, one completion V,
  one target isotopy and one source level flow fixing all hM corners, and the cap
  slopes, for each j,
      lambda_j = a_j m_j - h,   a_j = (L0-1)/e_j in Z_{>0}.           (H.1)
  (P2's construction has no step specific to two corners, but I do not claim it.)
* P2 section 3 with E_full = B_infty u Mbar_1 u ... u Mbar_hM: boundary blowups
  give W_X = V - int N(E_full) = B4 at pair level; restoring the hM disjoint normal
  disk bundles attaches hM smooth 2-handles along K_1 u ... u K_hM in the source
  S3, meridian of K_j = lambda_j, parallel m_j. H2(W_Y)=Z^hM on capped Seifert
  surfaces Sigma_j with [M_i].Sigma_j = delta_ij, and by the Keller volume divisor
  sum_j (e_j-1) M_j,
      c_j = <c1(T_Y), Sigma_j> = 1 - e_j.                              (H.2)
  W_Y is a Stein core of Y (same f0 + eps||i||^2 argument, independent of hM).

## 1. (4.2) for hM caps

Fill the retained tori by their meridians (m.h=1, regular fibres) and the hM cap
tori by lambda_j. Since lambda_j.h = a_j != 0 no filling is along the fibre, so the
Seifert fibration of the cover extends over the source S3, and the core K_j is a
fibre of multiplicity a_j. A Seifert fibration of S3 has base S2 and at most two
exceptional fibres (otherwise pi_1 surjects onto a nontrivial orbifold group,
exactly as in P2 (4.2)). With t inherited cone orders A_1..A_t >= 2:
      t + #{ j : a_j > 1 } <= 2.                                         (4.2')
This holds verbatim; the extra caps only add marked regular or exceptional points.
Hence at least hM-2 caps are regular (a_j = 1).

## 2. Euler, sign, and the hM-handle matrix

Base of the exterior cover: genus 0 (filled base is S2), d+hM boundary circles,
cones A_i; base-orbifold degree mu over the (r,s) disk orbifold:
      2 - d - hM - t + sum 1/A_i = mu (1/r + 1/s - 1).
Put Pi = D prod_j a_j (D = prod A_i) and E_fill = mu/(rs) - sum_j 1/a_j. Using
d = mu - sum e_j and e_j a_j = L0-1:
      L0 E_fill = 2 - hM - t + sum_i 1/A_i - sum_j 1/a_j < 0,
negative for every hM >= 2 (sum 1/A_i <= t/2, sum 1/a_j > 0). |H1(S3)| = Pi|E_fill|
= 1 (P2 (4.3); the Seifert order formula has one factor per exceptional fibre,
regular caps contribute 1). So E_fill = -1/Pi and
      L0 = Pi (hM - 2 + t - sum_i 1/A_i + sum_j 1/a_j).                   (4.4')
Transfer of [h_t] = rs[m_target] (fibre degree one) gives sum over all tori
[m] = (mu/rs)[h]; after the retained fillings, in H1(S3 - K) = (+)_j Z lambda_j,
substituting m_j = (lambda_j + h)/a_j from (H.1):
      [h] = -sum_j (Pi/a_j) lambda_j.                                     (4.5')
With h = a_i ell_i + (a_i n_i - 1) lambda_i and ell_i = sum_{j!=i} lk_ij lambda_j:
      Q_ij = lk(K_i,K_j) = -Pi/(a_i a_j)  (i != j),
      Q_ii = n_i = (1 - Pi/a_i)/a_i,      c_i = 1 - e_i.                   (H.3)
For hM=2 this is P2 (4.7) (checked). The off-diagonal entries equal the geometric
linking -alpha beta/(mu_i mu_j) of fibres of multiplicities mu_i, mu_j in the
standard (alpha,-beta) fibration of S3; the script verifies this on actual fibre
curves by numerical Gauss integrals (24 pairs), an oracle independent of (4.5').

## 3. (a) Two regular caps: closes hM >= 4, and hM = 3 with <= 1 exceptional cap

Let a_i = a_j = 1. Then Q_ii = Q_jj = 1 - Pi, Q_ij = -Pi, e_i = e_j = L0-1. The two
regular fibres K_i, K_j cobound an embedded annulus: the preimage of an arc in the
base S2 joining their points and avoiding all cone points and all other cap points,
so it is disjoint from every other K_k. Push its interior into B4, cap with the two
handle cores (coherent fibre orientation of all K_k follows from h = a_k K_k in each
cap solid torus). This is an embedded sphere S in the primitive nonzero class
Sigma_i - Sigma_j, with
      S^2 = (1-Pi) + (1-Pi) + 2 Pi = 2,   <c1,S> = e_j - e_i = 0.          (S)
Stein adjunction (P2 (6.1)) requires S^2 + |<c1,S>| <= -2; 2 > -2, contradiction.
No genus, framing integrality or size of e_j is used. By (4.2'), hM-2 >= 2 caps are
regular when hM >= 4; for hM = 3 two caps are regular unless exactly two caps are
exceptional (then t = 0). The census (hM=3..7, orders 2..13) finds S = (2,0) in all
1546 patterns with >= 2 regular caps.

## 4. (b) hM = 3, two exceptional caps a, b > 1, one regular cap, t = 0

(4.4') gives L0 = ab(1 + 1/a + 1/b + 1) = 2ab + a + b, so
      L0 - 1 = 2ab + a + b - 1 == b - 1 (mod a) == a - 1 (mod b).
(H.1) requires a | L0-1 and b | L0-1 (e_1, e_2 are positive integers), i.e.
a | b-1 and b | a-1. With a, b >= 2 this gives a <= b-1 and b <= a-1: impossible.
Equivalently the framings Q_11 = (1-b)/a, Q_22 = (1-a)/b are not both integers
(the same obstruction as P2's two-exceptional row, which survives the third,
regular handle unchanged). Census: 78 such patterns, all nonintegral, 0 survivors.
The primitive-sphere and 3x3 determinant routes are not needed.

## 5. Conclusion and scope

Every hM >= 3 pattern allowed by (4.2') is excluded: >= 2 regular caps by the
annulus sphere (S), the unique remaining pattern by e_j integrality. Together with
P2 (hM = 2) the smooth residue-one coprime multi-prime cell is excluded for every
hM >= 2, CONDITIONAL on the simultaneous hM-prime cap interface, exactly as P2 is
conditional on its two-prime cap. Where the plane enters: pair-level B4 (hence
source S3: (4.2'), Pi|E_fill| = 1, and the Stein core with H2 = Z^hM).
Where Keller enters: (H.1) cap slopes and (H.2) Chern vector; the affine control has
the same topology and fails exactly at (H.1)/(H.2).
Dimension two: 2-handles on B4, surface adjunction, and Seifert fibrations of S3;
none exists for the C3 control.
Non-claims: no cap producer, no singular Y, residue degree >= 2, reducible C,
special infinity; no review. Files: check_multiprime.py, run.txt (exit 0).
