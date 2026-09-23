# Independent review: leading-root multiplicity and split first-free face

VERDICT: PASS — INDEPENDENT-PASS-WITH-SCOPE, separately for Theorem RM and the conditional application.

FIRST BAD BRIDGE: none within the stated hypotheses. Arbitrary row-8c chart admission, the same-coordinate projection menu, and identification of the marked M with the distinguished Q54 leaf cap are not proved and are correctly retained as open adapters.

## Frozen inputs and checks

Reviewed base `4da77022870789282966614411f775bd970e53a6`, combined candidate patch SHA-256 `d007cecfe637a9c1a680fe9bd46f867c45604a50a7108c5bfae840a01b64405f`. Every candidate file hash and every source hash listed in `freeze.json` matched on review. The frozen files were not modified. The author checker was replayed with only its output destination redirected to `review-astra/replayed-check-results.json`; it passed. The separately written `independent_oracle.py` passed under `timeout 120`, exit 0. Hash matching is provenance, not a mathematical test.

I read the current frontier/queue, atlas/registry matches, frontier dependency index, the source-transfer/computation contract, the exact candidate, the actual-source interface review, root-to-prime and extraction-budget reviews, GI3–GI7 and GI8–GI10 reviews, R4/R7 budget reviews, Q54 proof/review and the marked-cap source, and the three-dimensional normalization control. Existing scoped reviews are consumed at their stated scope, not replaced by this review.

## General theorem: PASS

Resolve both maps to P1, not merely the map to P2. Above the smooth point p the original volume has effective order k>=0. Every exceptional divisor created above p therefore has strictly positive volume order, including satellite blowups. For a P-dicritical C, write P=p0(w)+O(z), Q=z^(-b)q(z,w). If b>0, the coefficient of order -b-1 in dP wedge dQ is b q(0,w)p0'(w), nonzero in the residue field in characteristic zero. Terms involving P_z Q_w have larger order and cannot cancel it. Thus Q is finite on C.

Stein factorization over P1 x P1 gives the normalization in the original field, whose affine-target restriction is precisely Y. C has a curve image there, so cannot be contracted in the birational factor. A proper birational map to a normal surface is an isomorphism at each generic divisor point; valuations and residue fields agree. Since the map agrees with the original open immersion on X, and is an isomorphism over X, the divisor is missing. Conversely each Y-prime centered at p with nonconstant P has its exceptional strict transform in this resolution. Further blowups at points on a resolved dicritical add P-constant curves; they do not change the dictionary or multiplicity sum. Primes with constant P remain in Y and contribute zero.

For generic lambda, the curve H-lambda t^r has intersection h with t=0 at p. Its normalized branches contribute ord_gamma(t). After resolving the pencil, choose lambda away from the finitely many component constants, crossing values, and critical values of restrictions. The fibre meets each P-dicritical transversely in deg(P|C) distinct points. At each such point its contact with t is a_Z, because no other divisor of t passes through a general point. Hence h=sum a_Z deg(P|C). The field-degree tower gives deg(P|C)=f_Z n_P(W_Z); no residue-degree-one or globally smooth image assumption is used. Choosing generic lambda also avoids missing points of the affine portion of C. This proves RM; repeating for Q proves VRM on the same collection of Y-primes.

At a prime centered at p, normalized contacts a,b are positive integers. Differentiation gives ord(dt wedge du)>=a+b-1 even if the lowest terms cancel. Multiplying by t^k gives order >=(k+1)a+b-1. At the generic finite image curve, a separating tangential target function and a local equation for that curve give pullback volume order exactly e-1. This proves RB and e>=k+2. Residue degree does not multiply this differential order. A finite map cannot contract any Y-prime to a point, so at least one of its two coordinate degrees is positive.

The curve-pencil intersection argument is surface-specific. No claimed inversion or higher-dimensional normalization assertion conflicts with the C3 control. The older root-to-prime existence proof is unnecessary as a separate lemma for RM: the generic fibre itself supplies existence.

## Application: PASS at its literal scope

Direct substitution x=(1+ts)/t^2, y=t^3/(1+ts) gives -t/(1+ts) dt wedge ds. The leading Jacobian coefficient is 3A'D-2AD', so A=s^2(s-1)^2 and exact Q pole three force D=lambda s^3(s-1)^3. Consequently each of the two roots has multiplicity vector (2,3) and form order one. RM gives two disjoint nonempty prime sets, all with e>=3, without any assumed complete prime count.

The reviewed GI2 repair h(1)=-2 and GI3 value j(1)=1 produce s^4-2s^3+s^2. The GI4–GI7 corrections have E orders -1,0,0 and GI8–GI10 repairs have positive E order, so none changes this principal coefficient. This is a conditional carrier of a putative Keller pair, not a Keller realization of the repaired polynomial.

For the marked M, its restriction degrees (2,3) force residue degree one by the tower divisibility argument, and its form order two forces e=3. The D0 vector (4,6) equals the sum of the two E-root vectors because t is the unchanged function. Thus those two sets exhaust the D0-centered primes: any prime outside them contributes positively to at least one coordinate. This does NOT say that the second set contains just one prime before Section 3's extra hypothesis. The phrase “any further prime” must retain this setwise reading.

The complete R4 budget has only one prime of index at least three, E(3,2); E'(2,1) cannot absorb the other root. For sole-active R7, a prime contributes f cycles of length e, so two such primes require at least two cycles of length at least three. Index-one and index-two companions do not repair either contradiction. If n_P(W)=3 in the same output frame, the scalar multiplicity two is already impossible. These exclude the split face in those budgets, not every source in those sectors.

Under the complete active-support hypothesis n_P(W)>=2, every prime over p1 is ramified and its P contribution is at least two. Thus the P sum forces exactly one prime and a=f=1, n_P=2. Vertical-image primes are genuinely excluded by this hypothesis, rather than lost from the sum. With u=s-1, valuation of (7) then forces C(0)=0: the only possible negative term otherwise has order -1. On u=tw the restriction of P is the quadratic (8), so the Q-pole argument proves Q regular on the FIRST exceptional. The leading Q layer contributes lambda w^3, while its lower negative layers contribute polynomials of degree at most two after regularity; regular layers contribute constants. Consequently its restriction is cubic. The degree-(2,3) restrictions force residue degree one and make this exceptional a genuine Y-prime. Its volume order is exactly two, hence e=3. This proves FIRST; v(t)=1 alone would not have proved FIRST without the displayed Laurent calculation.

## Q54 conditional placement: PASS, not an exclusion

The independent oracle computes orders by membership in the three lattices, independently of the author checker's permutation iteration. The P1 fibre degrees are 3,18,27 and the P2 degrees are all nine. Under the literal smooth-Y, residue-one marked-cap contract, e=3 gives fibre order e/gcd(e,4)=3. It cannot cap Q54 or its neighbours at boundaries 2 and 3. The reviewed distinguished V1 leaf has the complete menu R3,R3,M3. If the actual algebraic M is that M3 cap in the same complete extension, the distinct N cannot occupy the already exhausted leaf menu and lies at distance at least two from Q54. This conclusion uses the complete marked leaf, not just a lattice with fibre degree three. It does not construct or exclude deeper regions.

The cap formula and smooth-Y hypothesis must not be dropped merely because the algebraic normalizer is normal, or because the prime has residue degree one. The application explicitly retains the literal contract. Likewise the projection-degree hypothesis does not follow from a two-cubic link. The two open adapters in the application are real requirements.

## Independent behavioral evidence and limits

The separate oracle differentiates the original chart; obtains e=3 from the order of an implicit nodal target equation, independently of the Jacobian order; tests five Q-pole mutations; calibrates a single cusp branch with contact multiplicity two to distinguish contacts from branch counts; computes Q54 fibre orders from lattices; and brute-forces the small cap-index menus independently of the author's divisor-of-four enumeration. These are exact local calibrations, not existence evidence for an original Keller source. The author's rational controls also retain arbitrary extraction length and index; no upper index bound follows from volume positivity alone.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: all stated application conclusions, preserving the exact face, same-coordinate complete projection hypothesis, and literal marked Q54 extension hypotheses.

UNNECESSARY DEPENDENCIES: GI exactness is not used to prove RM or the split-face implication; it establishes the relevance and preservation of this named carrier. R4/R7 and cable data are separate consumers, not inputs to RM.

NON-CLAIMS: no arbitrary row-8c admission, Q54 contradiction, complete covering realization, all-order GI exclusion, global Keller example, or unrestricted JC2 proof/counterexample. No authority, shared index, commit, or push was changed.

REOPENING CONDITION: a changed decisive map or a proposed application dropping any of the identified source/coordinate/complete-support/marked-cap conditions requires fresh review.
