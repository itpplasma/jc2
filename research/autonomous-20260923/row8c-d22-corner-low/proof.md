# Common-chart d=22: two corner exclusions and the surviving (11,33) row

23 September 2026. AUTHOR-PROOF, independent review required. Owner:
row8c_d22_corner_astra_low. No authoritative status changes.

## Exact implication and scope

On the exact original-plane E1 chart below, let d be even, d>=4, and
2d-2 <= G <= 2d+1. Suppose the Keller outputs have u-degrees (d,3d/2)
and ordinary degrees (2G,3G). Their ordinary leading forms are necessarily

    P_top = c u^d f^(2G-d),  Q_top = c' u^(3d/2) f^(3G-3d/2).

They admit a legal standard (2,3)-pair presentation with unchanged initial
corner A0=(d/2,G-d/2). For d=22, the GGHV17 section 6 enumeration excludes
G=42 and G=45, while G=44 matches its surviving row (11,33), A1=(19/4,8),
(m,n)=(2,3), maximum degree132. GGHV22's table concerns maximum degree<125
and supplies no further exclusion of this row.

The elementary leading-form theorem is independent of the new nonminimal
normalization lemma. The two exclusions use the external standard-pair
classification at its actual scope, and are CONDITIONAL pending fresh
review of that scope and this adapter. Assuming the parent task's prior
normalization/d18 exclusions, d22 has only G44 among {42,44,45} left by
this test. This packet does not establish that d22 is the first possible d,
or exclude G36 at larger d. It does not produce the chart for arbitrary
row8c sources, and is not an unrestricted JC2 proof.

Original carrier: P,Q in C[f,u], a global polynomial source coordinate
system, J(P,Q) in C*, with the exact marked E1 chart. Consumer: common-chart
row8c(b2). New information beyond the monomial J=0 control is the joint
constant Jacobian, which forces a square/cube ordinary leading pair, and
the necessary standard-pair corner enumeration. First checkpoint: determine
A0 before looking up the table; done below. No numerical search is decisive.

## 1. Chart input and general degree lemma

Use the reviewed E1 pole-degree transfer, also explicitly used in Claude's
Thm D (`research/coord-20260922/bl2-r8c-72-108-leading-form/proof.md`, section2):

    P = sum_{j=0}^d b_j(f) L^j,
    L = f^3 u + f^(-2) beta(f),  deg beta<=4,
    b_j in C[f,f^(-1)],  deg_f b_j<=2.

This expansion lives in C[f,f^(-1),u], while the resulting P lies in C[f,u].
Let t_j be the highest f-exponent of nonzero b_j. With ordinary weight one
on f,u, the highest form of the jth summand is its nonzero scalar times
f^(t_j+3j)u^j, of weight t_j+4j. Every use of the beta summand loses at least
two units of weight. Among terms attaining max_j(t_j+4j), their distinct
u-exponents j prevent cancellation. Therefore

    deg P = max_j(t_j+4j),
    t_j <= min(2, 2G-4j).

The same argument works for Laurent exponents: the grading is defined on
the Laurent ring and agrees with ordinary degree once P is polynomial.
The top form of P contains only monomials u^j f^(2G-j) with

    ceil((G-1)/2) <= j <= d.                         (1)

In particular, when 2d-2<=G<=2d+1 and d is even, its possible u-exponents
are contained in {d-1,d}. This includes the delicate G=2d-2 endpoint:
the chart alone allows the d-1 monomial, which must not simply be omitted.

## 2. The joint Keller condition removes that endpoint

Write F=P_top and H=Q_top. Their degrees are 2G and 3G, and their bracket
vanishes because J(P,Q) is constant and 5G-2>0. Euler's homogeneous
identities, together with this bracket equation, give

    2F dH = 3H dF.

Hence H^2/F^3 is constant in C(f,u). Unique factorization and coprimality
of 2 and 3 give F=c R^2 and H=c' R^3 for a homogeneous polynomial R of
degree G. This is an elementary characteristic-zero polynomial statement.
The least u-exponent of a square is even. By (1) it is at least d-1, and
its greatest exponent is at most d. Since d is even, its least exponent
must equal d. Thus F=c u^d f^(2G-d), and the cube formula for H follows.
In particular the maximal u-column actually contains the top monomial;
no identification of total-degree and u-leading forms has been assumed.

This proves the general leading-form statement. At d22 its top monomials
are respectively u^22 f^62, u^22 f^66, u^22 f^68 for G42,44,45, with Q
exponents (u,f)=(33,93),(33,99),(33,102).

## 3. Legal standard-pair adapter

Set x=u, y=f. The Jacobian changes sign and remains a nonzero constant.
The ordinary degree ratio and x-degree ratio both equal 2/3. From section2,

    en_(1,0)(P)=(d,2G-d),
    v_(1,-1)(en_(1,0)(P))=2d-2G<0.

These are precisely the conditions in GGV17 Definition4.3 for a (2,3)-pair.
The leading form is a single monomial, so st_(1,1)(P)=en_(1,0)(P) as well.
GGV17 Proposition5.20 supplies a translation y -> y+lambda making the pair
standard while preserving its ordinary degrees and en_(1,0). This is an
actual polynomial source automorphism of C[x,y]; the inverse translation
is polynomial, and it preserves the Keller condition and noninvertibility.
It is not a rational substitution or a new surrogate source. The initial
corner is therefore exactly A0=(1/2)en_(1,0)(P), with the same value obtained
from Q/3. No invocation of minimality or of a general degree-preserving
normalization theorem occurs here. The chart presentation need not survive
the translation: it has already supplied the invariant corner being used.

## 4. Primary-source comparison

Sources, all read as retained local primary PDFs:

* GGV, arXiv:1401.1784v3, Definition4.3 printed p15 and Proposition5.20 p29.
  Local copy: `../gghv-per-pair-scope-repair-low/sources/1401.1784v3.pdf`.
* GGHV, [arXiv:1708.07936v1](https://arxiv.org/pdf/1708.07936v1),
  Theorem2.20 pp12-14, section5 pp24-26, section6 pp27-29. Local copy:
  `../gghv-per-pair-scope-repair-low/sources/1708.07936v1.pdf`.
* GGHV, [arXiv:2204.14178v1](https://arxiv.org/pdf/2204.14178v1),
  section2 pp2-3 and its ten-row table. Local copy:
  `../gghv-per-pair-scope-repair-low/sources/2204.14178v1.pdf`.

Theorem2.20 starts with every standard (m,n)-pair and identifies
A0=(1/m)en10(P) in item6. Section6 lists the necessary cases through maximum
degree150; the opposite ordering is obtained by exchanging m,n. Its first
thirteen family entries have a+b<=35. They cannot contain any corner below.
Its remaining three tables list chains of lengths1,2,3 and give:

| G | degrees | chart A0 | entries at that sum in section6 | result |
|---|---|---|---|---|
|42|(84,126)|(11,31)|(7,35), (12,30)|chart corner absent|
|44|(88,132)|(11,33)|(11,33), A1=(19/4,8), (2,3)|listed necessary case|
|45|(90,135)|(11,34)|(9,36), (12,33)|chart corner absent|

These are comparisons of the actual standard-pair A0, not comparisons of
un-normalized ordinary degrees with a table. Exchange of m,n cannot create
a missing A0. Consequently the G42 and G45 standard pairs contradict the
necessary enumeration. For G44, lookup is consistent and gives no
contradiction. GGHV22's section2 cutoff is strictly125, so its absence of
(11,33) is outside the enumerated scope, not an exclusion.

Read depth: the theorem hypotheses and conclusion, relevant section5
family-corner bounds, the complete section6 tables, and GGHV22's section2
scope/table were checked. The enumeration algorithm was not independently
reimplemented and every theorem behind it was not reproved. Its completeness
is an explicit imported literature dependency, not certified by a local
script or by agreement between agents.

## 5. Closest controls and exact limits

For G44, P0=f^66 u^22+f^2 and Q0=f^99 u^33 are polynomial and realize the
chart expansion with beta=0, b22=1, b0=f^2. The exact E1 coefficient bound2,
u-degrees22,33, ordinary degrees88,132, single top forms and A0=(11,33)
all hold; the x-leading start has negative x-y value, so this leading data
is already standard. But their Jacobian is 66 f^100 u^32, not constant.
Thus leading forms and table membership alone do not exclude the row.
This is a control for the restricted lookup test, not a Keller realization
or a proof that deeper use of the chart and Keller equations must fail.

The same construction P0=f^(2G-22)u^22+f^2, Q0=f^(3G-33)u^33 also supplies
non-Keller controls for G42,45; in the Laurent chart b22=f^(2G-88), which
obeys its upper bound2. These controls do not contradict the table's Keller
hypothesis. The plane square/cube and standard Newton-corner arguments have
no application to the three-dimensional control in docs/control-normalization.md.

The next actual blocker is the listed G44 chain, rather than merely a degree
pair. Its fractional next corner (19/4,8) might be incompatible with the
retained E1 geometry, but no such incompatibility is asserted here. The
original common-chart production and unrestricted JC2 remain OPEN.
