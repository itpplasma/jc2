# R_k same-type sector: inactive caps have a_M = r+s-1, and the (hM+u_C)-cap census excludes the sector (w9r3, checkpoint 1)

- CLAIM (Theorem K). Keller pair, X=A2 -> Y -> A2, Y smooth, D = B u C_2..C_k (k>=2), all of ONE coprime type (r,s), 2<=r<s, one place each, pairwise distinct kappa (R_k, registry l.139; transverse nodes and the product are NOT used), B the only ramified component, B-missing primes smooth A1 with f_j=1. Then: (i) every inactive missing prime M has f_M=1, C_i is immersed, and its cap satisfies h = a_M m_M - lambda_M with a_M = rs - 2delta(C_i) = r+s-1 (Lemma I); (ii) the census over all N=hM+u_C caps leaves exactly one (4.4') pattern (hM=u_C=1, t=0, a_B=1, a_M=r+s-1), killed by the square-0 axis sphere of P2 (5.6) at A=1. No such pair exists.
- STATUS: AUTHOR-PROOF, CONDITIONAL on Theorem O(c) of w9r2 (AUTHOR-PROOF, unreviewed) and on the transfer of the CAP_hM/S1 cap interface to inactive corners (s.3, author reading). Slope and census: EXACT-COMPUTATION-SCOPED (check_inactive_cap.py sha256 eb6e0fb7...6b01, run.txt 15 PASS, exit 0): exact resultant counts + numerical Gauss linking on two instances; census over 423696 patterns.
- BASE: deb9326f (shared dirty tree; only the files named in the task were read). Writes only this directory. Not a duplicate: registry l.139/249/343 list R_k as reduction only; 08-coverage has R7 RED; connector seifert-cap-amplification (Theorem T) needs the (T2) slope for every cap, which it proves only for B-missing primes (Adapter A); Lemma I supplies it for inactive caps.
- DEPENDS-ON: w9r2 s.1 (0.2), Theorem O(c), (3.1), (3.3); T_hM s.1-2 ((4.2'),(4.4'),(4.5'),(H.3)); P2 = R1-TUBE/multi-prime-stein-e7d79aad-astra s.5 (5.4)-(5.6), s.6 (6.1) (IPWS scoped); CAP_hM rows 2b-2d, 4-6, 7d (IPWS); w9r1 s.1 table; Theorem A (IPWS); R_k Step 2 (C^1 cone limit: each K_i is isotopic to a regular fibre).
- CONTROL C*xC: dW = S1xS2, so no pair-level B4 and no Seifert S3 (S1 Lemma 1.1); fails at s.3 (T1) before the census.
- CONTROL Danielewski etale A2 -> Y_(l+1): target not A2, no torus-knot link at infinity: fails s.2 step (a) (no K_i regular fibre, no ZvK).
- CONTROL free-swap Danielewski model (w9r2 s.2): o=2 is allowed there; it fails Theorem O(c), whose line "K_c isotopic to a Seifert fibre in S3_R \ K_B" needs the target plane. Lemma I step (a) needs o=1 and fails with it.
- CONTROL RK factory (r1-rk-controls-t123): source Omega != A2, so dW_X != S3: (4.2') and Pi|E_fill|=1 unavailable (s.3). C3 control: no 4-dim trace, no surface adjunction (s.4 fails at the axis sphere).
- CONTROL Briancon: no Keller mate, fails at the hypothesis line (no rho, no Y). Henon: mu=1, D empty, vacuous.
- PLANE enters: S3 = dW_X (Seifert S3: <=2 exceptional fibres, all unknots; Pi|E_fill|=1), chi(X)=1 and Theorem A (missing curves disjoint A1, used for etaleness along inactive M) and ZvK in Theorem O(c). BUDGET (B) does not enter the census; in w9r2 it enters only via (F_red), which case O(c) does not use.
- FIRST GAP: independent review of (a) Theorem O(c) and (b) the inactive-corner transfer (s.3), in particular the sign of lambda_M relative to (H.1); the census itself is finite arithmetic plus reviewed P2/T_hM clauses.

## 1. Setting

Notation of w9r2 and T_hM. L0=r+s, A:=L0-1. Each K_i (link of C_i at infinity) is, up to isotopy in S3_R minus the other
components, the regular fibre y^r = kappa_i x^s of the (r,s) weighted fibration (distinct kappa = distinct points q_i on the
central exceptional curve E; R_k Step 2). Two distinct regular fibres link rs times (= #(C_i n C_j) = rs, Bezout).
Every missing prime over C_i (i>=2) has e=1 (Keller corollary of R_k). u_C = number of these, u_C >= k-1 >= 1; hM >= 1.

## 2. Lemma I (inactive cap slope)

Let M be an inactive missing prime over C_i, K~_M its end knot in dW_Y. Then (a) f_M = 1 and K~_M -> K_i has degree 1;
(b) C_i has only smooth branches (immersed A1); (c) with m~ the lifted meridian and ell_fib the fibre parallel of K~_M,
lambda_M = ell_fib - A m~, so a_M = |lambda_M . h~| = A = r+s-1, and h = a_M m~ - lambda_M after orienting lambda_M as in (H.1).
Proof. (a) Theorem O(c) holds for every C_i, so o=1: rho(h_B)=1. K_i is freely homotopic in S3_R \ K_B to h_B, so rho(K_i)=1
and every lift of K_i closes after one turn. M = A1 has one place, M -> C_i^nu = A1 has degree f_M and is totally ramified at
infinity, so K~_M -> K_i has degree f_M; hence f_M = 1 and M -> C_i is the normalization.
(b) By w9r2 (0.2) (purity + Theorem A disjointness) pi is etale at every point of M. At y in C_i, a point x of M over y maps a
neighbourhood of x biholomorphically onto one of y, carrying the smooth germ (M,x) onto a branch of C_i. With f_M=1 every branch
arises so, hence all branches are smooth.
(c) Removing N(M_R) from W_Y (M_R = M n pi^-1(B_R), a disk) replaces N(K~_M) by M_R x S1 (w9r2 (3.1)); its meridian lambda_M
is the M_R-framed parallel of K~_M. The normal bundle of M is the pullback of that of the immersion C_i^nu -> C2 (etale along M),
and pi identifies N(K~_M) with N(K_i) together with fibre parallels (lifted fibration, degree 1). So the framing difference is
computed downstairs: disk framing of the immersed complex disk = 2delta(C_i) (each positive double-point pair contributes 2),
fibre framing = rs. For a rational curve with one place at infinity of coprime type (r,s), 2delta = (r-1)(s-1). Hence
lambda_M = ell_fib + (2delta - rs) m~ = ell_fib - A m~, and lambda_M . h~ = -A (m~ . h~ = 1). QED.
Consistency: this equals CAP row 7e at e=1 (a = (r+s-1)/e), and w9r1 row 6 (k = e b + r + s - 1 per corner, adjunction on
Mbar only) holds at the inactive corner q_i verbatim. The sign agrees with the B-missing e=1 cap because both are the same local
model: an etale-at-the-end complex disk ending on a regular fibre, framing below the fibre framing by A.

## 3. Transfer of T_hM s.1-2 to N = hM + u_C caps

(T1) S3 = dW_X is dW_Y surgered along hM B-caps and u_C inactive caps (w9r2 (3.1)). All inactive K~_M are regular fibres
(Lemma I(a)), their slopes have lambda.h = A != 0, so the lifted fibration extends: S3 Seifert with cones = t inherited orders
A_i, B-caps a_j = A/e_j (H.1), inactive caps a_M = A. This is w9r2 (3.3); (4.2') reads t + #{caps with a>1} <= 2.
(Euler) Drilling a regular fibre and refilling along its meridian m~ (a section curve, m~.h~=1) returns dW_Y, so each inactive
cap changes the rational Euler number exactly like a B-cap: E_fill = mu/(rs) - sum_j 1/a_j - u_C/A. The base identity
2 - d - hM - t + sum 1/A_i = mu(1/r+1/s-1), with d = mu - sum_j e_j over B's tube (w9r1 row 7c), is unchanged. With L0/A = 1 + 1/A:
    L0 E_fill = 2 - N - t + sum_i 1/A_i - sum_{all N caps} 1/a,
i.e. T_hM's formula with hM -> N and e_M := 1 (e_M a_M = L0-1). Pi|E_fill| = 1 and E_fill < 0 give (4.4') with N caps.
(4.5') Downstairs H1 of the link exterior: [h] = rs(m_B + sum_i m_i) (every component is a regular fibre, lk = rs). Transfer
gives mu[h~] = rs(sum_{B-tori} m~ + sum_{lifts of K_i} m~); retained tori die, caps give m~ = (lambda + h)/a. Hence
[h] = -sum_{all caps} (Pi/a) lambda, and (H.3) Q_ii = (1 - Pi/a_i)/a_i, Q_ij = -Pi/(a_i a_j), with c_M = 1 - e_M = 0
(inactive primes add nothing to K_Y; w9r2 (3.4)). All N handle cores are disjoint normal disks (CAP row 7d, S1 s.1).

## 4. Theorem K (census)

Every inactive cap is exceptional (A = r+s-1 >= 4). By (4.2'): u_C <= 2.
- u_C = 2: t = 0 and all B-caps regular; (4.4'): L0 = A^2(2hM + 2/A) = 2hM A^2 + 2A > A+1. Impossible.
- u_C = 1, t = 0, one B-cap a > 1, rest regular: L0 = aA(2hM-2) + a + A = A+1 forces a = 1 - aA(2hM-2) < 2. Impossible.
- u_C = 1, t = 1, all B-caps regular: L0 = A_1(2hM A + 1) - A = A+1 needs A_1(2hM A+1) = 2A+1, but A_1 >= 2, hM >= 1 give A_1(2hM A+1) >= 2(2A+1). Impossible.
- u_C = 1, t = 0, all B-caps regular: L0 = A(2hM - 1) + 1 = A+1 forces hM = 1. Unique survivor:
  N=2, caps (a_B, a_M) = (1, A), e_B = A, e_M = 1, Pi = A. (H.3): Q = [[1-A, -1], [-1, 0]], c = (1-A, 0).
  This is exactly P2 row "one regular, one exceptional" (5.4)-(5.6) at inherited order 1 (L0 = 2aA - a + A with A_P2=1, a=A).
  The exceptional cap J_M is the axis of a Seifert fibration of S3 with one exceptional fibre, hence an unknot; its capped
  disk is an embedded sphere Sigma_M, primitive in H2(W_Y)=Z^2, with Sigma_M^2 + |<c1,Sigma_M>| = 0 + 0 = 0 > -2,
  violating Stein adjunction (6.1) for spheres (P2: "When A=1 this is 0, even though e_1=1").
All cases die, for every k, hM, u_C and every coprime (r,s). QED (conditional as in the card).
Remark: the u_C = 2 case also dies because S3 has no two exceptional fibres of equal multiplicity A >= 2 (coprimality).

## 5. Exact checks (run.txt; timeout 120, total ~25 s)

Part A (sympy, exact). (2,3): B = y^2-x^3, C = nodal cubic x=t^2-1+3/7, y=2t(t^2-1)+2/5 (kappa 4, in the R_k sector):
#(B n C) = 6 transverse, away from the cusp and the node; fibre framing #(C n C'') = 6 for a kappa-5 translate; Sing C = one
node (delta = 1); ordered double-point pairs 2; translate route #(C n (C+v)) - #tangencies = 4 - 2 = 2 = 2delta. a_M = 6-2 = 4.
(3,4): generic immersed (t^3+2t/3, t^4-5t^2/4+t/3): no cusps, 6 ordered double-point pairs (2delta = 6), fibre framing 12
against a kappa-1/16 neighbour. a_M = 12-6 = 6 = r+s-1.
Part B (numerical Gauss linking on S3_R, stereographic projection, independent of Bezout): (2,3), R=400: lk(K_C,K_B) = 6.0000,
lk(K_C,K_fib) = 6.0000, lk(K_C, Hermitian-normal disk push-off) = 2.0000, one common sign. (3,4), R=3000: 12.0000 and 6.0000.
So the disk framing lies below the fibre framing by exactly r+s-1 in both instances (sign as in Lemma I(c)).
Part C (census, exact fractions): 2<=r<s<=9 coprime, hM<=4, u_C<=3, t<=2 with cone orders 2..13, B-caps a_j | A:
423696 patterns; (4.2') kills 422408, (4.4') 1269; the 19 survivors are exactly (hM,u_C,t,a_B) = (1,1,0,1), one per (r,s);
(H.3) integral for all 19; all 19 killed by the axis sphere; 0 survivors. Matches s.4.

## 6. Scope and non-claims

Scope: same coprime type (r,s) for all k components at one point at infinity with pairwise distinct kappa, Y smooth, B-missing
f_j = 1, one ramified component. Transversality of mutual points and the product pi_1 (R_k) are not used; so the result also
covers non-nodal mutual contacts of such curves, provided Theorem O(c) applies (it does: K_c is a regular fibre).
Not covered: C_i of another type or with an exceptional-fibre link (a_M differs; e.g. lines are anyway absent from S_F,
strategy-review-20260922-coordinator.md l.53-54, source not re-checked), same kappa (separated/JSJ case of w9r1), singular Y (R5),
special infinity (R6). No review, no graph or registry change; JC2 remains OPEN.
Next: fresh review of Lemma I (sign and the corner transfer) and of Theorem O(c); then the coordinator may record R_k closed at
that scope. Files: proof.md, check_inactive_cap.py, run.txt.
