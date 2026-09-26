# Corrected scope of normalization and chart degree transport

23 September 2026. Author correction after independent scoped reviews.
This document supersedes the conclusions, not the frozen bytes, of
`../gghv-per-pair-scope-repair-low/proof.md` and
`../gghv-u-degree-transport-low/proof.md`.
No new decisive map, proof lemma, authority edit, or promotion is introduced.
The claims retained below are exactly the independently passed restrictions
of those packets. Their source dependencies and reviews are hash-pinned in
`freeze.json`.

## 1. Retained normalization and G=16 exclusion

Let (P,Q) be a noninvertible plane Keller pair over C with ordinary degree
ratio m:n in lowest terms, m,n>1. The nonminimal normalization lemma gives
a standard pair (P0,Q0) with attained support rectangle corners m(a,b),
n(a,b), where 0<a<b, and an actual polynomial inverse source map (A,B).
If M=deg A, N=deg B, then

    G=gcd(deg P,deg Q)=aM+bN, G0=a+b<=G.

The positive weights (M,N) make the corner uniquely maximal; its substituted
leading product is nonzero, so it cannot cancel. The standardizing translation
preserves the rectangles and corners. Thus reduced ratio is preserved,
and normalization does not increase either degree. A nonlinear inverse gives
G>=G0+min(a,b). This uses the primary rectangle theorem quoted in GGV
arXiv:1401.1784v3, Proposition4.7 proof, pp.16–18, and Proposition5.20,
p.29; it does not extend Proposition4.7's degree equality beyond minimal pairs.

GGHV arXiv:1708.07936v1 Theorem2.20 applies to every standard (m,n)-pair.
Its sections5–6 tables therefore apply to G0. They are imported printed
necessary filters; the algorithms have not been independently rerun.

For G=16 and ratio (2,s), odd s>1, the per-pair Heitmann bound and
G0<=G imply G0=16. Section5's sole sum16 family is F1 at (4,12), with
ratios (2j+3,3j+4) or their exchange, j>=0. Neither entry is2. Hence no
such noninvertible pair exists. This uses the unbounded F1 family and is
unaffected by the disputed small-degree eliminations below.

The independent source-scope review in
`../gghv-per-pair-scope-repair-low/review-luna/review.md` passes both these
claims and the standard-pair table scope. The geometric rectangle theorem,
Heitmann bound, and printed tables remain explicit external dependencies.

## 2. Retained u-degree transport and raw filters

Keep the original ring C[f,u]. Put p=deg_u A, q=deg_u B. For any attained
rectangle corner (c,e),

    deg_u R(A,B)=cp+eq.

Positive p,q make that corner uniquely maximal. If q=0, the constant
automorphism determinant -A_u B_f forces B=beta f+gamma and
A=alpha u+h(f), alpha beta nonzero. The top-column coefficient
alpha^c r_c(beta f+gamma) cannot vanish. The other zero case is symmetric.
Therefore, for the pair,

    g=gcd(deg_u P,deg_u Q)=ap+bq,

and either g>=G0 (both weights positive), g=a (p,q)=(1,0), or g=b
(p,q)=(0,1). Both weights cannot vanish. These are the same actual source
map and the same u, not degrees in a substituted chart.

In the common exact TD/T chart, the reviewed input is d=2g, reduced ratio
2:3, and G<=4g+1. GGHV17 section6 gives the following complete RAW
predecessor list through G0<=45, allowing output exchange:

| G0 | Corners |
| --- | --- |
| 25 | (5,20) |
| 28 | (7,21) |
| 32 | (8,24) |
| 33 | (9,24) |
| 36 | (8,28), (9,27) |
| 40 | (8,32) |
| 42 | (7,35), (12,30) |
| 44 | (11,33) |
| 45 | (9,36), (12,33) |

Every row is retained irrespective of later exclusions, including sum25
and sum40. The cutoff is legitimate: 3G0<=135 lies within the table's150.

At d=20, g=10 and G0<=G<=41. Positive weights are impossible, and no
listed corner has coordinate10. Thus this exact chart cell is excluded.

At d=22, g=11 and G0<=G<=45. Only corner (11,33) has coordinate11.
It gives (p,q)=(1,0) and G=11M+33N<=45, hence M=N=1 and G=44.
Thus the only numerical possibility at d=22 has u-degrees(22,33),
ordinary degrees(88,132), and normalized predecessor(11,33). Inverse
normalization is affine. This is a filter, not a Keller realization.

The fresh review in `../gghv-u-degree-transport-low/review-luna/review.md`
passes the transport, raw census, d20 exclusion, and d22 filter at this
scope. These conclusions use no GGHV22 small-case elimination, H5-std,
Corollary D, or universal 125-or-exception assertion. The previous21 exact
substitution probes are retained only as corroboration; no new computation
or repeated test is required for this restriction of scope.

## 3. Source-audit boundaries and withdrawn conclusions

The compound arbitrary-pair statement G=36 or G>=42 is not established by
the earlier packet. Sum25, degrees(50,75), is a raw standard-pair row.
Its cited GGHV14 section5 route omits the preliminary source reduction to
its Laurent cases and gamma dichotomy. That H5-std bridge remains OPEN.
The inverse-automorphism gap alone cannot justify silently dropping this
predecessor. No numerical d>=18 floor is claimed here.

The other case-specific source routes are recorded separately, not used
as premises for the retained filters:

- Sum28, degrees(56,84): the fresh source-scope review points to GGHV22
  section3's intersection-number contradiction using Moh Theorem7.3.
  Section6 is not a direct substitute without matching its different
  polygon/source hypotheses.
- Sum33 is composite. Its proposed exclusion uses GGHV22 Proposition4.2
  and section5 Theorem5.1, not a prime-gcd theorem. The fresh review accepts
  that row-specific route; this correction makes no new source application.
- Sum40: the fresh review supplies a possible-lower-corner repair via
  GGV16 Remark3.20, Definition3.17, and Proposition3.29, after the GGHV22
  section3 translation. Earlier summaries described a narrower minimal
  scope. The raw filters above retain sum40 and are independent of resolving
  that source-scope disagreement.

These are source-audit statements conditional on their exact imported
hypotheses, not author promotion of a compound numerical exclusion.

The exact admitted d18,G36 cell, with degrees(72,108) and u-degrees(18,27),
is now excluded by the separately reviewed G3 and G1' producer, integrated
as C_20260923_ROW8C_D18_CHART_CELL_EXCLUSION at commit8d081663.
The relevant proof and fresh review are
`../big-picture-after-bl2-max/after-bl3/d18-g1-author/{proof.md,review-luna/review.md}`.
They supersede the earlier reconciliation's open G1' diagnosis at this exact
chart scope. They do not prove a numerical d>=18 floor or arbitrary chart
admission. Those remain open in this packet, and d22 is not claimed to be
the first surviving value. No complete lower-degree floor is asserted here.

H108 and the full arbitrary-pair 125-or-exception statement have not been
independently established by either author packet. A literal primary theorem
quotation does not repair the missing source applications; neither statement
is a premise here. No conclusion about unrestricted JC2 or chart production
is drawn. The old frozen proofs and reviews remain unchanged so the first
invalid bridges and the surviving results remain reproducible.
