# Independent Luna review — central divisibility

**VERDICT: PASS**

**REVIEWED SCOPE:** The frozen packet’s localized finite map, complete divisor factorization and normalization ends, framed corner coefficients, two controls, and conditional complete-P1 criterion. This does not establish an input for the original Keller source.

**FIRST BAD BRIDGE:** None within that scope. The still-open source bridge is the packet’s explicit non-claim: deriving the required finite-place divisibility for the exact framed coefficient on an actual original-source cap.

**EVIDENCE:** Independent derivation below; packet, manifest, and cited-source hashes match. The finite checker was not rerun.

**REPLACEMENT ARGUMENT:** None required for this scoped PASS.

## Freeze and provenance

Review environment: base d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa; tracked patch SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.

Packet freeze: base ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3; archive c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7; candidate patch SHA-256 640e8e623f1b060cb7ca1e7802b0cba0ea92db15661a0a5441cf1e5f6c1a285a; freeze.json SHA-256 4665c37eea61e3efe8d7710dad707a985efb6bdff663464dc4bdedcda92294f6.

The packet’s file hashes match freeze.json: result.md 44776825d6771cffb9216adc5f72e85a350e628500b04c40e6316ec6b88ce4ad; check.py 7831f182f64021426a02444873a5e1029e96ba6d34812ea0bc2a710dedf4f1e1; check-results.json 288615485e6121fb3f33eb80971b3a5ef523f8b66a0084f79b8710c50efa1548; source-manifest.json 592e6277ee569d3afe0a0eaab8457d96f3d477645cda865b19b9b995b035c981. I read but did not rerun the finite checker.

Manifest source hashes match: archived 03-marked-collar-repair.md 90bee388ce6c7a95a3ffcd58817a8684f3647855c33e4059068765d9bc1b48aa; archived source_lift.md 9b8a9938e144d174bdcd61707d0d6408245819760ca0d3d118badb44d5ef66ae; working-tree mathematical contract 9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5; idea bank 3b5073824fab952dbaa2b7d436c4c494e4ce4891a9306892390f52a9150d1bd4; sibling gate reconstruction e22fe4e91780b1ab18a0a5e4f007953016d1f1205185c204115b54febcd190cb.

Additional cited e3-f2-source result/review at ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3 hash to b9cc60b7fc23748110b79930779de567ab8fc740fe920409b83e86c982ea94ee and 29c53adfeafee6ed253e8f3d10f163dc61ebc8eed0847f0cf351b8faae03633c. The reviewed synthesis hints were read: covering-assembly.md SHA-256 e8224d984f6ab1519afe539e2f6a7dbf3e44907a83cdbde15dddf44eaa6d5db1, and geometry-path.md 9f441ca30fd595d222147ddc025176d76391da279173b5932a730a4f0d364287.

## Audit

Put d=r+s-1 and c=(r-1)(s-1). The two monic equations give the stated source ring and a free es-module over the target. Differentiating both outputs gives dP wedge dQ = -es z^(e-1) dt wedge dz, so the map is etale on X=(C*)^2. On M=(z=0), the map is the degree-one normalization map t -> (t^r,t^s) to the cusp in Q != 0; its pullback multiplicity is e.

For each s-th root xi of one,

P - xi t^r = t^(1-s)(z^e - (xi-1)t^d).

The xi=1 factor is exactly eM. For xi != 1, set g=gcd(e,d), m=e/g, n=d/g. There are exactly g distinct binomial factors; each reduces, after rescaling, to z^m=alpha t^n. Since gcd(m,n)=1, its normalization is t=v^m, z=beta v^n, hence C* with completion ends v=0 and infinity. The target normalization parameter is a root-of-unity multiple of t, so the residue degree is m. Each retained prime has both ends; M has both t=0 and infinity. Thus the full degree sum is e+(s-1)g(e/g)=es. No factor or end is omitted.

Here b=0 and Mbar has self-intersection zero. In u=1/t, w=z, the actual marked coordinate is eta=u^d w^e=t^(-d)z^e, so the framed coefficient is a_eta=t^(-d). At fixed nonzero eta, w^e=eta u^(-d); a negative u-turn has order e/gcd(e,d). This agrees with the packet’s framed corner computation. In general k=eb+d: the source normal-frame factor u^(eb)=(u^b)^e is an e-th power, so it does not alter the class. The target-normal transition is different and exact:

G=P^s-Q^r=t^(rs)((1+eta)^s-1),
a_G=s t^(rs) a_eta=s t^c,
a_eta/a_G=(s t^(rs))^(-1).

For a depth-J cable fibre, the source-lift relation uses k-J, not k; its first closed-lift length is e/gcd(e,k-J). The packet correctly leaves this twist as an input to any application of the criterion.

Both controls are valid. For (e,r,s)=(3,2,3), d=4 and c=2: the full divisor above the cusp is one missing (3,1) component and two retained (1,3) components, for degree 9; each normalized component has two ends. Yet a_eta=t^(-4) has valuations -4,+4 at 0,infinity, and the prescribed orbit has order 3. The target transition (3t^6)^(-1) is a cube, so here [a_G]=[a_eta] != 1. The finite t=0 valuation is exactly the term a one-infinity argument cannot discard.

For (e,r,s)=(2,3,5), d=7 and c=8: the degree is 10, with one missing (2,1) component and four retained (1,2) components; all have both normalized ends. a_G=5t^8 is a square, while a_eta=t^(-7) is not. The exact transition (5t^15)^(-1) is not a square and carries the changed class. Thus rooting the global-divisor coefficient cannot imply triviality in the consumed target frame; Pic(P1)[2]=0 does not remove this function-field transition.

The complete-curve criterion is correct as stated for the specified frame. On P1, if every valuation but possibly one is divisible by e, degree zero of div(a) forces the last one too. Every degree-zero divisor on P1 is principal, so a=c0 b^e; over C the constant has an e-th root and w^e=a splits into all e rational sections. Locally the ramification index is e/gcd(e,ord_p(a)). This argument would fail on a general higher-genus curve with e-torsion in its Picard group. Source-frame changes preserve the class by an e-th power; target-frame changes need not, as the second control demonstrates.

The cited collar repair supplies only its conditional marked-fibre adapter, and the e3-f2 result/review is a scoped residue-map ledger; neither supplies the original-source valuation law. This matches covering-assembly D3 and geometry-path E: retain the exact target frame, every finite place, and all retained/missing support. The localized etale open is X=(C*)^2, not A2, so these controls are not Keller sources and falsify the two proposed inferences without contradicting any source theorem.

**CONDITIONAL SUFFIX THAT SURVIVES:** If the actual original-source cap is P1 and its exact prescribed framed coefficient has valuations divisible by e at every point except at most the distinguished infinity (using k-J at depth J), the complete-curve criterion makes its Kummer cover split. No such finite-place law is established here.

**UNNECESSARY DEPENDENCIES:** No checker output is needed for the algebraic factorization, valuations, or P1 divisor argument; the provided exact checker was not rerun.

**NON-CLAIMS:** No original-source congruence or admission, Keller counterexample, global centrality, or R4/R6/R7 closure.

**REOPENING CONDITION:** Prove the finite-place law on the unchanged original R=C[P,Q] subset S=C[x,y], on one actual complete cap normalization, for the consumed target marking and with all singular marks, retained/missing components, infinity ends, and the applicable depth twist included. A root of a_G or the scalar volume identity is insufficient.
