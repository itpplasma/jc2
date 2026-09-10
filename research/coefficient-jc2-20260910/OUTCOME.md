# Transfer and direct-JC2 continuation: result

10 September 2026. This is a frozen completion report; PLAN.md remains the sole live dashboard. Original unrestricted JC2 is not proved. New deductions are author proofs pending independent review.

## What was actually transferred

The direct two-variable core is now native JC2 text in core-reductions.md: universal coefficient ideal, triangular rational-pivot elimination, single first-tail orbit reduction, certificate propagation, collision-projector closure, inverse identities, Wronskian power input and chart scope. No HC4 inversion theorem is needed by that direct argument.

All original HC4 paper data at a6e5159ca69d3de8ee281bf4c29314b38abfd845, including the binary cubic certificate archive, its replay scripts, exact exponent-seven upper/lower certificates, mathematical reviews, chart inputs and cross-field obstruction records, are accessible as one pinned Git submodule. The formal source is separately pinned at 5abd8f555e377060d591f33a727b5b8642555f1d. These are exact-revision dependencies, not newly certified proofs and not ordinary blob copies of the binary archive. A recursive checkout requires access to the original repositories. The local container's network checkout could not be performed, and no archive replay or Lean build is claimed.

The original JC2 dashboard has been preserved verbatim under docs/history/. Existing mathematical files are unchanged. The source repositories and main branches have not been rewritten. The user-authorized internal transfer does not invent licensing for previously unlicensed work.

## Positive continuation

1. Unequal-degree binary forms A,B of degrees m,n admit an exact original-generator power theorem. Put ell=lcm(m,n), U=A^(ell/m), V=B^(ell/n), and N equal to their coefficient-minor ideal. For ell>=2,

       N^(ell-1) contained in (coefficients of {A,B}).

   The proof compiles the existing equal-degree theorem through the exact bracket chain rule and coefficient convolution. It is valid on every Q-algebra, including nonreduced rings, with no coefficient-parameter inversion. The exponent is sufficient, not claimed minimal.

2. For leading forms P_m=a H^p, Q_n=b H^q with primitive H of degree g>2, the actual next two homogeneous bracket equations uniquely determine P_(m-1),P_(m-2) by the formulas in mixed-layers-and-rational-slice.md. In the p=3,q=2 case polynomiality forces H|Q_(n-1)^2, retaining factor multiplicities.

3. Retaining resonant terms, the full constant Jacobian identity can be followed through a finite sequence of fractional-root subtractions in the rational degree completion. The final leading remainder has degree 2-deg Q and satisfies {R_(2-n),H^q}=c. Multiplication by H^q produces a polynomial quadratic Hamiltonian S with {S,H}=(c/q)H, recovering a known leading-form restriction. The proof and its classical provenance are written out. None of these rational-ring calculations is mislabeled as an original coefficient-ring radical certificate.

The dimension gate for these arguments is the two-component Poisson bracket and the factorization of binary homogeneous forms. A three-variable constant determinant does not supply these binary bracket hypotheses. No dimension-independent inversion theorem is inferred.

## Exact blocker rather than an unexamined continuation request

Translating the highest layer cannot do the required mixing. Its coefficient minors are unchanged for a normalized Keller map; HC4 main already records this correction. Translating FULL inverse jets is still valid and is the different operation used by the single-representative theorem.

The rational-slice endpoint also cannot itself be contradicted. The rational pair

    Q=(x^2 y)^2,   P=(x^2 y)^3-1/(2x^3 y)

has bracket one and the exact endpoint, but is not polynomial. Conversely, the explicit POLYNOMIAL automorphism P=x+y^2, Q=y+P^2 has the degree expansion

    P=Q^(1/2)-(1/2)Q^(-1/4)+x/(4y^3)+O_hom(-3),
    {x/(4y^3),y^4}=1.

Thus a rule banning such individual rational slices would discard actual automorphisms. One must prove global cancellation/compatibility of the whole expansion in the original polynomial ring. No root of Q, negative power of Q, or rational leading remainder has been promoted to a polynomial target shear.

The missing arbitrary-degree producer is still

    r_d^N in I_d for some N=N(d)>0, for every d,

or a genuine polynomial complexity reduction implying it. The present continuation neither proves that statement nor refutes it. The two controls identify precisely why the tested leading/rational endpoint is insufficient.

## Executed evidence

Run from the JC2 root:

    python research/coefficient-jc2-20260910/check_mixed_degree.py

Tested with Python and SymPy 1.14.0. Two fresh processes produced identical PASS JSON with 329 exact assertions. The script includes complete small Pluecker power checks through degree four, universal sign/jet identities at the stated test values, actual inverse compositions, top-only non-Keller controls, and rational-slice examples. The remote Git blob 09310f41023bf94e0670c9b5a172ed7004877654 matches the bytes executed locally. evidence.json records the SHA-256.

Finite checks do not certify the imported all-degree theorem, the universal nilpotence producer, or independent review. Upstream cubic replay and formal-certificate reports retain their upstream scope and have not been counted as new local executions.

## Checkpoints in this branch

- bab37943de0236b1242ad02ce9fb75f07927e8b2: transfer native core, preserve old PLAN, pin complete source dependencies.
- 398a47ac8b312c89990c2a03cf5ccbe1c1e065cc: unequal-degree power theorem and exact top-only obstruction.
- 75689b28739afb9472a9d95b3a67acb02ac4faeb: mixed-layer continuation to the rational-slice boundary.
- 4a4a3d07652a196c3c694cb85a9e6a96ca52fa24: executed checker.
- Final evidence/dashboard commit: this file, source-lock.json and evidence.json.

No historical novelty, completed JC2 proof, or new independent review is claimed. The next proof attempt must use the remaining polynomial compatibility, not repeat a fixed top Wronskian or a formal root construction.
