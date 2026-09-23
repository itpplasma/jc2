# Independent Luna review: common-chart d=22 corner exclusions

23 September 2026. **INDEPENDENT-PASS-WITH-SCOPE** for the leading-form theorem and the stated GGHV17 corner lookup, conditional on the exact original-plane E1 chart and the cited published enumeration. The d=22 standard-pair corners for G=42 and G=45 are absent from the GGHV17 section 6 list; G=44 is present. This result does not exclude G=36 at larger d and does not establish chart admission for arbitrary row-8c sources.

## Frozen inputs and limits

- Exact base: `7c4f64867ce48c1442fa752964daa204f8a1607b`.
- Candidate patch SHA256: `8597f3961ae594858f087a327f925af789928bebbbc641614d21b258f3ad2652`.
- Candidate proof SHA256: `d43e37bf7d3040db16ab1eecb33f3cd0efab956eb19b072e2d3126f818c5c38b`.
- Primary PDFs inspected: GGHV17 arXiv:1708.07936v1, GGV17 preprint arXiv:1401.1784v3, and GGHV22 arXiv:2204.14178v1. The GGHV17 enumeration algorithm and its completeness were not independently reimplemented or reproved; that remains an imported literature premise.
- Theorem T/E1 chart validity is used at its reviewed scope. This review does not extend its chart hypotheses to arbitrary row-8c sources.

## Leading-form theorem

Write the stipulated Laurent expansion as
\[
P=\sum_{j=0}^d b_j(f)L^j,\qquad L=f^3u+f^{-2}\beta(f),\qquad \deg\beta\le4,
\]
with each nonzero Laurent coefficient having top exponent (t_j\le2). With ordinary weight one on (f,u), the highest-weight term contributed by the (j)-th summand is a nonzero scalar multiple of (f^{t_j+3j}u^j), with weight (t_j+4j). Any use of the beta term lowers weight by at least two. Terms at the maximum weight from distinct (j)'s have distinct (u)-exponents, so cannot cancel. Thus \(\deg P=\max_j(t_j+4j)\), and a top-form monomial of degree (2G) has (t_j=2G-4j\le2\); equivalently
\[
\lceil(G-1)/2\rceil\le j\le d,
\]
and its monomial is proportional to (f^{2G-j}u^j). This reasoning remains valid in the Laurent ring; since the resulting P is polynomial, the computed ordinary top form is the same one in \(\mathbb C[f,u]\).

For a Keller pair with ordinary degrees (2G,3G), the bracket of its top homogeneous forms is zero: the bracket has degree at most (5G-2>0), whereas the full Jacobian is constant. Euler's identity then gives (2F\,dH=3H\,dF), hence (H^2/F^3\in\mathbb C^*\). Unique factorization and coprimality of 2 and 3 give (F=cR^2,H=c'R^3) for a homogeneous R of degree G. In the interval (2d-2\le G\le2d+1), with even d, the allowed top-form u-exponents lie in \(\{d-1,d\}\). The least exponent in a square is even, so it must be d. As its largest exponent is at most d, the top forms are exactly
\[
P_{top}=c f^{2G-d}u^d,\qquad Q_{top}=c'f^{3G-3d/2}u^{3d/2}.
\]
This includes the delicate lower endpoint (G=2d-2); no absent d-1 term was assumed. The stated general theorem is valid for the chart hypotheses and even d in the claimed interval.

## Standard-pair adapter and literature comparison

Set x=u and y=f. The Jacobian changes sign only. The pair has equal ordinary-degree and x-degree ratios 2:3. From the leading form,
\[
\operatorname{en}_{(1,0)}(P)=(d,2G-d),\quad
v_{(1,-1)}(\operatorname{en}_{(1,0)}(P))=2d-2G<0.
\]
These are the (2,3)-pair conditions of GGV17 Definition 4.3. The leading form is a single monomial, so its \((1,1)\)-support endpoint equals that same corner. GGHV17 Theorem 2.20(6) identifies (A_0=\tfrac12\operatorname{en}_{(1,0)}(P)) for every standard pair. GGV17 Proposition 5.20 supplies a polynomial automorphism that standardizes a pair while preserving its ordinary degrees and this \((1,0)\) endpoint; its final clause puts the automorphism in the polynomial ring when the inputs lie there. Therefore the table test uses the correct standard-pair corner, with no minimality assumption and no unsupported preservation of the E1 chart after standardization. The latter is not needed: the invariant corner is what is transported.

For d=22 this gives (A_0=(11,G-11)):

| G | ordinary degrees | A0 | GGHV17 section 6 comparison | outcome |
|---:|---:|---:|---|---|
| 42 | (84,126) | (11,31) | no matching corner; length-one entries at this sum are (7,35), (12,30) | excluded by the necessary enumeration |
| 44 | (88,132) | (11,33) | listed with A1=(19/4,8), (m,n)=(2,3) | survives this test |
| 45 | (90,135) | (11,34) | no matching corner; length-one entries at this sum are (9,36), (12,33) | excluded by the necessary enumeration |

I checked the actual section 6 text and tables. It describes the admissible chains generated from the all-standard-pair Theorem 2.20 and lists the 34 shapes through maximum degree 150; these are necessary cases, not assertions that a listed chain is realized by a Keller pair. The exact G=42 and 45 sum-corner comparisons above are correct. GGHV22's Theorem 2.1 concerns maximum degree strictly below 125 (with the exceptional (72,108) pair). It has no application to G=42,44,45, whose maximum degrees exceed 125. In particular, G=44 is not excluded by that result.

The scope does not cover G=36 at d=20 or at larger even d: G=36 lies outside (2d-2\le G\le2d+1) once d=20, and the proof asserts nothing about such a value. It also does not prove that an arbitrary row-8c Keller source admits the stipulated global E1 chart. The author’s non-Keller leading-form examples correctly show that corner membership and the face data alone do not establish a Keller realization or contradict the external classification.

## Disposition

Pass with scope: the leading-form theorem and the d=22 exclusions of G=42 and G=45 follow from the stated chart contract and the cited all-standard-pair chain classification. G=44 remains a necessary listed possibility at this scope. Keep the GGHV17 enumeration as an external dependency; no result here settles the listed fractional next-corner condition, the G=36 possibilities at larger d, universal chart production, or unrestricted JC2.
