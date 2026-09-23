# The remaining (4,10), I=1 levels j=11,15,17,19

23 September 2026. AUTHOR-PROOF; fresh independent review required.
Author: Astra Low. Frozen base and exact patch are in freeze.json.

## Theorem and source

No plane polynomial Keller map over C has a complete nonempty irreducible
nonproper divisor D with birational polynomial normalization of exact
coordinate degrees (4,10), intrinsic finite excess I=1, and literal first
odd infinity index j in {11,15,17,19}. There is no assumed normal-index
bound. A uniform signed-cap obstruction below supplies the new exclusions.

Keep R=C[P,Q] inside S=C[x,y], its actual finite normalizer Y, the original
plane X=Spec S, full retained and missing labels, and the same connector
frame. Lowercase p(t),q(t) parametrize D; they are not the Keller pair.
Birationality means C(p,q)=C(t). Intrinsic I sums mult(beta)-1 over all
finite analytic branches. The literal parameter is u=q^(-1/10), and j
is the first odd nonzero coefficient index in p=u^(-4)A(u).

The proof consumes the same actual-source entrance as the reviewed j=7
and j=13 exclusions. Its new scope is the four stated levels, including
negative signed B. It does not construct an abstract cover or change the
source. The reviewer should check the signed filling, the infinity delta,
and the exhaustive companion sheet accounting.

## Reviewed inputs

The complete source paths, byte hashes and Git blobs are in inputs.json.
The inputs and their exact uses are:

1. `R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md`, sections
   0--3, and its full Luna review: a finite multibranch point gives
   mu=2e, e>=2, smooth Y, one residue-one missing M=A1 of index e,
   and an isolated cusp (2,2e-1), distinct from that multibranch point.
2. The CAP-SI scope audit and Opus review supply the literal cable
   C_(2,a)(T(2,5)), a=20-j. The (4,10) application and repair R1 in
   `bb3-r6b-lemma-w-all-types/review-opus/review.md`, section 3,
   exclude e<=4 at every odd a in {1,3,...,19}.
3. Bridge B and its Luna review, sections 0--4, supply the signed
   primitive fibre, all retained fillings, and the actual source star.
   In particular its section 3 expressly covers B<0.
4. The a17/e5 proof and its extension with their Luna reviews supply
   the embedded homology and companion Euler calculations for T(2,5),
   and the ordinary one-boundary companion obstruction. The extension's
   G=1,2 argument is transported below with signed A explicitly retained;
   its positive a=17 cap coefficient is not imported at the new levels.
5. C410 and its independent review give cusp exponent <=11 for j>=5
   in the same literal q-root parameter on the same birational (4,10)
   curve. The reviewed node-free theorem excludes the alternative in
   which every finite point of the complete D is unibranch.

The j=7 and j=13 proofs and reviews are additional sign/regular-filling
and infinity-parameter controls. The new proof does not reopen them.

## Infinity branch and exhaustive index table

Scale A(0) to one. Its expansion has the form
A(u)=E(u^2)+c u^j+O(u^(j+1)), with E(0)=1 and c!=0. In the projective
chart at the unique normalized point at infinity,

    X=p/q=u^6 A(u), Y=1/q=u^10.

Set s=u A(u)^(1/6), so X=s^6. Before order j+1 the parameter change is
odd; its first even coefficient is c/6 at order j+1. Its inverse has
first even coefficient -c/6 there. Consequently Y(s) has first odd
coefficient -10c/6 at exponent 10+j, nonzero. Even terms preceding it
preserve the gcd 2. The characteristic exponents are (6,10,10+j),
with gcd chain 6,2,1 and semigroup generators (6,10,30+j).

The plane-branch conductor formula, used with the same hypotheses and
checked primary source in the reviewed a17 extension, gives

    2 delta_infinity = (6-2)10 + (2-1)(10+j) + 1-6 = 45+j.

Equivalently the semigroup conductor is 2*10+(30+j)-6+1=45+j.
Degree ten and rational normalization give total delta 36, so the finite
sum is (27-j)/2. The actual cusp contributes e-1, and the distinct
multibranch point contributes at least one. Thus e<=(27-j)/2.
C410 independently gives 2e-1<=11, hence e<=6. Combining them yields:

| j | a | semigroup | delta infinity | finite delta | e ceiling | e>=5 remaining |
|---|---|---|---:|---:|---:|---|
| 11 | 9 | <6,10,41> | 28 | 8 | 6 | 5,6 |
| 15 | 5 | <6,10,45> | 30 | 6 | 6 | 5,6 |
| 17 | 3 | <6,10,47> | 31 | 5 | 5 | 5 |
| 19 | 1 | <6,10,49> | 32 | 4 | 4 | none |

In particular j=19 closes through the existing e<=4 exclusion after
this geometric cutoff. The argument assumes no existence of polynomial
curves realizing every row; it proves necessary conditions whenever a
curve of the stated type occurs.

## Signed cap and the complete companion system

From CAP-SI and the primary marked-cap equation of Bridge B,

    c_inf=2(2-1)(5-1)+(a-1)=8+(19-j)=27-j,
    B=2a-c_inf=2(20-j)-[8+(19-j)]=13-j.

Put G=gcd(e,B)>0, N=e/G and A_cap=B/G. The actual primitive lifted fibre
is h_*=A_cap m_M-N lambda. Its intersection distance from the missing
filling meridian lambda is |A_cap|. Thus |A_cap|=1 is regular;
|A_cap|>1 creates one cone of order |A_cap|. Its sign affects the Seifert
coefficient, and is preserved in h_*; it does not change the cone order
or the common-prime homology obstruction. Every B here is nonzero.
No cone of negative order or zero-order cone is introduced.

Let C_* be the distinguished cable component, k its retained boundary
count and t>=1 its outer boundary count. All its retained boundaries have
degree N; after restoring them the base has genus b and v order-two cones.
Bridge B's covering Euler equation is

    0<=k<=G, D_*=N(G+k), 4b+2(t-1)+v=G-k.             (1)

After the missing filling this piece embeds in the actual source S3.
A compact connected submanifold of S3 with t torus boundaries has H1=Z^t.
Its Seifert homology presentation therefore forces b=0 and v<=1, and
forces v=0 if |A_cap| is even and at least two. Indeed two cone orders
sharing a prime give additional mod-prime homology; their signed
relatively prime Seifert coefficients do not avoid that torsion.

Keep all lifted companion tori. The actual incidence graph is a tree;
all cable vertices other than C_* become solid-torus retained leaves.
Each raw companion has exactly one edge to C_*. Restoring its attached
leaves gives a one-boundary Seifert submanifold Q_i in the same S3.
For its distinguished edge degree L_i, fibre degree n_i, base edge degree
q_i=L_i/n_i, and number r_i of retained leaves, the complete equations are

    D_i=n_i(q_i+r_i), sum L_i=N(G+k), sum D_i=2e.       (2)

There are exactly t terms in each sum. Each retained leaf has degree n_i
and fills regularly: its meridian m0 is trivial, while h0=10m0+ell0
is its transitive longitude. Thus every retained sheet outside C_* is
included in sum n_i r_i=2e-N(G+k).

Embedded homology allows genus zero for Q_i and at most one cone each of
orders 2 and 5. With indicators a2,a5 in {0,1}, its Euler equation is

    1-a2/2-4a5/5=-3(q_i+r_i)/10+r_i,
    7r_i=3q_i+E_i, E_i=10-5a2-8a5 in {10,5,2,-3}.     (3)

This supplies two reviewed companion consequences. First D_i<=5L_i/3:
for q>=6, r/q=3/7+E/(7q)<=2/3; at 1<=q<=5 the only records are
(q,r,E)=(1,0,-3),(3,2,5),(4,2,2). Second an ordinary one-boundary
companion, with r=0, must have gcd(D,10)=1. Negative Euler characteristic
forces its base degree one; its fibre is a full D-cycle, and the torus-knot
relations x^2=y^5=h0 require square and fifth roots of that cycle.
Commutation with a full cycle reduces these to 2s=1 and 5t=1 modulo D.
In particular an even D is impossible.

For an explicit check on the literal outer markings, on every target
splice torus put

    hC=(20-j)m0+2ell0, d=((21-j)/2)m0+ell0,
    det(d,hC)=1, m0=2d-hC,
    h0=10m0+ell0=j d+((1-j)/2)hC.                     (4)

Thus the h0 coordinates are (11,-5),(15,-7),(17,-8),(19,-9).
Every actual outer orbit is a quotient of Z^2 in basis (d,hC) by
<(ell,beta),(0,N)>, with 0<=beta<N and L=N ell. With g0=gcd(ell,j),
translation by h0 has order

    n=(ell/g0)N / gcd(N, ((1-j)/2)(ell/g0)-(j/g0)beta). (5)

These markings follow directly from the same signed cap and splice;
no independent longitude choice is made. The contradiction below holds
for the larger class of records satisfying (1)--(3), before imposing (5).
Consequently it retains all actual boundary lattices and all their sheets.

## Uniform small-G obstruction

In the exact source system above, every nonzero even B with
G=gcd(e,B) in {1,2} is impossible. This statement does not impose an
index cutoff. It is the signed extension of the reviewed positive-B
G=1,2 argument.

If G=1, then A_cap=B is even and nonzero, so v=0. With b=0, equation
(1) forces k=1,t=1. All 2e sheets lie in C_*, so (2) forces its sole
companion to have r=0 and D=2e. This violates the ordinary-cover rule.

If G=2, retain v<=1 even if |A_cap|=1. Equations (1) and b=0 leave
only the following three records (the even |A_cap| case may remove the
middle record, which is harmless):

* k=2,t=1,v=0. Again D_*=2e and the sole ordinary companion has even D.
* k=1,t=1,v=1. Write e=2N. The sole companion has L=3N,D=4N;
  hence q=3r with r=N/n a positive integer. Equation (3) forces
  E=7r-3q=-2r, which is absent from {10,5,2,-3}.
* k=0,t=2,v=0. The full edge degree is 2N and (3)'s uniform bound gives
  sum D_i<=5(2N)/3<4N=2e, contradicting (2).

This exhausts G=1,2 without a positivity premise for B or a false cone
when |A_cap|=1. At the five remaining indices of the table, the values are

| (j,e) | B | G | N | signed A_cap |
|---|---:|---:|---:|---:|
| (11,5) | 2 | 1 | 5 | 2 |
| (11,6) | 2 | 2 | 3 | 1 |
| (15,5) | -2 | 1 | 5 | -2 |
| (15,6) | -2 | 2 | 3 | -1 |
| (17,5) | -4 | 1 | 5 | -4 |

Every row meets the uniform obstruction.

## Composition and boundary of the theorem

For a finite multibranch point, the reviewed source entrance supplies the
same source and isolated cusp used in the infinity/C410 cutoff. The table
exhausts e>=5, and the reviewed all-level low-index theorem removes e<=4.
If no finite multibranch point exists, the reviewed node-free theorem
applies directly. These two cases prove the theorem for all four j levels.

The dimension-two inputs are the rational plane-curve delta and cusp
bounds and the actual S3 source decomposition with integral homology.
The three-dimensional control in docs/control-normalization.md has a
five-dimensional source boundary and no such plane-curve carrier; this
argument gives no inversion statement for it.

The local companion record q=3,r=2,(a2,a5)=(1,0) satisfies (3), so the
proof does not falsely exclude all companion covers with retained leaves.
Its contradiction uses the complete source totals. The B=0 level j=13
is outside the small-G lemma and has its separate reviewed fibre-filling
proof. Levels j=7,9 have surviving larger-G indices for that lemma alone.
Neither a necessary integer record nor a compatible marked cover is a
Keller counterexample. This proof claims no I>=2, reducible support, other
degree types, or unrestricted JC2 conclusion.

The executable check uses direct numerical-semigroup gaps and rational
orbifold Euler characteristics, plus direct finite torus translations.
It corroborates the finite arithmetic without substituting for the source
entrance, topology, or universal small-G proof. The next action is a fresh
independent review of this frozen packet; the author has not self-reviewed.
