# Fresh independent review: hM-prime Stein trace (w7r3, FA/06 R3)

- Verdict: INDEPENDENT-PASS-WITH-SCOPE for the consumer implication "hM-prime simultaneous marked-cap interface => no source"; the source exclusion itself stays CONDITIONAL on that interface (unproduced, unreviewed).
- Reviewed claim: T_hM of proof.md: actual Keller pair, X=A2 -> Y -> A2, C complete irreducible coprime 2<=r<s, Y smooth, Y\X = hM>=3 disjoint smooth residue-one A1 primes, C/201-202 + C/126, plus the hM-prime cap interface (H.1)-(H.2) and pair-level B4. Then no source.
- Frozen inputs (base 827092b8, dir untracked): proof.md cf172fab..3ff9, check_multiprime.py f36279ff..709f, run.txt 375a9beb..0887. Author script rerun: exit 0, output identical to run.txt.
- First bad bridge: none inside the stated scope.
- Dependencies: P2 = C_20260921_R1_SMOOTH_TWO_PRIME_STEIN_TRACE_EXCLUSION (IPWS; sections 1, 3, 6 are count-free); Forstneric 2003 App. Thm II (QC in P2); Seifert classification of S3 (standard, quoted in P2 (4.2) without its own receipt). NOT reviewed: the hM-corner adapter (P2 section 2 generalised).
- Own oracle: review-opus/oracle.py, oracle-run.txt (exit 0), different code path (raw-parameter census, exact nested-torus linking, divisibility brute force).
- Controls: each fails at the line named in section 4 below; none passes the decisive step.
- Scope excluded: singular Y, residue degree >=2, non-A1 M_j (R4/R5), reducible C, special infinity, the producer.
- Consequence: with P2, the smooth residue-one coprime multi-prime cell is excluded for every hM>=2, conditional on the respective cap interfaces.
- Unrestricted JC2: OPEN.

## 1. Reconstruction

Step 0 (o=1, P2 section 1). The Euler identity 1 = mu chi(A2-C) + d chi(C-Sing) + sum n_p and the centrality argument never count missing primes. Residue degree one gives one torus per M_j of cycle length e_j; the cover has d + hM boundary tori, total degree d + sum e_j = mu. Checked.

(4.2'). Retained tori filled by meridians (m.h=1), caps by lambda_j with lambda_j.h = a_j != 0, so the fibration extends to the source S3 = boundary of the pair-level B4; K_j is a fibre of multiplicity a_j. A Seifert fibration of S3 has base S2 and <= 2 exceptional fibres, so t + #{a_j>1} <= 2. Correct.

Euler/sign. Base of the cover: genus 0, d+hM holes, t cones: 2-d-hM-t+sum 1/A_i = mu(1/r+1/s-1). I rederived by hand: with d = mu - sum e_j and e_j a_j = L0-1 one gets e_j - L0/a_j = -1/a_j and L0 E_fill = 2-hM-t+sum 1/A_i - sum 1/a_j, strictly negative for hM>=2. E_fill is additive over fillings (each cap slope a_j m_j - h shifts the m-filled Euler number by -1/a_j; mu=1, no caps returns the (r,s) knot value 1/rs), so |H1(S3)| = Pi|E_fill| = 1 gives E_fill = -1/Pi and (4.4'). Correct.

(4.5')/(H.3). Transfer rs sum[m] = mu[h]; after retained fillings, sum_j m_j = (mu/rs) h rationally; with m_j = (lambda_j + h)/a_j this gives h = (1/E_fill) sum lambda_j/a_j = -Pi sum lambda_j/a_j, integral since H1(S3-K) is free. Comparing with h = a_i m_i - lambda_i, m_i = ell_i + n_i lambda_i (m_i.lambda_i = +-1 since m.h=1) gives lk_ij = -Pi/(a_i a_j) (an integer: D prod_{k!=i,j} a_k) and n_i = (1-Pi/a_i)/a_i. hM=2 reduces to P2 (4.7). Correct.

(H.2). pi^*(dP^dQ) is a section of K_Y with divisor sum (e_j-1)M_j, [M_j].Sigma_i = delta_ij, so c_i = 1-e_i. Correct.

(S). Two regular caps: K_i, K_j are regular fibres, oriented as h (in the cap solid torus h = a_k [K_k]). The preimage of a base arc avoiding cones and other cap points is an annulus with boundary K_i - K_j, disjoint from all other K_k; pushed into B4 and capped by the two handle cores it is an embedded sphere in the primitive class Sigma_i - Sigma_j. S^2 = 2(1-Pi) + 2Pi = 2, <c1,S> = e_j - e_i = 0 (both e = L0-1). Forstneric (6.1) for a nontrivial sphere needs S^2 + |c1.S| <= -2. Contradiction. S lies in W_Y, a Stein core of the affine smooth Y (P2 section 3, count-free).

Pattern completeness. hM>=4: at most 2 exceptional caps, so >=2 regular. hM=3: k=0 or 1 exceptional caps leave >=2 regular; k=2 forces t=0 and L0 = ab(1+1/a+1/b+1) = 2ab+a+b, so a | L0-1 iff a | b-1 and b | a-1, impossible for a,b>=2 (equivalently framings (1-b)/a, (1-a)/b not both integral). Complete.

## 2. Independent oracle (review-opus/oracle.py, exit 0)

(R) Starts from raw source data (r<s coprime <30, hM=3..5, e_j | r+s-1, t<=2, A_i<=11), solves the base Euler equation for mu, requires integral mu >= sum e_j and Pi|E_fill|=1, without using the closed form (4.4'). 207 survivors of this arithmetic, every one with <=2 exceptional fibres, E_fill = -1/Pi, and >= 2 regular caps (distribution 2:76, 3:72, 4:43, 5:16). So arithmetic alone does not exclude; the annulus sphere is load-bearing and always available.
(T) Exact linking of fibres of (e^{iPth}z1, e^{-iQth}z2) via nested tori, lk = q_inner p_outer (sign fixed by complex orientation: Hopf (1,1) gives +1), framing from lambda = a m - h with the pushed-off fibre. 532 configurations reproduce (H.3) exactly and S^2 = 2. This is exact integer arithmetic, unlike the author's Gauss integrals.
(C) No a,b in [2,400] divide 2ab+a+b-1 simultaneously.

## 3. Applicability and dependency closure

Actual pair: Y is the finite normalizer (frontier notation X = C^2 u Z), with the M_j = Z_i disjoint A1s as in Budget (A); the extra hypotheses (Y smooth, f_j=1, C irreducible coprime) are the R3 subcell of the FA/06 partition (R4/R5 cover the rest). The plane enters at the pair-level B4 (hence source S3, (4.2'), |H1|=1, H2(W_Y)=Z^hM); Keller enters at (H.1) (sign of -h, integrality of a_j) and (H.2). The hM-corner adapter is plausibly count-free (one target isotopy, one source flow vanishing on all corners, N > max k_j, C/126 disjointness and single attachment for each prime), but it is NOT reviewed here or in P2; the author correctly keeps it as a hypothesis.

## 4. Controls (where each fails)

- Affine three-missing-line Y={xz=y(y^2-1)(y-2)}: I checked by hand that the embedding (x,t)->(x,xt,t(x^2t^2-1)(xt-2)) misses exactly the lines x=0,y=1,-1,2. Lattice -2 diag/-1 off = the slope lambda = m + h, not m - h: fails (H.1) (Keller predicts diag 1-Pi = 0). Its annulus sphere has (-2, 0), adjunction equality, so it passes (S) as it must. Jacobian nonconstant.
- Punctured plane C* x C: fails Step 0/(3.1): the source end is not S3, no pair-level B4, so (4.2') and |H1|=1 fail.
- C3 control: no 4-dimensional trace, no surface adjunction; fails at (3.1).
- Briancon: no mate; fails at the hypothesis line (no pi, no Y).
- Henon: mu=1, hM=0; theorem vacuous.
- RK factory: Omega is a proper open subset of C^2; its core is not B4; fails at (3.1).

## 5. Remarks (non-blocking)

1. The Seifert S3 classification should get a QC receipt when the graph node is written (inherited from P2).
2. The author's Gauss-linking oracle checks consistency of (H.3) with the geometric model, not the transfer itself; oracle (R) supplies the raw-parameter check.
3. Next step: produce and freshly review the hM-prime simultaneous marked-cap interface; only then does R3 (smooth, f=1, A1) close at IPWS.
