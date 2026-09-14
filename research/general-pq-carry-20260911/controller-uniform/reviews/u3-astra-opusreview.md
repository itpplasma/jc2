# Review: u3-h5-residual-23-gpt-6-astra-pro-20260914.md (Claude Opus, 14 Sep 2026, second launch)

Worktree: scratchpad/ext/u3 at 0f0b20a (base ba80242). Note blob and H5 blobs
verified (note checker SHA256 66d389f0..., H5 checker blob b6eab713..., H5 note blob
3289c144...). Checker: 241 checks PASS in 7.7 s. Oracle scripts:
scratchpad/opusreview-u3/oracle_local.py, oracle_exact.py, checker.log.

VERDICT: CONDITIONAL-PASS (hypotheses: (H1) the (2,3), d=6 support and both faces
H5 (1)-(4), i.e. the p=4m -> 6m rescaling of alpha-greater-than-one-cover-chart-test.md
that the H5 review left as an explicit hypothesis; U3 uses it load-bearingly
(f_11 in u^6 C[u] of degree 34 with leading -36c in sections 1,3; ord_0 f_i >= ceil(i/2)
and the polar face values in section 5) and does not restate it; (H2) the H5 fixed-case
endpoint normal forms (8),(10) at (2,3) and the moment pairing (15), used as reviewed;
(H3) the claim is read exactly as stated: AUTHOR PROOF of NECESSARY conditions on
solutions of H5 (12)-(13) with c*lambda*kappa != 0; no emptiness, no dimension, no JC2
statement. Under (H1)-(H3) I found no unsupported inference in sections 2-5.)

FIRST GAP: none within the claimed scope. Two steps are correct but only implicit and
should be written out before promotion:
 (a) Section 4.2, "The only other possible leading competitors are a_k F^(k/6) ... with
     distinct orders -25k": the binomial corrections of a mode k' (e.g. (4/3) A_8 A^(2/3) E,
     of weight -25k'+(150-15j+r)) can tie with W or with another mode's leading weight
     (at (j,r)=(9,10): -175 for k'=8, k=7 and X). The argument survives because such a
     correction is nonzero only when a_{k'} != 0, and then the leading term a_{k'} a^(k'/3)
     at -25k' < that tie is the unique minimum. This "a correction never realises the
     minimum" sentence is missing.
 (b) Section 4.3, the translation F -> F - E_0(0): the note asserts (8) keeps its form
     "with new displayed constants through v^-11"; the actual re-expansion is
     F^(3/2) = Ft^(3/2) + (3/2)e_0 Ft^(1/2) - (3/8)e_0^2 Ft^(-1/2) + O(v^-18), etc., so L
     and D_3 change (the case split L=0 / L!=0 is on the translated L). Correct, but
     the new constants should be displayed.
 The terminal decision stays OPEN as the note says; section 7 correctly shows that the
 unit-b determinant step does not extend to nu(f_11) >= 16.

CITATIONS:
 - H5 note sections 1-6 (blob 3289c144): OK. U3 uses (4) support, (5) rows, (8) G_+,
   (10) G_-, (12)-(13) residual system, (15) pairing, (16)/N primitive. All are stated
   there as claimed; H5's review header scopes them to n=3, m=2 with the p=4m->6m
   rescaling as hypothesis (checked: alpha-greater-than-one-cover-chart-test.md line 194
   and 306 state p=4m, d=4). U3's "fixed-case statement is used, not its rejected all-n
   rank extrapolation" is accurate. WRONG-by-omission: U3's packet does not carry the
   rescaling hypothesis forward explicitly; hence (H1) above.
 - H5 checker blob b6eab713: OK, same bytes in the worktree.
 - uniform-two-n-emptiness-author-proof.md 5-6 and h2ii-general-m-endgame-opus-20260914.md
   4-6: exist; declared "not imported" and are not load-bearing. OK.
 - H5 (16) / N identity: N'-(B'/2B)N=1 verified symbolically. OK.
 - Section 1 leading coefficients -36c, 594c^2, -5964c^3 of f_11,f_10,f_9: verified from
   L^6 directly. OK.

STEP-BY-STEP (proved here / cited / unsupported):
 - Sec 2 (3): coefficient of v^(11-l) in J(F,H) is -l(B^6)'h_l - 12B^6 h_l'. Proved (degree
   count; J(F,F^q)=0 formally). Homogeneous solutions D B^(-l/2), rational iff l even:
   proved (simple zero of B at 0). (4): proved (10 rows <-> 5 constants + 10 regularity
   identities, both directions). (5): unique rational solution, verified by oracle.
   Pole orders 5 and 29: proved (N has simple zeros at 0, lambda).
 - Sec 3 (6): order bookkeeping 5h-30q+k#ones, uniqueness for k<15 ((30-k)(19-n_1)-30n_{>=2}
   > 0, and (9-h)(55-2k)>0): proved; nonzero binom(3/2,19): proved. Conclusion k>=15:
   proved (uses g_-1 polynomial, i.e. row R_10 and descent of the actual G). Oracle
   confirms nu(s_-1)=19k-525 exactly for k=0,2,5,14 with all 15 modes random.
 - Sec 4.1: c_27=c_28=0 forced (other modes' v^-9,v^-10 coefficients have order
   >= -335, -350): proved. Recurrence (7): proved. Descent to c_4 for eta!=0, eta=0 case:
   proved. c_4 = 3(alpha^2-4eta)^2/128: oracle-verified. Oracle confirms orders -360,-375
   for a non-square face and > -240 for s_-1 once the face is square.
 - Sec 4.2: weight filtration with v=delta^-15 z is a valuation on the subring of
   C((delta))((1/v)) with bounded weight, faces in the domain C((1/z)); F^(3/2) =
   A^3(1+E/A^2)^(3/2) by uniqueness of square roots with given leading term; W=75-30j+2r
   <= 73 < 75; unique minimiser polar at v^-9 (coefficient (-beta)^(2j+3) or
   binom(k/3,2k+9) beta^(2k+9), both nonzero); tie determinant vanishes iff k=-3: all
   proved (modulo implicit step (a)). Oracle confirms nu(s_-9)=2r-360, nu(s_-10)=2r-375
   at j=10 for r=1,3 and, for the tie (9,10,7), orders -310/-325 with a nonzero 2x2
   leading-coefficient determinant, so no A_7 regularises both rows. Vanishing of
   A_8,A_7,A_5,A_4,A_2,A_1,D_1,D_2 in the unit-b stratum: proved.
 - Sec 4.3: v^-6 coefficient (D_3+LE_0/2+3E_0^2/8)/M, the L!=0 chain (v^-7..v^-11) and
   the L=0 chain (v^-8..v^-11, dominant -3bE^2/(8M^2) with 2r-30 < r-15): proved; both
   end with pole <= 15 resp. <= 14 against 29 from (5). Conclusion (10): proved for
   kappa != 0 under (H1),(H2).
 - Sec 5: Phi_h regular at 0 (uses ord_0 f_i >= ceil(i/2), i.e. (H1)); no residue at the
   branch point for odd h; genus-0 cover t^2=u/(u-lambda) with unramified points over
   infinity; (11): proved. (12): proved. P_1=0: proved and oracle-verified. Unit pivots
   h/12 on b_(h+1,h-1) and their triangularity: proved. (14): oracle-verified exactly with
   symbolic b31,b21,b11,c,lambda and random interior coefficients.
 - "Eliminate 21 of 270 coordinates": consistent count (28 -> 12 in f_11, plus 5 pivots).

CONTROLS:
 - Completion f+alpha*w (no descent): sections 3-4 use polynomiality of g_-1 and
   regularity of g_-1..g_-9, i.e. descent of the actual G; the control is outside the
   hypotheses, argument unaffected.
 - Max's finite-row family: violates f_12=B^6 used in (3),(6) and 4.1; outside scope.
 - (32,48) near-Keller, extreme-row: different degree pair, not d=6; not applicable, not
   replayed (note says so).
 - Jacobian-zero compositions: the note's new control A^2+1, A^3 (checked: faces, support,
   J=0, f_11=-36u^19(u-1)^15, so nu=15) shows the unit-b exclusion needs kappa != 0; with
   kappa=0 (5) is vacuous and the control survives sections 3-4. Correctly stated. The two
   H5 fixtures R^6+1 etc. have nu_lambda(f_11) >= 25, consistent with (10).
 - Automorphisms P=x+y^n, Q=y+P^k: lack the prescribed faces; outside scope.
 - Abhyankar C=x^2y(y+1)^3, D=xy(y+1): J(C,D)=C verified. The "square face" step 4.1 uses
   rows R_1,R_2 of J=-kappa (regularity of s_-9,s_-10) and the H5 endpoint structure from
   rows t>=11, plus the fixed face B^6 and the exponent 3/2; it is not a perfect-power step
   from a leading coefficient alone. Control does not refute it.
 - Universal quantifiers: none; every statement is at (2,3), d=6.

ORACLE (independent, from definitions, no note formula):
 oracle_local.py: F^(k/6) expanded at v=infinity via the Miller recurrence
 n p_n = sum_r ((q+1)r-n) f_(12-r) B^(6(r-1)) p_(n-r), truncated delta-series mod two
 primes (1000003, 999983; both agree), random supported F with f_12=B^6, random A_0..A_8,
 D_1..D_5. Results: nu(s_-1) = -525,-487,-430,-259 for k=0,2,5,14 (= 19k-525);
 k=15 non-square face: (-240,-360,-375) for (s_-1,s_-9,s_-10); square face with
 nu(E_10)=r: s_-1 > -240 and (2r-360, 2r-375) for r=1,3; tie (9,10,7) with A_8=0:
 (-310,-325) and det of the leading 2x2 = 100926 mod p != 0.
 oracle_exact.py (SymPy, exact): N'-(B'/2B)N=1; -11(B^6)'h-12B^6h'=-kappa for
 h=kappa N/(12B^6); c_4=3(alpha^2-4eta)^2/128; P_2 from Res_v F^(1/6) and the residue at
 infinity equals (b31+30c b21+495c^2 b11-178800c^3 lambda)/6 identically; P_1=0;
 J(C,D)=C for Abhyankar.

ESCALATION HINT: Restate (H1) in the packet and write out implicit steps (a),(b); then the
note is promotable as necessary conditions. For the open strata nu(f_11)=16..28 the unit-b
determinant fails (section 7); the next attempt must couple rows R_-1..R_-7 and the five
periods (13) with the coarser face M_0^2 z^12(1+eta/z^2), not reuse the weight-15 scaling.
