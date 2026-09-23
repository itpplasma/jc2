# Transport of source-coordinate degree through rectangle normalization

23 September 2026. AUTHOR-PROOF, conditional on the separately frozen
nonminimal normalization lemma; the lower-degree floor additionally imports
the stated scoped standard-pair eliminations.
Owner: gghv_table_scope_astra_low. No self-review or authority changes.

The common TD/T chart measures ordinary degree and u-degree in the same
original ring C[f,u]. Keeping both measurements through its actual source
normalization excludes d=20 and all but one numerical case at d=22.

## 1. Carrier and inputs

Use the source normalization in
`../gghv-per-pair-scope-repair-low/proof.md`, sections 1–2. Its status remains
conditional here pending independent review. For an original plane Keller
pair with reduced degree ratio m:n, m,n>1, it gives a standard pair
(P0,Q0) with support rectangles having nonzero corners m(a,b), n(a,b),
0<a<b. The original pair is

    P=P0(A(f,u),B(f,u)), Q=Q0(A(f,u),B(f,u)),

where (A,B) is an actual polynomial automorphism of the original source.
Set M=deg A, N=deg B, p=deg_u A, q=deg_u B. The earlier lemma gives
ordinary gcd G=aM+bN and normalized gcd G0=a+b.

The primary table source is GGHV, arXiv:1708.07936v1, Theorem 2.20 and
section 6, printed pp.12–14 and 27–29. Exact PDF hashes and the prior packet
are pinned in `freeze.json`; source PDFs are retained in that packet.
The finite tables are used at standard-pair scope. The census below keeps
ALL their ratio-2:3 rows through normalized sum45, including rows later
eliminated. Thus the d20 and d22 conclusions need no GGHV22 elimination.
The full lower-degree floor separately consumes the known standard-case
exclusions of maximum degrees84,96,99 and the reviewed Theorem D case.
In particular the disputed G0=40 elimination is never used. The controller
reports that its GGV16 Proposition 3.29 consumer may require global
minimality, not merely standardness. The literal arbitrary-coordinate
125-or-exception theorem is not used here.

## 2. The u-degree lemma

For any rectangle polynomial R with nonzero corner (c,e), c,e>0, and any
polynomial automorphism (A,B) of C[f,u],

    deg_u R(A,B) = c p + e q.

If p,q>0, every other support monomial has strictly smaller (p,q)-weight.
The corner term has nonzero leading u-coefficient in C[f], an integral
domain, so it cannot cancel. This proves the formula in that case, even
for substitutions with nonconstant leading coefficients.

Suppose q=0. Then B=b(f). Since the automorphism has a nonzero constant
Jacobian, its determinant is -A_u b'(f). Both factors are polynomials,
so both are nonzero constants. Thus B=beta f+gamma and
A=alpha u+h(f), with alpha,beta nonzero constants. In particular p=1.
Write R=sum_i r_i(y)x^i. The top column r_c is nonzero, because its y^e
coefficient is the rectangle corner coefficient. Its substitution
r_c(beta f+gamma) is nonzero, and the coefficient of u^c is
alpha^c r_c(beta f+gamma). No lower column contributes to u^c.
Thus deg_u R(A,B)=c. The case p=0 is symmetric and gives q=1 and degree e.
Both p=q=0 are impossible for an automorphism. QED.

Apply this lemma to P0 and Q0. Their reduced u-degree ratio is also m:n,
and the u-degree gcd is

    g=ap+bq.

Consequently exactly the following alternatives are possible:

    p,q>0: g>=G0;
    (p,q)=(1,0): g=a;
    (p,q)=(0,1): g=b.

These statements retain the original coordinate u. They do not declare a
new normalized coordinate to be the chart coordinate. The standardizing
translations from the previous packet are included in the same (A,B).

The inexpensive falsifier probes in `check.py` directly substitute seven
explicit automorphisms into three rectangle polynomials and expand them
exactly with SymPy. They include both zero-weight orientations, nonlinear
shears, translations, and two positive weights. Nonconstant top-column
coefficients test possible zero-weight cancellation. A deliberately
noninvertible substitution B=0 makes a top column disappear, showing why
the zero-weight argument needs its hypothesis. These finite probes are
corroboration; the universal result is proved above. They construct no
Keller counterexample.

## 3. Complete predecessor census through G=45

On the common TD/T chart, the reviewed inputs give m=2,n=3, d=2g and

    deg(P,Q)=(2G,3G), 16<=G<=4g+1.

We do not use the preceding packet's proposed G=36-or-G>=42 conclusion:
the independent scope audit flags its removal of G0=40. For G<=45,
every standard predecessor satisfies G0<=45, hence maximum degree <=135,
within the section 6 cutoff150. Keeping all raw ratio-2:3 rows, including
those later eliminated, gives:

| G0 | Initial corners, allowing output exchange |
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

The two length-one sum45 rows share (9,36), with opposite output ratios;
the length-two sum45 row also begins at (9,36). The first four rows are
families F2/F3, F9, F22, F17 in the section 6 family list. Family F1 has
no ratio2:3 member. The later tables supply the other rows. This is the
complete raw normalized-predecessor census at this bound, not an assertion
that original coordinate degrees themselves appear in the table. In
particular sum40 is retained regardless of the disputed later elimination.

## 4. The d=22 cell and lower degrees

At d=22, g=11 and G<=45. In the census every G0 exceeds11, so the
positive-weight alternative is impossible. The gcd g must therefore
equal one corner coordinate. Only (11,33) has such a coordinate.
It forces (p,q)=(1,0), G0=44, and

    G=11M+33N, M,N>=1.

Together with G<=45 this implies M=N=1 and G=44. Thus the inverse source
map is affine, with B=beta f+gamma and A=alpha u+delta f+epsilon,
alpha beta nonzero. The only remaining numerical cell at d=22 is

    deg_u(P,Q)=(22,33), deg(P,Q)=(88,132), A0=(11,33).

In particular G=36, G=40 and G=42 are impossible there; so are every other
G<=45 except44, without using any later elimination of a table row. G=45 also needs to be
checked, because the chart upper bound is45; it is excluded by this same
complete census. G=44 cannot come from a sum36, sum40 or sum42 predecessor
because none of those corners has a coordinate11. The (11,33) row has
next corner (19/4,8) in the length-one table. No coefficient-system
exclusion for that row is asserted.

The same raw census supplies the lower-degree checkpoints without
assuming a universal ordinary-degree floor. For g<=10 and G<=4g+1, all
normalized sums exceed g, so g must equal a corner coordinate. Heitmann's
per-pair G>=16 first gives g>=4. For g=4,5,6 there is no compatible
corner with G0<=4g+1. For g=7 the only corner is (7,21), and
7M+21N<=29 forces M=N=1, G=28. For g=8 the only corner is (8,24), and
8M+24N<=33 forces M=N=1, G=32. These are the standard cases of maximum
degrees84 and96, respectively. Their scoped exclusions are imported from
GGHV22 section3 (or its alternative section6) and GGHV17 Proposition6.1.
Thus d<18 is excluded with those stated literature consumers.

At d=18, g=9 and G<=37, the only compatible corners are (9,24) and
(9,27). In both cases the inverse is affine: any nonlinear inverse raises
G by at least9 above G0. They give G=33 and G=36, respectively. The
first is the standard maximum-degree99 case excluded in GGHV22 section5.
The second has original degrees(72,108) and u-degrees(18,27); the
independently reviewed Theorem D consumer excludes this exact common-chart
case. We reuse that scoped exclusion; it is not authored or reviewed here.

At d=20, g=10 and G<=41, none of the available raw corners has coordinate10,
and positive weights would give g>=25. Hence d=20 is excluded without any
GGHV22 elimination. In particular the disputed (8,32) row is incompatible.
TD requires d even, so there are no intervening odd-d cells. Conditional
on the specified lower-degree literature consumers and Theorem D's actual
common-chart contract, the first surviving numerical cell is therefore
d=22, G=44, degrees(88,132), with precisely the normalized predecessor
(11,33). This is a numerical survivor, not a Keller realization.

## 5. Scope and controls

No bad bridge was found in the proposed u-degree formula. The potential
failure was cancellation along a zero-weight edge; the actual polynomial
automorphism forces an affine transcendental substitution and prevents it.
Dropping invertibility can cause the tested failure. The d22 checkpoint
required adding G=45 to the proposed census; omitting it would leave a gap.
The pending normalization review also flagged the sum40 elimination. Keeping
that row changes no chart conclusion here: its possible g values are 8,32,
or at least40, incompatible with g=10 or11. This repairs those chart
consumers without claiming that arbitrary G=40 pairs are excluded.

The first remaining step is to use the full joint Keller equation and the
actual E1 chart expansion on the (11,33) chain. The degree transport alone
does not exclude that chain, produce a chart for general row8c sources,
or solve unrestricted JC2. The plane-specific imported rectangle and
corner results keep the three-dimensional control outside this argument.

Local source inputs are the prior normalization packet, Theorem T and its
review, TD(iv), and the fresh Theorem D review at
`research/coord-20260922/bl2-r8c-72-108-leading-form/review-luna/review.md`.
Their exact bytes are pinned in the manifest. In particular D is used only
at its actual (72,108), u-degree(18,27), common-chart scope.
