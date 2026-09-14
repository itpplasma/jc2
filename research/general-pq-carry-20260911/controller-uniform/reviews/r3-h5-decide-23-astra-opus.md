# Review: r3-h5-decide-23-gpt-6-astra-pro-20260914.md (Claude Opus, 14 Sep 2026)

Worktree scratchpad/wt/h5 at d94af78 (note SHA256 e6c08206..., checker SHA256
258ea9cf... as stated in the note; U3 note blob 3c217de0 and U3 review blob
6279e5d7 verified with git hash-object). Checker: 144 checks PASS in 6.4 s
(log h5-checker.log). Independent oracle: oracle_r3_h5_decide_23_astra_opus.py (repository copy), 65 checks, 0 failures,
about 12 s (log h5-oracle.log).

VERDICT: CONDITIONAL-PASS (hypotheses: (H1) the (2,3), d=6 support and both
faces H5 (1)-(4) including the p=4m -> 6m rescaling of the Type-II source
input, which the note itself declares an explicit hypothesis, not a coverage
theorem; (H2) the H5 fixed-case reduction as reviewed (endpoint normal forms
(8),(10), residual rows (12)-(13), the positive-row membership condition (1)
of H5 section 4) and U3 sections 2-3 as reviewed CONDITIONAL-PASS; (H3) the
claim is read exactly as stated: AUTHOR PROOF of NECESSARY conditions on
solutions of H5 (12)-(13) with c*lambda*kappa != 0, namely (u-lambda)^17 | f_11
and the regular-multiplier criterion of section 3; no emptiness of the full
system, no dimension statement, no statement for any other (m,n), d, or
corner. Under (H1)-(H3) I found no unsupported inference in sections 1-4.)

FIRST GAP: none within the claimed scope. The terminal claim of the packet
(emptiness for c*lambda*kappa != 0) is OPEN exactly where the note says:
"OPEN: decide q=2,...,13, i.e. nu_lambda(f_11)=17,...,28 ... The first
unsupported implication is that these data produce regular H with
deg_v(F-H^2)<=2 and vanishing of the modes (10)". Two points are correct but
should be written out at integration: (a) section 4.3 for j>=4 is the FIRST
load-bearing use of positive-row regularity in the whole H5/U3 chain (the
delta^-1 pole is placed at v^(2j-7) with 2j-7 in {1,...,13}, i.e. in
g_1..g_13, regular only by the membership condition (1) of H5 section 4;
j=2,3 use g_-3, g_-1); the note says "regular band" without naming the
condition. (b) section 4.2 proves "r>=omega" by contradiction; in the case
where a mode k in K is the unique minimum the contradiction is independent
of r (it is A_k=0), which is fine but the sentence "We conclude r>=omega"
hides that the same argument also kills every A_k with -Tk/3 <= W.

SUB-RESULTS:
 1. Sourced prefix (4)-(7): rows t=10..0 force S = S_0 + sum D_i F^(-i/6),
    [v^-l]S = g_-l (1<=l<=10), s_-11 = -kappa N/(12 B^6), and M s_-11 has
    leading term kappa/(18 lambda^3) delta^-14. Scope (2,3), d=6. Status:
    correctly cited from U3 section 2 (reviewed) and re-verified here
    (oracle A1-A3). PROVED-HERE under (H1)-(H2).
 2. Section 2 first cut: nu_lambda(f_11) >= 15; b = f_11/(2M) polynomial,
    u^3 | b, deg b = 16, leading -18c; q = nu(b) in {0,...,13} is an
    exhaustive stratification. Scope (2,3), d=6. Status: cited from U3
    section 3 (reviewed), re-verified (oracle T0: nu(s_-1) = 19k-525 for
    k=0,2,5,14 with all 15 modes random; A8: [v^11]L^6 = -36c u^34).
    PROVED-HERE under (H1)-(H2).
 3. Section 3 regular-multiplier criterion: if H in R[v,v^-1] has top
    M v^6, deg_v(F-H^2) <= 2, the modes K={8,7,5,4,2,1,-1,-2} vanish, and
    s_-10..s_-1 and all s_j (j>=0) are regular, then D_4 = D_5 = 0 and
    M s_-11 is regular, contradicting (7) unless kappa = 0. Scope: the fixed
    d=6 system, any such H (negative v-powers allowed). Status: PROVED-HERE.
    Oracle C2 verifies identity (11) coefficientwise for every v^i, i>=-5,
    with a cube root of H built from its definition; C1 gives pole orders
    exactly 5 (D_4/B) and 10 (D_5/B^2) and [v^-5](HS) regular; C3, C4 show
    d=3 or A_8 != 0 make M s_-11 polar (hypotheses load-bearing).
 4. Section 4.1 initial square faces: q=0: eta = alpha^2/4, nu(E_10) >= 1;
    q=1: nu(f_10) in {0,1} impossible, nu(f_10)=2 forced, eta = alpha^2/4,
    nu(E_10) >= 3; H = M v^6 + b v^5 has face M_0 z^6 (1+beta/z), beta != 0.
    Scope q=0,1 only. Status: PROVED-HERE (oracle B1: orders -375, -361,
    -333/-347 exactly as predicted; B2; A5, A6 recurrence (12) and c_4 from
    the defining series).
 5. Section 4.2 monomial steps with every tie: for q=0,1 and j=10,...,1,
    nu(E_j) < omega is impossible; tie list (2,5,-1),(4,10,1),(7,5|6,5),
    (9,10|11,7) is exactly the set of ties; the two-row determinant vanishes
    iff k=-3, not in K; for q=0 the rows absorb (nu(E_j) >= 15 = nu(M)).
    Scope q=0,1. Status: PROVED-HERE (oracle B3 orders 2r-337, 2r-351 at
    j=10; A7 determinant; I1 exhaustive tie enumeration; I4 relative weights).
 6. Section 4.3 boundary r = omega = 14 (q=1), j=10,...,2: excluded, by the
    z^-9 tail when eta != beta*eps and by a delta^-1 pole at v^(2j-7) when
    eta = beta*eps; W = 97-28j ties with no mode. Scope q=1. Status:
    PROVED-HERE (oracle B4-B6 at j=10,9,5,3,2: nu(s_-9) = W-126 exactly in
    the tail case, nu(s_(2j-7)) = -1 exactly in the tail-vanishing case,
    regular at r=15; I2 no ties; I3 the order is omega-15 = -q identically).
    Uses positive rows g_1..g_13 for j>=4 (see FIRST GAP (a)).
 7. Section 4.4 and (15): all modes in K vanish for q=0,1; the strata q=0
    and q=1 are empty when kappa != 0; hence f_11 = u^6 (u-lambda)^17 H_11,
    deg H_11 = 11, leading -36c. Scope (2,3), d=6, c*lambda*kappa != 0, under
    (H1)-(H3). Status: PROVED-HERE (oracle D3/D4: a surviving mode k gives
    nu(s_-9) = -Tk/3 - 9 omega exactly for every k in K and D_1, D_2; D1/D5:
    the endpoint H of both chains satisfies the section 3 LHS regularity).
    Note that U3 had (u-lambda)^16; the improvement is exactly the q=1 stratum.
 8. Section 5 periods (16) and the count "22 of 270": cited from U3 section
    5 (reviewed); the count is consistent (17 from f_11 plus 5 pivots). Status:
    CONDITIONAL on U3 (H2); not re-derived here.
 9. Section 5 local control at b-order two (H = d^15 v^6 + d^2 v^5,
    E = d^14 v^10 + d v^9): E^2/H = d^13 v^14 + v^13 regular, E^3/H^3 =
    d^-3 v^12 polar. Status: PROVED-HERE as an obstruction record (oracle D6);
    it proves nothing about the stratum q=2 either way, as the note says.
10. Jacobian-zero controls P = H_q^2+1, Q = H_q^3 realise every stratum
    q=0..13 with kappa=0 and pass every step of sections 2-4: verified here
    for q=0,1,2,5 in the chart (oracle E1: nu(f_11) = 15+q, s_-10..s_-1
    regular, s_-11 = 0). So the q=0,1 exclusion is exactly a kappa != 0
    statement, located at (7). Status: PROVED-HERE (control).
11. Terminal claim of the packet (the (2,3), d=6 system is empty for
    c*lambda*kappa != 0, all strata): OPEN for q=2..13. Status: UNSUPPORTED
    as a theorem, and not claimed. No all-n, all-m, all-d, all-j statement
    is made; section 5's "instances of the universal mechanism" is
    descriptive only and says so.

CITATIONS:
 - H5 note h5-laurent-d6-gpt-6-astra-pro-20260914.md, (12)-(13), sections
   1-5 (support (4), faces (2), rows (5), G_+ (8), G_- (10), membership
   condition (1) of section 4): OK; used at the fixed (2,3) scope with the
   rescaling hypothesis (H1) stated in the note's packet. OK.
 - U3 note (blob 3c217de0) sections 2-5 and its Opus review (blob 6279e5d7,
   CONDITIONAL-PASS): OK, both hashes match at worktree HEAD; the prefix
   (4)-(7) and the first cut are restated correctly; the review's requested
   step (a) ("a correction never realises the minimum") is now explicit in
   section 4.2; step (b) (translated constants) is avoided because no
   translation is made. OK.
 - "The integrated U3 note has >= 16": U3 section 4 excludes the unit-b
   stratum only; this note adds q=1. Consistent. OK.
 - 6 P_2 = b_(3,1) + 30c b_(2,1) + 495c^2 b_(1,1) - 178800 c^3 lambda:
   identical to the identity the U3 review verified exactly. OK (not
   re-derived here).
 - Abhyankar 1994 Lemma 3.5 Remark 1: J(C,D) = C verified from the source
   definition (oracle A4). OK.
 - Checker SHA256 258ea9cf...: matches the file; 144 checks pass. OK.
 - packets/r3-h5-decide-23.md: the note's TERMINAL CLAIM restates the
   packet's; the note reports OPEN. OK.

CONTROLS:
 - Completion f+alpha*w (no descent): sections 1-4 use polynomiality of
   g_-10..g_-1 (descent of N_k) and of g_1..g_13 (membership); the control
   is outside the hypotheses; argument unaffected.
 - Max's finite-row family: violates f_12 = B^6, used in (4), (8) and every
   face; outside scope.
 - (32,48) near-Keller and extreme-row controls: other degree pairs, not
   replayed (the note says so); not applicable to a d=6 statement.
 - Jacobian-zero compositions P = H_q^2+1, Q = H_q^3: satisfy support, both
   faces, kappa = 0, nu(f_11) = 15+q, and every step of sections 2-4 (oracle
   E1). With kappa = 0, (7) is vacuous and section 3 ends in "M s_-11 regular"
   which holds (s_-11 = 0). The controls locate the kappa-dependence at (7)
   exactly and show the strata are nonempty for kappa = 0; the note states
   this correctly and does not call them Keller counterexamples.
 - Automorphisms P = x+y^n, Q = y+P^k: lack the prescribed faces; outside
   scope; not excluded for poles, as the note says.
 - Abhyankar weight-(1,0) control C = x^2 y (y+1)^3, D = x y (y+1), dC^dD =
   C dx^dy: J is not constant, so rows t=10..0 with J=-kappa (the prefix)
   do not apply. The perfect-square step 4.1 is not a leading-coefficient
   step: it uses the exponent 3/2 (A_9 = 1 with (m,n)=(2,3), gcd 1), the
   fixed top form B^6, the weight omega fixed by the stratum, and the
   regularity of s_-9, s_-10 delivered by rows R_1, R_2 of J = -kappa. The
   control does not refute it.
 - Finite-to-universal: none. Every statement is at (2,3), d=6, and the note
   lists which numbers are specific to it.

ORACLE (oracle_r3_h5_decide_23_astra_opus.py (repository copy), no formula of the note used except as a prediction):
 Machinery: Laurent series in delta = u - lambda mod 1000003 with absolute
 precision tracking (relative precision 520); F^(k/6) at v = infinity from
 f_12 = B^6 by the Miller recurrence for (1+eps)^q in t = 1/v; roots checked
 by (F^(1/6))^6 = F and (F^(1/2))^3 = F^(3/2).
 Results (65 checks, 0 failures):
 - A: N' - (B'/2B) N = 1; row 0 solved by h = kappa N/(12 B^6); M s_-11 =
   kappa/(18 lambda^3) delta^-14 + O(delta^-13); J(C,D) = C; recurrence (12)
   and c_4 = 3(alpha^2-4eta)^2/128 from the defining series; tie determinant
   zero iff k=-3; [v^11] L^6 = -36c u^34.
 - B (q=1, F = H^2+E built from definitions): non-square faces give
   nu(s_-10) = -375, -361 and nu(s_-9) = -333; square face lifts both;
   monomial step nu(s_-9) = 2r-337 at j=10, r=3,8,13; boundary r=14 at
   j=10,9,5,3,2: tail case nu(s_-9) = 97-28j-126 exactly, tail-vanishing
   case nu(s_(2j-7)) = -1 exactly, r=15 regular.
 - C (section 3): identity (11) holds coefficientwise for all v^i, i>=-5,
   with H^(-1/3), H^(-2/3) from a cube root of H; pole orders 5 and 10 for
   D_4, D_5; d=3 or A_8 != 0 make M s_-11 polar.
 - D (section 4.4): a surviving mode gives nu(s_-9) = -Tk/3 - 9 omega for
   k = 8,7,5,4,2,1,-1,-2 exactly; both chain endpoints (H with negative
   v-powers) give [v^-2],[v^-4],[v^-5](HS) regular; the q=2 control is as
   stated. (Random endpoint data have s_-6..s_-10 polar: their regularity
   is the row hypothesis, which the oracle does not manufacture.)
 - E: P = H_q^2+1, Q = H_q^3 in the chart for q=0,1,2,5: nu(f_11) = 15+q,
   s_-10..s_-1 regular, s_-11 = 0.
 - I: exhaustive enumeration of ties for q=0,1 reproduces the note's lists;
   no tie at the r=omega boundary; W(r=omega) + omega(2j-7) = -q identically;
   all relative weights positive.

ESCALATION HINT: For q>=2 the r = omega boundary is still killed by the same
middle-row pole (order -q at v^(2j-7), oracle I3, no ties at q=2); the open
band is omega < r < 15 (r = 14 at q=2), where E's face has two coefficients
of unfixed relative order and the first correction E^2/H is regular: the next
attempt must carry the weight bookkeeping through E^3/H^3 (and the mode
corrections and ties at that weight) on positive rows up to v^18, and couple
rows R_-7..R_-1 and the five periods (16), which sections 1-4 never use.
