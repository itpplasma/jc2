# Independent Astra audit: Briançon double cover

VERDICT: PASS

REVIEWED SCOPE: The frozen explicit nonsingular plane polynomial has a geometrically integral genus-two generic fibre with five source punctures. Its full logarithmic coefficient space has the stated six-element constant basis, full saturated polynomial-base lattice, source unit ideal, and no base-field element. The separate marking consisting of the sole volume pole has the stated two-element complete holomorphic coefficient space and lattice, source unit ideal, and zero residues. The volume has no rational primitive.

FIRST BAD BRIDGE: none.

## Frozen inputs and exact evidence

Base `28f19566fb3eeab8d2a34c99e74668c6b950328e`; candidate patch SHA256 `6bdfb5252d1425b4c1debd593b4213f895aae9a7b820e3906a450063e56af2d4`. All four file digests in `freeze.json` and the patch digest were verified. The candidate proof hash is `0776cd58ecdfdf54dde79ed99764dc02f97455c05b75020f96da5da42150063e`. The prior elliptic checkpoint and its unchanged scoped independent review were read and reused only for their generic-curve conclusions. No literature claim about special-fibre irreducibility is imported.

The author checker ran successfully with SymPy 1.14.0, including the exact gradient ideal [1], normalization of the volume, and its negative controls. The independent `oracle.py` derives initial equations from the quadratic relation in X rather than the candidate's s-expansions. It confirms the zero orders 3 and 1 at P and R, both order-two poles at infinity, two distinct nonzero infinity leading coefficients, and the resulting cover/volume orders. It rejects a proposed order-one zero at P. Exact output is in `oracle-results.json`. This computation supports the local geometry; it is not substituted for completeness or saturation proofs.

## Reconstruction

The old quadratic equation is `3U X²+(8p²−4p−1)X−3p³(p−1)=0`. At p=0 the root X=0 has leading term 3p³, whereas the other root is a unit. At p=1 the zero root has leading term p−1. At infinity X~c p², where `3U c²+8c−3=0` has two distinct nonzero roots over the algebraic closure of C(U). These are all zeros and poles: X=0 forces p=0 or 1, and its monic equation over K[p] excludes other finite poles. This independently gives `div(X)=3P+R−2I+−2I−` and distinguishes the omitted and retained branches using the reviewed old source identification.

Odd valuation at P proves geometric nonsquareness. The quadratic cover therefore branches precisely at P and R, and Riemann–Hurwitz gives genus two. Its source coordinate ring is exactly the finite base change of the old source by x²=X. The directly verified gradient certificate makes it smooth, hence normal. Its completion omits precisely the inverse image of the old boundary: one point above P and four above the old infinities. In particular R' remains in the source; no denominator chart discards it.

Pullback of the old nowhere-zero differential has order one at each ramification point. Dividing by 2x gives orders −2 at P', zero at R', and +1 at each infinity point. All other orders vanish. The divisor degree is two. Thus alpha is not logarithmic on the full reduced boundary, and W_E intersects K trivially.

Deck parity decomposes the full space, not merely a selected polynomial subspace. The invariant summand is `L_C(2I+ +2I−−P)`, and the odd summand is x times `L_C(P+I+ +I−)`. The first has degree three and dimension three; p,p²,X belong and are independent because X has unequal valuations over p=0. The second is the unchanged reviewed three-dimensional space with basis 1,p,h. This proves the six-element full basis over K. All arguments descend from geometric points because the divisors and displayed bases are K-defined.

For each c in C, every nonzero constant combination of the six basis elements has degree below 16 and hence cannot be divisible by u−c. This proves their linear independence modulo every u−c, without any special-fibre regularity or irreducibility hypothesis. Reducing a polynomial-base combination and cancelling u−c proves saturation one linear factor at a time. Denominator clearing gives the full lattice. The distinct residue classes of the six degrees modulo 16 prevent leading-degree cancellation between any polynomial-base multiples, proving that its intersection with degree at most 14 is exactly the displayed constant space. The identities generating 1 from p and X, or from p and x, are literal identities in the original source ring.

For D0=P', a sole allowed simple pole has zero residue and is removable. Thus the differential space is the genus-two holomorphic space. The local orders show that x alpha and p alpha are holomorphic; parity proves independence and dimension proves completeness. The same uniform degree argument yields its entire saturated lattice. These forms have zero residues.

If dq=alpha, q has exactly one simple pole, since differentiation increases each pole order by one in characteristic zero. Such q gives a degree-one map from the genus-two completion to P1, impossible. This excludes rational slices, and in particular polynomial mates, on this source.

## Scope distinction

The full five-puncture space does **not** have constant residues for all its constant polynomial sections. For example xp alpha is the pullback of p alpha_old/2. At either old infinity write w~a p², with a²=64+36u; its residue is 3/(2a), and the unramified cover preserves it. This varies with u. The frozen proof correctly makes the zero-residue claim only for the separate rank-two D0 marking. These two markings must not be combined into a stronger joint control.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: Both explicit full-space controls stand unconditionally at their stated markings; any actual-mate application still needs the omitted primitive and marking hypotheses.

UNNECESSARY DEPENDENCIES: All-fibres irreducibility, special-fibre smoothness for saturation, and literature imports beyond the reviewed generic elliptic geometry are unnecessary. The direct gradient calculation supplies nonsingularity independently.

NON-CLAIMS: No actual Keller pair, no actual mate-pole marking, no rational primitive, no simultaneous full-boundary constant-residue property, no refutation of the producer retaining its primitive hypothesis, no universal Keller exclusion, and no novelty certification. This audit changes no authoritative status.

REOPENING CONDITION: A changed marking, decisive formula, coefficient space, or claimed primitive requires a fresh review; a claimed full-boundary constant-residue extension must address the explicit residue above.
