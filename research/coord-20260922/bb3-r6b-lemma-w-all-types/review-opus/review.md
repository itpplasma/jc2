# Fresh independent review: bb3-r6b-lemma-w-all-types (Lemma W at I=1, chirality, (4,10) e<=4, (4,10) cusps)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE. Claims (1)-(4) hold as stated, with one missing step supplied by an exact repair (R1 below).
- EXCLUSION (3), reviewed scope: an actual plane Keller map whose complete reduced nonproper divisor is irreducible, A1-normalized, of degree frame (4,10), with I=1 and e<=4, is excluded at every end level a2 in {1,...,19}.
- ROUTE: the exclusion does not use Lemma W (AP) or the author's enumeration. It follows the Luna (4,6) template: SP composition, then CAP-SI, then the bounded census, then transitivity; NODE_FREE covers the complement.
- REPAIR R1 (missing in the packet): the actual (4,10) level lies in the census range. a2 = 20-j = deg_t G(p(t),q(t)) >= 1, where G is the Y-approximate square root.
- (1) PASS: at I=1, (*) is literally (Lambda1) = Astra (3.1). Lemma W adds no filter at I=1. Lemma W itself remains AUTHOR-PROOF and is not consumed.
- (2) PASS, redundant for status: (4,6) e=3 is already Luna-closed. An independent Artin-representation oracle gives w_true=1 on all 5 C23_7 classes, so (*) fails there.
- (4) PASS (ECS): I independently confirmed the (2,9), (2,11) and (2,13) special curves with j=3 (a2=17) and their birationality. The cutoff 2e-1<=7 has no (4,10) analogue.
- OPEN: (4,10), I=1, e>=5 (the first case is a2=17, e=5, mu=10), all other types, and I>=2. rho(h)|M=1 at mu=2e is an observation, not a theorem.
- BASE: 3a495f80. Packet hashes match hashes.txt; proof.md sha256 c865ec36.
- AUTHOR != REVIEWER. No subagents were used. Every run stayed under 120 s. Files are in this directory.

## Frozen inputs and dependencies read
Packet: proof.md, calib.py, hm_test.py, one.py, cusp410.py and the six logs. All ten SHA-256 prefixes match hashes.txt.
Dependencies read, at their reviewed scopes:
- bb2-r6b-budget-coupling/proof.md (Lemma W, AP);
- bb2-r6-sp-composition-review (IPWS; I=1 at any (n1,n2) gives SP1/SP3, mu=2e and one (2,2e-1) cusp; N=0 goes to NODE_FREE);
- w7r3 CAP-SI with review-opus (IPWS; m'>=2, gcd(r,s)=1; cable end when gcd(m',j)=1);
- SI-bridge-B 02-result s.4.1 and its review-luna-20260922, i.e. graph node C_20260922_SI_MPRIME2_BOUNDED_END_COVER_EXCLUSION (IPWS);
- r6-special-infinity-max review-luna (end transitivity and the (4,6) composition template).

## 1. Claim (1): Lemma W at I=1 is (Lambda1)
At the SP entrance (IPWS, any type), every non-cusp singular point has exactly two smooth branches, with contact k_y and delta k_y.
The (2,2e-1) cusp has delta e-1, so N_k = g(J)-(e-1). Lemma W then gives w_inf = -(2(e-1) + 2N_k) = -2g(J) (mod e).
(Lambda1) = Astra (3.1) says rho(lambda)|M = rho(mu)^(-2g) on the e moved sheets, with the same g(J). Both statements are one congruence.
The sign convention agrees: see s.2, where the two routes give the same w on C23_7. Both are invariant under (mu,lambda) -> (mu^-1,lambda^-1).
Scope. This is an identification, not a new filter. (Lambda1) is reviewed wherever the SI chain's cap contract holds.
CAP-SI shows that the contract clauses need no two-pair hypothesis, given SP1/SP3, which hold at I=1 for every type. So the retirement stands as stated.

## 2. Claim (2): chirality (independent oracle on a different code path)
Oracle artin_oracle.g (GAP) differs from the packet on three counts:
- the knot group comes from the Artin representation <x_i | x_i = beta(x_i)> of the braid (s2 s1 s3 s2)^s s1^(a-2s), not from Wirtinger crossing propagation;
- the longitude comes from beta(x_j) = W_j x_pi(j) W_j^-1, with Lam = L0 x1^(-ab(L0));
- actions are found by LowIndexSubgroupsFpGroup (C23_7: 93 s) and, separately, by direct enumeration (cable_fast.g).
Calibration. For the trefoil braid s1^3, Lam*x1^6 is central in all 23 transitive reps of degree <=7, while Lam^-1*x1^6 is not (5 failures). For T(2,5), Lam*x1^10 is central.
So (x1, Lam) is the peripheral pair of the positive knot, the complex K_inf, up to the harmless global inversion. This holds uniformly in the convention.
Result for C23_7 at mu=6, e=3: 5 classes (both routes), with k(Lam)=1 on all of them (oracle_c23_tref.log).
So w_true = 1, which equals the ledger value, while (*) needs -10 = 2 (mod 3). This agrees with the author's calib.py reading (k_Lw=2, true lambda = Lw^-1).
Author's s.2(a) needs a small wording fix. For a < 2s the braid word is not positive. The conclusion still holds, because tau(C_{2,a}(T(2,s))) = 2tau(T(2,s)) + (a-1)/2 > 0 (Hom), so the mirror is not quasipositive.

## 3. Claim (3): (4,10), I=1, e<=4
Composition, checked clause by clause against the Luna (4,6) table:
(i) SP composition. mu=2e with one missing prime, residue one, index e, smooth Y and M=A1, for any (n1,n2).
(ii) CAP-SI. It applies with m'=2 and (r,s)=(2,5). Here j is the first odd exponent, so gcd(2,j)=1 automatically, and CAP-SI supplies the literal marked cap and the actual cable C_{2,a2}(T(2,5)), a2 = 20-j.
(iii) R1, level positivity. The census enumerates exactly a2 in {1,3,...,19} (a2 = 2rs - kappa). The packet never proves that the actual a2 lies there; the Luna (4,6) packet needed its Appendix A for exactly this step. Repair:
- F(x,Y) = prod_i (Y - q(t_i(x))) is monic of Y-degree 4, since birationality makes q have degree 4 over C(p).
- Its approximate square root G lies in C[x][Y], so G(p(t),q(t)) is a nonzero polynomial in t.
- Its degree is delta2 = m'rs - j = 20 - j. This is the Abhyankar-Moh identity already verified by the CAP-SI review oracle.
- Hence j <= 19, and since j is odd, a2 >= 1. The oracle approx_root.py gives deg_t G = 17 = 20-3 on all three curves of s.4.
(iv) Census range. mu=2e is 4, 6 or 8 with e<=4, which lies inside "mu<=6 all e, mu in {7,8} e<=4" for all (4,10) levels. This includes a2=13,15,17, which the census review rebuilt from its own oracle.
(v) Transitivity uses the Luna paragraph (generic projection, van Kampen). That argument uses no degree type.
(vi) With no multibranch point, the point N=0, NODE_FREE_EXCLUSION (IPWS, no degree or infinity restriction) applies.
Consequence. The author's own e=2 and e=3 arguments, via (*) and the class enumeration, are corroborative only. My direct enumeration (oracle_c25.log) reproduces them:
- (4,10), mu=4, e=2: 0 classes at every a2;
- mu=6, e=3: 18, 3, 15 and 3 classes at a2 = 5, 11, 15, 17, which is 39 in total, with k(Lam) = 2, 2, 0, 2;
- (Lambda1) passes 0 of the 39; (k+2a) mod 3 = 0 on all 39, i.e. rho(h)|M = 1.

## 4. Claim (4): special (4,10) curves with long cusps
My route, cusp_oracle.py, shares no series code with cusp410.py:
(a) The cusp type comes from the divided difference in U=t+s and V=ts. Solving Dp=0 for V(U) gives ord_U Dq = 4, 5, 6, so N = 1+2m = 9, 11, 13.
(b) Special infinity is read in the literal q-root frame u = q^(-1/10), not the author's p-root frame. The u^1 coefficient of u^4 p vanishes and the u^3 coefficient does not, so j = 3 and a2 = 17.
(c) Birationality: at x0 = 2/3 and x0 = -5/11, the four values q(t) over p(t)=x0 are distinct (squarefree resultant of Y-degree 4).
The retired implication in s.4 is therefore correct. A Luna-type cusp cutoff at 2e-1<=7 is false for (4,10).
The surviving cell (a2=17, B=10, e=5) is correctly left OPEN. (*) there reads k = -24 = 1 (mod 5), which matches the value -2a = -34 = 1 (mod 5) that rho(h)|M=1 would give.

## 5. Controls
The composition in s.3 fails at the right places:
- C*xC: W_X is not B^4 and there is no S^3 source end (CAP-SI A4).
- 3D control (docs/control-normalization.md): the nonproper set is a surface with no plane-curve Puiseux or approximate-root data (steps ii-iii), so no conclusion transfers.
- SI nine-sheet control: it has no Keller source, so SP1 fails. It also has m'=4, not (4,10).
- Danielewski and Briancon: no curve or no mate, so the entrance fails.
The plane-specific inputs are the A1 normalization of a plane curve, the approximate root in C[x][Y], and the source S^3 = boundary of B^4.

## 6. Minor points (no bad bridge)
- s.1 "for any type" rests on (Lambda1) being available, i.e. SP1/SP3 at I=1. Types with gcd(m',j)>1 lack only the cable-end recognition, not (3.1).
- The census's H_1=0 survivor at (4,10), a2=17, e=2 does not sit at mu=4. My oracle finds no mu=4, e=2 class, so it does not touch the I=1 cell.
- s.3 (rho(h)|M=1 at mu=2e) stays an observation. My oracle confirms it on 44 classes (39 of (4,10), 5 of (4,6)), which is not a proof.
- Recommended status: register (3) as INDEPENDENT-PASS-WITH-SCOPE including R1, and (4) as EXACT-COMPUTATION-SCOPED. (1) and (2) are retirement or calibration notes.
