# Review: r3-h5-decide-23-gpt-6-astra-pro-20260914.md at tip 11f9888 (Claude Opus, 14 Sep 2026, third review, delta over 640f4a1)

Worktree scratchpad/wt/h5c at 11f9888. Checker: 280 checks PASS in 9.6 s. Independent oracle:
oracle_r3_h5_decide_23_astra_opus_3.py (repository copy) (this directory), SymPy only, 58 checks, 0 failures, about 25 s. The two earlier
reviews (r3-h5-decide-23-astra-opus.md, -opus-2.md) were read first; their verified prefix
(sections 1-5, sub-results 1-6 of -opus-2) is reused unchanged and NOT re-audited here. New since
640f4a1: section 8 (Morse obstruction), section 9 (local lifting obstruction, the eight-state
graph), R4-LIFT-FINAL (the completion). All three were read line by line and re-derived.

VERDICT: CONDITIONAL-PASS (hypotheses: exactly (H1)-(H2) of the two earlier reviews, i.e. the
inherited specification of the system: (H1) the (2,3), d=6 support and both faces of H5 (1)-(4)
including the p=4m -> 6m rescaling; (H2) the marked system as specified: F and the WHOLE G with
coefficients in C[u], f_12=B^6, g_18=B^9, J_(u,v)=-kappa, kappa!=0, c*lambda!=0, all 18 rows and
both endpoint projections in force so that J=-kappa holds identically (H5 sections 2-4 at the
reviewed fixed-case scope). Under these, the theorem of R4-LIFT-FINAL, "the fixed marked (2,3),
d=6 Laurent system has no solution", is PROVED HERE at that fixed scope. (H3) is not needed and
the five periods are not used; the note says so and is right. Nothing follows for any other
(m,n), d, corner, for the H5 coverage/rescaling input, or for JC2.)

FIRST GAP: none within the claimed scope. Every step of R4-LIFT-FINAL is either proved in
sections 2-4 (reviewed), proved in section 9 (re-derived here, sub-results 2-6), or elementary.

SUB-RESULTS:
 1. (L4) reduction: with s=u-lambda, v=s^-3 z, the actual pair is F=s^-6(lambda^6 h(z)^2+O(s)),
    G=s^-9(lambda^9 h(z)^3+O(s)), h monic of degree 6 with a simple zero at 0, J_(s,z)=-kappa s^-3;
    F in s^-6 C[[s]][z,z^-1], G in s^-9 C[[s]][z,z^-1]. Scope (H1)-(H2). Status: PROVED-HERE:
    chart factor s^-3 (oracle A3), leading constants (A4, A5), the row bounds ord f_j>=3j-6 and
    ord g_j>=3j-9 give exactly -6 and -9 (E4), face a square with z^2 lowest and f_2(lambda)!=0
    from the reviewed sections 3-4 (opus-2 sub-results 3-4).
 2. Section 9.1 weight bookkeeping: bracket of monomials (Kl-Lk)t^(L+l-1)s^(K+k-1); the bound
    p+q<=w-A with equality only through a t-free term; on open w-intervals with p<0 both first
    forms are monomials and proportional 3:2, so every X vertex reached before an exit is even
    (Y's vertex (3L/2,3K/2) must be a lattice point); at a strict edge g^2=c f^3 so f=c z^l Q(z^a)^2.
    Scope: any pair X in s^-D C[[s,t]], Y in s^-3D/2 C[[s,t]] with J=-eta s^(-A-1), eta!=0.
    Status: PROVED-HERE (hand-derived; oracle A1, A2 for the chart factor a tau^(a+b-1)).
 3. (L1) source equation on a strict edge: after the commuting subtractions of section 2 (reviewed
    mechanism, unchanged), the coefficient at tau^(d-C) satisfies d f phi'+(d-C)f'phi=a*eta, i.e.
    d R'-C(f'/f)R=a*eta for R=f*phi; R polynomial, simple at every root of f, (C/d)e!=1 at an
    e-fold root, deg R=LC/d>=#roots when f has >=2 distinct roots, n=1 mod a; one-root exception
    LC/d!=1. Scope as in 2. Status: PROVED-HERE (oracle B1, B2 from the actual Jacobian for four
    (d,C); B3 the pole coefficient d(e(1-C/d)-q); C1-C4 the admitted/excluded faces by linear
    algebra; the section-2 zero-root hypothesis is indeed not needed).
 4. (L2) source-hit test: at w*=(-5K-2A)/(5L-2)=b/a the face exponents are i=L, j=3L/2 mod a,
    so i+j>=2 forbids the t-free source; nine reached vertices, all with i+j>=2. Status:
    PROVED-HERE (oracle D3 reproduces the note's nine triples from the referee's own enumerator).
 5. (L3) recursion at an l=0 exit: recentring at a nonzero root gives N(aD-2br, aA-b, r_new).
    Status: PROVED-HERE (oracle E1-E3 by explicit substitution on the (6,2,3) exit; D4 the four
    targets). Impossibility of the larger class N is what is used, so forgetting the a-lattice at a
    nonzero root is sound.
 6. Lemma of section 9: N(6,2,r) impossible for r=2,3,4,5, and N(2,1,2), N(6,4,1), N(4,3,1),
    N(2,2,1). Status: PROVED-HERE. Oracle D1 re-enumerates the first edges of all eight states from
    the referee's own tests and matches the note's table exactly; D2 proves IMPOSSIBLE for all
    eight by backward induction; D5-D6 the existing class N(2,3,1) (X=s^-2t^2+s^-1,
    Y=s^-3t^3+(3/2)s^-2t, J=-(3/2)s^-4) is correctly NOT excluded; G3-G4 show the nonzero-root
    resonance 2Cv_i!=d is load-bearing (dropping it admits the two-root exit of (6,2,2) to a state
    N(2,1,1) that the lattice test cannot kill). Two of the note's "permitted" edges, (6,2,4)->(2,-2)
    and the (6,2,5) face with endpoint (2,-2), are in fact already excluded by the exact ODE (L1)
    (log obstruction, residues 4 and 6 of f^(-C/d) at z=0; oracle C5, C6): the finite tests are
    weaker necessary conditions, so the note's dead-end argument is sound but not sharp.
 7. Section 8 Morse obstruction (N(6,4,1) by a different route): (17)-(18) rederived (oracle F1,
    F2), the ten-case valuation split (F3). Status: PROVED-HERE at its hypotheses (U(0,x)=h^2,
    V(0,x)=c0 h^3, h(0)=0, h'(0)c0!=0, J = s^-5 x unit). NOT used by the final proof; it covers only
    the simple-root, A=4 state, and need not cover any other stratum.
 8. R4-LIFT-FINAL: section 2 on (L4) gives R of degree 12*2/6=4, nonzero (kappa!=0), vanishing at
    every root of h, so h has <=4 distinct roots (oracle C7 reproduces the angular control
    h=z(z-1)^5, C8 no R for six distinct roots); a nonzero root of multiplicity r puts the actual
    pair in N(6,2,r) (sub-result 1, E5 for the negative v-powers); r=2..5 excluded by 6; so all five
    nonzero roots are simple, six distinct roots, contradiction. Every zero stratum, every b-stratum
    and every root multiplicity is covered because the argument never uses (14), the endpoint
    constants or the periods: it needs only J=-kappa identically, the two top rows, whole-G
    polynomiality and kappa!=0. The root u=0 of B is not needed (the contradiction is local at
    u=lambda). Scope (H1)-(H2). Status: PROVED-HERE.
 9. Relation to the T9 order-27 finite system (t9-h5-order27-system-20260914.md, 414 variables,
    1005 generators): that system imposes (H1), (H2) as the complete chart equation (all rows
    t=-15..28), kappa!=0 and f_2(lambda)!=0 via the auxiliary variable, plus (H3), (H4), (H5) and
    the five periods, at lambda=c=1 (torus normalization checked there). The note's argument uses
    only (H1)-(H2) and the derived f_2(lambda)!=0, all imposed by T9; it uses no hypothesis T9 does
    not impose. Hence, if the note is correct (this review says it is), the T9 system is the unit
    ideal in characteristic zero; a mod-p [-1] from msolve is consistent evidence, a char-0 [-1]
    is an independent exact confirmation for that file, and a solution would refute this review.
10. Terminal claims beyond the fixed scope (other (m,n), d, H9/H10, JC2): not claimed; UNSUPPORTED.

CITATIONS:
 - Sections 2-4 and their reviews (opus-2 sub-results 2-4, (11), f_2(lambda)!=0, homothety
   corollary ord g_j>=3j-9): OK, used exactly at their reviewed scope.
 - H5 sections 2-4 (J=-kappa from all rows plus endpoint projections, WHOLE-G membership): OK
   (same use as in the two earlier reviews).
 - Section 5 and (14): cited as "retained but not needed": OK, the final proof is independent of them.
 - Section 6 angular control h=z(z-1)^5: OK (oracle C7); correctly described as not a witness.
 - Section 9.3 blobs 7da54680, 04cc17f8 (byte-for-byte prefix): present in the worktree. OK.
 - Commit 7fa1b73 (section 8) and 5b75343 (section 9) provenance: OK (git log).
 - Abhyankar 1994 Lemma 3.5 Remark 1: J(C,D)=C from definitions (oracle G1). OK.
 - Checker 280 checks: PASS, 9.6 s. OK.

CONTROLS:
 - Abhyankar C=x^2y(y+1)^3, D=xy(y+1): J=C is not a monomial source -eta s^(-A-1); sections 2,
   9 and the Morse lemma all need the exact monomial source; not applicable, does not refute.
 - Jacobian-zero compositions (kappa=0): (L1) has R=0, the weight bound is vacuous, the lattice
   test never triggers (G2); the whole argument is a kappa!=0 statement, as the note says.
 - Completion f+alpha*w (no descent): G with a pole at u=lambda breaks WHOLE-G membership (H2)
   and the G weight -9; outside scope.
 - Max's finite-row family: violates f_12=B^6/g_18=B^9 (initial vertices); outside scope.
 - (32,48) near-Keller, extreme-row, automorphisms P=x+y^n, Q=y+P^k: other top forms/degree
   pairs; not applicable to a d=6 fixed statement.
 - N(2,3,1) existence control: the enumerator must not and does not exclude it (D5, D6).
 - Relaxations: dropping the nonzero-root resonance or the lattice test opens N(2,1,1) (G3, G4);
   both are load-bearing and both are proved (sub-results 3, 4).
 - Finite-to-universal: none; the eight states are fixed lattices, the claim is fixed-scope.

ORACLE (oracle_r3_h5_decide_23_astra_opus_3.py (repository copy), SymPy only, 58 checks, 0 failures, ~25 s):
 A. monomial bracket; chart factor a tau^(a+b-1) on a concrete pair for five (a,b); (L4) chart
    s^-3; leading constants lambda^6, lambda^9 from B^6, B^9.
 B. (L1) from the actual Jacobian on Y=tau^(-3d/2)h^3+tau^(d-C)phi for (d,C)=(6,4),(2,1),(2,3),
    (6,2); R=f*phi identity; pole coefficient d(e(1-C/d)-q) at an e-fold root.
 C. polynomial solutions of (L1) by linear algebra: (6,2,2) two-root exit impossible, one-root
    admitted; (6,2,3) exit degree 4; the rejected (2,-4;1/2) edge; exact exclusion of the
    (6,2,4) and (6,2,5) faces (residues 4, 6); the H5 angular control and the six-root
    impossibility.
 D. the graph enumerated from the referee's derivation: first edges of all eight states equal
    the table; all eight IMPOSSIBLE; the nine source-hit triples; (L3) targets; N(2,3,1) survives.
 E. (L3) by explicit substitution; the F/G weight bounds -6/-9; units (beta+t)^j.
 F. Morse rows (17)-(18) and the ten-case split. G. Abhyankar, kappa=0, relaxations.

ESCALATION HINT: Integrate at the fixed (2,3), d=6 scope with (H1)-(H2) named; let the T9 msolve
run stand as the independent exact confirmation (expect [-1]). The next mathematical step is not
here but in H9/H10: whether the local source lemma plus the eight-state lattice argument is uniform
in the corner data (D, A, r) or must be re-enumerated per corner.
