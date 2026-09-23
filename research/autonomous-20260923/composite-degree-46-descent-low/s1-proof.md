# The d=8, g=4, G=16, s=1 cell is already excluded

23 September 2026. AUTHOR-PROOF of an actual-source application of existing
reviewed results; no new universal theorem or novelty claim.
Base: 471bded6192a30024ac9cfe607c4f0661b59c6d2.

## Claim and carrier

Let P,Q belong to the original plane polynomial ring C[f,u], with
J_(f,u)(P,Q)=k in C*. Put B=Q-E(P), E in C[t]. Suppose

    deg_u P=8, deg_u B=4, deg P=32, deg B=16,             (1)

where ordinary degrees are in these SAME global polynomial coordinates.
Then (P,Q) is an automorphism and has all four polynomial inverse identities.
In particular no noninvertible source in the exact bb2 chart can realize
Theorem T's residual d=8,g=4,G=16,s=n/g=1.

The chart is needed only to produce the numerical inputs (1). By the reviewed
Theorem T, d=8,g=4 gives r=2, n=sg=4 and the degree ratio gives
(deg P,deg B)=(rG,sG)=(32,16). B is an actual polynomial output on the same
source, even if the original Q had arbitrarily large degree.

## Shortest proof: exact reuse of a reviewed consumer

The fixed-output lemma in
research/connector-20260923/row8c-pole-degree-transfer/proof.md, section 2,
is explicitly independently passed in review-luna/review.md under
"Fixed-output degree threshold": every plane Keller pair with either
output of ordinary total degree <32 is invertible, with no bound on the
mate degree. Apply it to (B,-P), since deg B=16<32 and its Jacobian is k.

The target shear (X,Y)->(X,Y-E(X)) has polynomial inverse
(X,Z)->(X,Z+E(X)). Thus C[P,Q]=C[P,B], and the invertibility of (P,B)
is exactly that of (P,Q). If I is a two-sided polynomial inverse of (P,B),
then I composed with (X,Y)->(X,Y-E(X)) is a two-sided inverse of (P,Q).
This gives all four identities. No approximate root, extra source chart,
new literature premise, or bound on the sheared E1 pole is needed.

## Requested u-degree shear test, independently exposing the bookkeeping

This supplies a second proof from reviewed Lemma S and H16, not an
independent review. Suppose for contradiction that (P,B) is noninvertible.
Write A=lc_u(P), b=lc_u(B). The u^11 Jacobian coefficient gives

    4A'b-8Ab'=0, hence A=c b^2 with c in C*.

Therefore R=P-cB^2 is a LEGAL polynomial target shear, preserving the
literal target ring C[P,B]=C[R,B] and constant nonzero Jacobian. It obeys

    m=deg_u R<8, deg R<=max(32,2*16)=32.                 (2)

The conclusion deg R<=2+4m is NOT asserted: the old E1 pole bound for P
need not survive this target shear. A zero R gives zero Jacobian. A
nonzero R of u-degree zero is R(f); then J_(f,u)(B,R)=-B_u R'(f),
which cannot be a nonzero constant since deg_u B_u=3. Thus 1<=m<=7.

If m=4, the same top-coefficient equation gives lc_u R=c' lc_u B with
c' constant, and replacing R by R-c'B gives a polynomial mate of u-degree
1<=m'<4. This second target shear again preserves the literal ring.
If m!=4 no further change is required. We now have a polynomial mate C
for B with j=deg_u C in {1,2,3,5,6,7}; in particular 4 does not divide j.
Its u-degree is already minimal under addition of polynomials in B:
positive powers have degree a positive multiple of four and cannot cancel
its highest term. Constant additions do not affect that term.

The reviewed Lemma S used in Theorem T now applies to this hypothetical
noninvertible pair (B,C) with d=4 and n=j. It yields

    deg C/deg B=j/4, hence deg C=4j.

The reviewed H16 bound for every noninvertible plane Keller pair would
require

    16 <= gcd(deg B,deg C)=gcd(16,4j)=4 gcd(4,j)<=8,

a contradiction. This proves the assertion while showing why legal descent
in this DIVIDING (8,4) case differs from the previously obstructed
nondividing (4,6) case. In odd j cases C_cop already closes the pair; the
even j=2,6 cases are closed by the retained total-degree information and
H16. No illicit reapplication of the original chart inequality occurs.

## Tame positive control

Set w=u+f^4, B=w^4+f and P=B^2+w, with E=0. This is a genuine
Keller automorphism with J_(f,u)(P,B)=-1 and EXACTLY the degrees (1).
The first legal shear gives P-B^2=w, of u-degree one and total degree four.
For target coordinates (X,Y), its inverse is explicitly

    w=X-Y^2, f=Y-w^4, u=w-f^4.

These formulas give both compositions identically. The transformed pair
(B,w) has total-degree gcd gcd(16,4)=4, which is entirely consistent:
H16 applies only under the counterexample assumption. The control therefore
must be accepted as invertible, not rejected as impossible Keller data.
It does not claim to realize the marked nonproper row-8c geometry.
Direct exact symbolic differentiation, total/u-degree extraction, and both
inverse compositions were checked; the proof above does not rely on this
calibration computation.

## Scope, dependencies, and checkpoint

C_cop and Theorem T: research/coord-20260922/bb7-c3-faber-prime-degree/
proof.md and review-luna/review.md. The latter explicitly passes T at the
exact chart scope, including Lemma S and H16 dependency. Fixed-output
threshold: research/connector-20260923/row8c-pole-degree-transfer/
proof.md and review-luna/review.md. H16 is repository QUOTED-CHECKED as
HEIT90-T223; no new literature import is used.

This is an already available consumer applied to a newly isolated numerical
subcell. No new computation is necessary: the proof is exact degree descent,
not a finite search. No genuine Keller countercontrol to the implication can
exist because the conclusion is invertibility; automorphisms are consistent
positive examples, not refutations. The d=8,g=4,G=16 classification still
requires treatment of odd s>=3 after this s=1 checkpoint; no such treatment
is attempted here. The separate G=17 prune is not an input. Chart
universality, general row 8c and unrestricted JC2 remain open.

The dimension-two input is the reviewed plane H16 threshold (or Lemma S
plus H16). The three-dimensional map in docs/control-normalization.md is
outside these hypotheses; its noninvertibility is unaffected.
