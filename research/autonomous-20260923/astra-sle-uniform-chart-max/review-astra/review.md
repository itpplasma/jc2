# Independent audit of the uniform SLE chart control

23 September 2026. Reviewer: fresh Astra agent `astra_review_sle_uniform_chart`, not the author. No authoritative state, index, commit, or remote branch changed.

VERDICT: PASS WITH SCOPE (mathematical independent audit).

REVIEWED SCOPE: The explicit non-Keller polynomial pair satisfies the literal E1 chart and pole data, the displayed degree data, the polynomial homogeneous auxiliary equation, and the full *definitions* of an admissible complete GGHV chain with terminal ratio (2,3). These premises do not imply b>2a or preservation of the original eta edge under the prescribed centre shear. Separately, the denominator at an actual type-II regular corner is greater than one.

FIRST BAD BRIDGE: none within that scope. It would be invalid to replace the defined arithmetic chain by an actual chain of Keller pairs or to claim that the actual-Keller SLE producer is disproved. The author expressly avoids both steps.

## Frozen inputs and source depth

Exact base: `4e601b78827b83f23b7fc3112a83a352ccf6854a`.
Exact candidate patch SHA256: `c4302deb5b39f2874173cff7f3722d972b90d9f179802c5bc0e1b607cdf874ba`.
Proof SHA256: `107060333a9cf640f956ddff45c9551c9687b9f4fe36a8f2b47f38e4953ebc45`.
The independent oracle verified every source/artifact hash in the author's freeze.json and the patch digest. Review hashes are in this directory's freeze.json.

Read primary PDFs locally at the exact pinned versions, not just the author's paraphrases: GGHV 1708.07936v1, Definition 1.1 and Remark 1.2, Definitions 2.1–2.2 (including rendered printed p4), 2.8, 2.11–2.12, 2.18–2.19, Theorem 2.20, Remark 2.24, Definition 2.25, Proposition 3.2/Definition 3.3; GGV 1401.1784v3, Theorem 2.6 and Theorem 7.6. Read exact C42 proof and scoped review, lower-power pole proof's chart/shear sections, and Low's handoff control. No table-completeness assumption enters this audit.

## Reconstruction of the arithmetic chain

Use GGHV's formal corner (27 ≀ 7,5), whose geometric realization is (27/7,5); these cannot be interchanged when testing the final-corner inequality.

- Definition 2.2(1–2): (7,-4) lies strictly between (1,-1) and (1,0), and the endpoint difference is 5(4,7). The (1,-1) values are -14 and 1.
- Definition 2.2(3): d=7, barred coordinates (3,5), mu=3, enF=(9,15), weight 3. The bound really is l(bl-a)+1/bar(b), with unbarred b,a in its first term; I checked the rendered page. It is 14+1/5, so mu passes; 7 does not divide 3 and 3<7.
- Definition 2.2(4): (1,0) is a possible last lower corner via the possible final pair ((1,0),(0,-1)) in Definition 1.1(1), not via the upper direction (7,-4).
- The edge is nonsimple because enF_y-1=14 differs from gap=7. Definition 2.8 gives Gamma={0,...,5}; gamma=5 is allowed.
- The generated corner formula gives l1=7, a1=147-120=27, b1=5. Definition 2.11 gives 27/7-5=-8/7<0 and 7-27/5=8/5>1. Definition 2.12 applies through its positive-v(A0') branch.
- Definition 2.18 makes this a final corner. Definition 2.19 is complete at j=0: its child-edge condition has no indices, while its valid-edge, generation, finality, and l0=1 conditions all hold.
- Definition 2.25 also has no indices 0<=h<i<=0. This is a legitimate vacuous admissibility condition, not omitted evidence. The stronger face condition q0 not dividing d0 also holds: q0=7 and maximal d0=1. Indeed the first face is x²(x⁴y⁷-1)^10; the x exponent forces d0=1 when it is an (m d0)-th power in L(1), with m=2.
- Definition 3.3: bl-a=8, k=1<8/5, gcd(5,8)=1, and (2+3)5-3(8)=1. Thus (2,3) belongs to MN_1; its entries exceed one and are coprime. The optional terminal endpoint arithmetic also checks: direction (21,-16), normalized corner weight 1, candidate starts (6/7,1) and (1/7,0) of weights 2 and 3.

Theorem 2.20(8)'s face root substitution is realized literally, but (9)'s actual terminal type-I assertion is not claimed. Since l1=7, clause (13)'s original-corner index would be t=0 in an actual chain with these data. That conditional interpretation is sound.

## Polynomial and valuation reconstruction

For t=X^7Y^4, r=Y(t-1)^5, bracket differentiation gives

    [XY f(t),r]/r = 7t f'(t)+f(t)-15t f(t)/(t-1).

The displayed quadratic f=(t-1)(7t-8)/16 gives 1/2. Thus [F,r²]=r², while the eta weights are 3,7,14. The start of F is (15,9), aligned by 3/7 with (35,21). Every polynomial monomial of weight 3 has (i,j)=(1+7k,1+4k), k>=0. For the difference of two auxiliary solutions, its lowest t-order e would have coefficient factor 7e+1; hence the homogeneous kernel is zero. This proves uniqueness without a cutoff. It also holds in the relevant integral Laurent ring because j>=0 still forces k>=0.

The literal chart gives r=z²(1+zL)[z(1+zL)^4-1]^5, of order 2, so adding X² and X³ yields poles 2 and 3 with leading coefficient one. The full substitutions are polynomials in L with Laurent coefficients and the claimed degree ceilings. Original degrees follow from the unique highest monomials. The eta-face's omega-values are -6-5j, never 2.

Under Y=Z+X^-2, the leading eta term of Y is X^-2 (weight 8), and that of t is X^-1 (weight 4). Therefore that of r is X^-7 (weight 28). Squaring/cubing gives exactly X^-14 and X^-21; the added X²,X³ have negative eta weights. The old face is destroyed, while the same rational functions retain their E1 poles.

In the swapped orientation put x=a^7 and y=w+a^-4. Then the shifted r is

    a^7[((1+a^4 w)^7)-1]^5,

whose lowest w-term is 7^5 a^27 w^5. Its square/cube give (54,10) and (81,15), hence the same normalized (27/7,5) after converting a back to x^(1/7). This independently verifies the root multiplicities and shift, including coefficients.

The full bracket is 6XY(t-1)^9(21t-1)[Y(t-1)^5-X]. It vanishes on Y=0 and is not zero identically (e.g. X=1,Y=2). Thus no Keller certificate has been manufactured.

The author oracle reproduced successfully. `oracle.py` here uses independent SymPy differentiation, factored root shifts, valuation limits, and weighted scaling in place of the author's sparse-convolution/support filters; it ran successfully under timeout 120. Its negative control rejects the perturbed auxiliary. Exact arithmetic and closed formulas prove this single example; they do not stand for a universal search.

## Actual-source and novelty limits

GGV 7.6(8) says q0 does not divide positive d0 at a lowest type-II corner; 7.6(4) covers the remaining indices. Thus q=1 is impossible at every actual type-II corner. GGHV Remark 2.24 states the corresponding condition in its reversed chain convention. This correction is independent of the countercontrol.

The control extends Low's boundary-slope auxiliary example by giving a strict b<2a example that also meets the defined complete admissible chain and terminal (2,3) arithmetic. It does not satisfy GGHV Theorem 2.20 in full, nor GGV's global G0 certificate. A literal E1 substitution also does not construct the geometric common TD/T contract of a Keller source. The broad phrase “necessary-chain data” is safe only with the author's explicit list; it must not be expanded to every necessary condition derivable from a constant Jacobian.

CONDITIONAL SUFFIX THAT SURVIVES: the reviewed C42/SLE exclusion remains unchanged whenever its actual auxiliary, genuine edge, and b>2a hypotheses are supplied.

UNNECESSARY DEPENDENCIES: no finite census, old degree cutoff, or assertion that the control's terminal pair is type I is needed.

NON-CLAIMS: actual Keller existence; universal SLE failure with the Keller premise retained; any new admitted-chart exclusion; row-8c admission; JC2.

REOPENING CONDITION: a theorem using the full constant-Jacobian/global certificate to force the gate, or a valid replacement anchor propagated through the higher-weight centre shear.
