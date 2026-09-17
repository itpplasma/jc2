# GGV 2016 restrictions on H(P), in our notation

Source: Guccione, Guccione, Valqui, "The two-dimensional Jacobian Conjecture
and the lower side of the Newton polygon", arXiv:1605.09430v2 (17pp, 3
sections + outlook + refs). Read in full (primary text, all pages 1-17,
including proofs, for internal verification only; statements below are
restated, proofs are not reproduced per the copyright rule).

Companion paper [7] in GGV's numbering = Valqui-Guccione-Guccione, "On the
shape of possible counterexamples to the Jacobian Conjecture", J. Algebra 471
(2017) = our `ggv-2017-shape.pdf`, already partially imported
(GGV17-DEFB, GGV17-C79, ...). [10] = Heitmann 1990 = our `heitmann-1990.pdf`
(HEIT90-* entries). [4] = Cassou-Noguès 2011, [14] = Makar-Limanov 2014
("On the Newton polygon of a Jacobian mate") - NEITHER is in our
`literature/` folder; their content below is only as restated by GGV.

Setting (GGV notation): K char-0 field, L=K[x,y]. A Jacobian pair is
P,Q in L with [P,Q]:=P_x Q_y - P_y Q_x in K^x. H(P) = Newton polygon of P.
For a minimal counterexample pair, taken as a "standard (m,n)-pair" in the
sense of [7, Definition 4.3]/[7, Corollary 5.21] (P(0,0)Q(0,0)!=0, m,n
coprime, common (m,n)-power leading forms), A denotes the end point of the
edge of H(P) crossing the main diagonal, ABOVE the diagonal, A' the same
edge's start point BELOW the diagonal, and A_0 := (1/m)A, A'_0 := (1/m)A'.
[7] restricted A_0 (upper side); THIS paper restricts A'_0 (lower side,
i.e. the region between the origin/monomial run of H(P) and the diagonal).

## R1. Global slope-1 edge exclusion (Corollary 1.6, p.5)

Hypotheses: P,Q in L=K[x,y], [P,Q]=mu in K^x. NO minimality, NO standard-pair
hypothesis - holds for every polynomial Keller pair.

Statement: there is no edge of the Newton polygon of P with slope 1.

This is GGV's generalization (via Theorem 1.5, an exact-differential/formal-
residue argument on Laurent-Puiseux series, itself built on Lemma 1.1 and
Proposition 1.4) of a result GGV attribute to Cassou-Noguès [4] with a proof
method from Makar-Limanov [14]: "the support of a component of a Jacobian
pair cannot have an edge with slope 1" (GGV p.2, restating [4]). See
`01-collision-verdict.md` - this is the statement that decides the verdict.

## R2. No obstruction below the 2y=x line (Proposition 2.8 + surrounding text, p.7)

Hypotheses: (P,Q) a standard (m,n)-pair, (a,b):=(1/m)en_{rho,sigma}(P) with
a>b>0, for a direction (rho,sigma) in the open lower-right arc
](0,-1),(1,-1)[ hookrightarrow ](0,-1),(1,0)[.

Statement (as summarized by GGV in the introduction, p.2): no point below the
line 2y=x can be discarded as a possible A'_0 - GGV exhibit an explicit
witness family R:=x^k(1+x^2y)^j, G:=-(1/(j+k))x^{k-1}(1+x^2y)^{j+1} realizing
any (a0,b0)=(k,0)+j(2,1), k,j>0, with [G,R]=R^2. This is a NON-restriction: a
positive existence result marking out the region GGV's method cannot touch.

## R3. Main restriction template (Theorem 3.6, cited in the Introduction, p.2, eq. 0.1)

Hypotheses: (P,Q) a Jacobian pair, A'_0 a possible last-lower-corner value in
the sense above.

Statement: there must exist a direction (rho,sigma) and (rho,sigma)-
homogeneous G,R in L such that A'_0 = en_{rho,sigma}(R) and [G,R]=R^2 (i.e.
Corollary 2.6's exponent i can always be taken =2, not just i>=2). Every
further restriction (R4, R5 below) is obtained by showing no such (rho,sigma,
G,R) exists for the excluded points.

## R4. Quadratic corner bound (Proposition 3.26, cited p.2)

Hypotheses: (a',b') a possible A'_0 for a standard minimal pair.

Statement: b' <= (a'-b'-1)^2.

## R5. No admissible ratio-(n'+1)/n' corner (Proposition 3.29, cited p.2)

Hypotheses: same as R4.

Statement: no possible A'_0 has the form wp*(n'+1,n') for wp,n' in N
(wp = "weight", GGV's Gothic p).

## Corner/family discard ledger (p.16-17, "Remark 3.31" and the closing paragraph)

- R5 alone already excludes A'_0 in {(2,1),(3,2),(6,3),(8,4)} (all of the
  form wp(n'+1,n')).
- A_0=(10,25) forces A'_0=(2,1) [excluded] -> discards Heitmann [10, Thm
  2.24] corner A_0=(10,25).
- A_0=(14,35) forces A'_0 in {(6,3),(3,2)} [both excluded] -> discards
  A_0=(14,35).
- A_0=(8,32) forces A'_0=(8,4) [excluded] -> discards A_0=(8,32).
  ("So our results permit to discard three of the corners of [10, Theorem
  2.24].")
- Families (5k+3,3k+2) and (4k+3,k+1) of Heitmann [10, Thm 2.25], both
  corresponding to A_0=(7,21), force A'_0=(2,1) [excluded] -> BOTH families
  discarded. GGV: "This is the first time since Heitmann found the corners,
  that one of the infinite families can be discarded."
- Beyond Heitmann: three corners of [7, Remark 7.9] not in Heitmann's own
  list are also discarded: B_0=(6,15),B_1=(6,18+6k) with 18+6k not a
  multiple of 30 (-> A'_0=(6,3), excluded); B_0=(8,28),B_1=(8,40) (->
  A'_0=(8,4), excluded); B_0=(9,21),B_1=(9,27) (-> A'_0=(9,6), excluded).

Caveat: GGV's A_0/A'_0/B_0/B_1 coordinates are in GGV's own frame (endpoints
of the diagonal-crossing edge of H(P), normalized by 1/m). The map from
these to this repository's (u,v) RNS corner labels (u+v=g, HEIT90-P114's
(D,E)) is NOT made in this note - it requires carrying GGV's [7, Section 1]
sign/direction conventions through explicitly, exactly as HEIT90-P113's
caveat already flags for the slope convention. Do not assume numeric identity
of e.g. "(10,25)" here with any repository corner of the same digits without
doing that translation first.

## Bearing on the monomial short edge / first mixed face (item 4)

GGV's own object of study in Sections 2-3, "the lower part of (1/m)H(P)", is
structurally the same region our RNS route calls the monomial short edge
followed by the first mixed face: GGV fix a direction (rho,sigma) in the
open lower-right arc and a point (a,b)=(1/m)en_{rho,sigma}(P) with a>b>0,
and prove (R2/Prop 2.8, R3/Thm 3.6) that the (rho,sigma)-leading form R at
that corner is NOT a monomial (Remark 2.3, "R is not a monomial") and
satisfies a Lie-power relation [G,R]=R^2. That is exactly the shape of a
transition point from a monomial run near the axis/origin to a first
non-monomial ("mixed") face - GGV's "last lower corner" (Definition 3.17,
not extracted verbatim here) is their name for what this repository calls
the first mixed face's starting corner. No claim of formal identity is made
- the correspondence would need GGV's Definition 3.17 and our monomial-
short-edge definition (`research/r17-rns-terminal-solver-20260917/11-two-
edge-coupling.md`, `research/r20-dicritical/01-degrees-and-comparison.md`)
lined up explicitly, which is future work, not done here. If that bridge is
built, R2 (Prop 2.8, an EXPLICIT witness family x^k(1+x^2y)^j) is a ready-
made source of non-obstruction examples to test against, and R4/R5 (the
b'<=(a'-b'-1)^2 bound and the wp(n'+1,n') exclusion) are ready-made necessary
conditions the first-mixed-face corner would have to satisfy under GGV's
standard-(m,n)-pair hypothesis, which should be checked against whatever
corner the monomial-short-edge construction currently produces.
