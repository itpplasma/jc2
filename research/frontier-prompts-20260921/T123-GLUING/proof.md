# An actual-cap obstruction for the entire six-cap (3,7) family

21 September 2026. Astra AUTHOR-PROOF, independent review PENDING.
Dependency snapshots start at 41532917e118acf92b36458a76da0586e16f6b2e;
T123 inputs were checked unchanged through de646b58cb9eb8169fb73809d2ef7e67a30221fb.
The universal node C_20260921_T123_GLUING_RESIDUAL remains OPEN.

## Theorem S37: exact statement and source passport

For every integer h>=1, the following actual finite-source data cannot
exist simultaneously. All six primes and all listed indices are actual,
not labels assigned to a finite action or to a chosen sphere filling.

1. A polynomial Keller source F=(P,Q):X=A^2->A^2 of field degree
   mu=21h+84, with COMPLETE reduced nonproper divisor D irreducible and
   normalized by a birational polynomial parameterization (p(t),q(t))
   of degrees (3,7). These degrees are not deg(P),deg(Q), nor mu.
   Write pi:Y->A^2 for its finite normalization, containing X openly.
2. The missing set Y\X consists of precisely six disjoint primes
   M_1,...,M_6, with no isolated omitted points. Each normalization maps
   isomorphically to the normalization A^1 of D. Their generic normal
   indices are 9,9,9,9,9,10h-1. Generic retained degree is d=11h+40.
   At each finite missing point there is only one missing analytic branch;
   pi is etale away from these primes. Original sheet labels are retained.
3. Each pair (Y,M_i) is smooth with a smooth missing axis at finite points,
   except that for h>1 there is exactly one exceptional point on M_6.
   There the ACTUAL analytic pair is a cyclic quotient
   (C^2,{s=0})/1/h(1,beta), gcd(beta,h)=1. For h=1 all six pairs are smooth.

The same contradiction holds for a normal finite source with these data
and an etale retained open X of Euler characteristic one; its polynomial
presentation is not otherwise needed. This is not a construction of X.

**Relation to the live control.** Put h=k+1 in
T123/retention-separation/02. Its exterior cover has exactly these mu,d,e_i.
Its five empty finite tails and one tail [h] suggest precisely the local
pair class in (3), IF these are the actual resolved finite-source tails
and their uniformizing branch is the missing axis. The theorem excludes
that actual-cap realization, for every k, not the exterior cover itself.
The stronger claim that arbitrary alternative source caps realizing the
same exterior necessarily have (3) is NOT asserted here. Neither the
chosen sphere filling nor its determinant supplies (3).

## 1. Exact local degree input; nonprimitive retained branches allowed

Theorem L in `local-degree.md`, with its complete proof, gives for a
smooth critical axis of index e, mapping to a one-pair branch (a,b) with
normalized degree f,

    local surface degree N=e f^2 ab/(f(a+b)-1).

For f=1 the retained defect is r=e(a-1)(b-1)/(a+b-1). Composing an actual
cyclic quotient uniformization of order h with pi instead gives f=h and
surface degree h*n(pi), so

    n(pi)=e h ab/(h(a+b)-1),    r=n(pi)-e.               (1)

The complete topological adapter in `topological-transfer.md` extends
these NUMERICAL formulas to every analytic branch with one Puiseux pair.
It does not require analytic monomiality or full retained bijectivity.
A smooth target branch gives a cyclic normal extension of (C^2,D), hence
smooth source and zero defect; in particular the exceptional h>1 point
cannot lie over a smooth target branch. At a multibranch target point,
other target branches are unramified on this local orbit: the sole
missing branch chooses the only possible discriminant branch. Thus the
same one-branch formulas apply without ignoring tangencies or other
retained branches passing through that point.

These formulas pass the fixed-cusp family e=4k, N=6k, r=2k. They also
pass the new quotient control e=9,h=2,n=12,r=3 in `local-degree.md`, whose
retained open is C* x C, not A^2. In particular no fixed-Milnor defect
bound and no assertion that quotient caps never exist is used.

## 2. Derive the original-source Euler ledger

Let p range over the finite singular points of D, and let b_p be the
number of analytic branches at p. The normalization is A^1, so

    chi(D_reg)=1-sum_p b_p,
    chi(A^2\D)=sum_p(b_p-1).

Let n_p=#(F^{-1}(p) in X). Additivity of Euler characteristic and the
actual degree-mu cover away from D give

    chi(X)=mu sum_p(b_p-1)+d(1-sum_p b_p)+sum_p n_p.

On a local monodromy orbit over a missing point y, let n_y be its size.
Only one branch test omits sheets. All other b_p-1 branch tests retain
that entire orbit; the selected branch retains r_y=n_y-e_i sheets,
since its missing normalized degree is one. A retained point in X has a
singleton orbit retained by every branch test, because F is etale.
Summing these actual, simultaneously marked branch tests gives

    b_p d-(b_p-1)mu-n_p=sum_{y missing over p} r_y.

The source Euler equation is therefore exactly

    sum_y r_y=d-chi(X)=d-1=11h+39.                      (2)

No quotient action, reconstructed source, or missing-cap relation has
been substituted into this calculation. Smooth target points contribute
zero by the local cyclic-extension assertion above. Branch separation
is essential here; an abstract numerical ledger without these actual
orbits does not prove (2).

## 3. Exhaust the possible intrinsic branch types, not cover degrees

The projective closure of D has degree 7 and arithmetic genus 15. At
infinity use coordinates p/q,1/q. Their orders are 4 and 7, with gcd one;
there is one branch with Puiseux pair (4,7), hence delta=9. The
normalization is rational. Consequently the sum of ALL finite delta
invariants, including intersections of distinct branches, is 6.

At a finite normalization parameter the order of p(t)-p(t_0) is at most
3. Thus an intrinsic singular branch has multiplicity 2 or 3. Both are
prime; its first characteristic exponent coprime to that multiplicity
ends the Puiseux sequence. It has exactly one pair (a,b), with
(a-1)(b-1)/2<=6. Exhaustively the possibilities are

    (2,3),(2,5),(2,7),(2,9),(2,11),(2,13),
    (3,4),(3,5),(3,7).                                  (3)

This finite list follows from the multiplicity and delta proofs, not a
cutoff on mu or h. It includes analytic moduli of a fixed topological
type. Arbitrary intersections between branches remain within the same
total delta budget and are not assumed ordinary.

Every such branch is seen once by each of the five smooth missing primes,
since each normalized map M_i->Dtilde is degree one. At that missing
point its local surface degree must be the integer 9ab/(a+b-1).
Checking the nine exact fractions in (3) leaves precisely

    (2,5), (3,4), (3,7),                                (4)

with respective local degrees 15,18,21 and defects 6,9,12.

## 4. h=1: a divisibility contradiction

All six missing primes have index 9 and smooth pairs. For every target
intrinsic branch their defects are equal, by the same local formula;
all smooth branches have defect zero, irrespective of their mutual
contacts. If R is the sum for one prime, total defect is 6R.
But (2) requires 50. This is impossible modulo 6. This argument includes
the case of no intrinsic singular branches and does not use a genus or
contact genericity assumption beyond section 3.

## 5. h>1: eliminate all nonresonant positions of the quotient point

The exceptional quotient point on M_6 must lie over an intrinsically
singular branch, and (4) is exhaustive. Write e=10h-1.
For type (2,5), (1) requires

    n=10h(10h-1)/(7h-1) to be an integer.

Because gcd(h,7h-1)=1, this implies 7h-1 divides 10(10h-1).
Multiplying by 7 and subtracting 100(7h-1) shows 7h-1 divides 30.
For h>=2 the denominator is >=13. The only positive divisors of 30 in
that range are 15 and 30; neither is -1 modulo 7. Thus impossible.

For type (3,4) the identical calculation gives 7h-1 divides 36.
The only positive divisors >=13 are 18 and 36, again neither -1 modulo 7.
This rules out every h>=2 for this type as well. There is no extrapolation
from a bounded search in either argument.

## 6. The resonant case has the constant discrepancy 22

The exceptional point must therefore lie over a branch of type (3,7).
Its delta invariant is already 6. It exhausts the whole finite budget:
there are no other finite singular branches or finite branch intersections.
The five smooth primes each contribute 12. The long prime contributes

    n=21h,   r=21h-(10h-1)=11h+1.

Thus the actual total defect is 11h+61, whereas (2) requires 11h+39.
The difference is exactly 22, for every h>1. This proves S37. QED.

## 7. Reusable nonresonant tail-index bound

Here is a broader consumer of (1), not a replacement name for the open
universal theorem. Suppose an ACTUAL cap satisfies the canonical equation

    e A=h L-1,  A>=1,

where L is the sum of coprime infinity degrees, and its actual exceptional
pair has order h and lies over a one-pair branch (a,b). Put L0=a+b.
Integrality in (1) implies hL0-1 divides eab. Multiply by A L0 and use
L0(hL-1)-L(hL0-1)=L-L0. Since gcd(L0,hL0-1)=1, it follows that

    hL0-1 divides ab(L-L0).                             (5)

Hence either L=L0, or

    h <= (ab |L-L0|+1)/L0.

In the resonant case n=h ab/A, and gcd(A,h)=1 forces A|ab.
This is an actual-index resonance dichotomy, not a Milnor bound on
arbitrary retained defects. The canonical equation is a separate author
source premise in T123/actual-gluing/04--05. S37 itself did not need to
assume or re-prove that equation: its e and h were specified and (5) was
consumed explicitly in sections 5--6.

## Scope, source-end interface and remaining theorem

The standing source tests are T1: pi_1(X)=1; T2: H_2(X)=0 with the exact
Euler ledger; T3: the actual source end is simply connected (for X=A^2,
the standard boundary is S^3). S37 uses the actual normalization and
T2, plus the stated local actual-cap class. It neither descends T1 to
an abstract quotient nor invokes the unreviewed reverse Ramanujam/Fujita
reconstruction. It needs no guessed longitude, zero framing, persistent
incompressibility, or reembedding of a Seifert piece.

The first remaining universal implication is source forcing: every
surviving actual source must be put in an excluded local/cap class, or
its other cap class must be excluded independently. The chosen [h] tails
in the exterior control are not proof of this forcing. Noncoprime or
multi-piece infinity, arbitrary reducible complete divisors, more general
missing germ pairs, higher Puiseux sequences, and unramified missing
primes are not covered. The degree-210 abstract quotient remains a valid
control of abstract C4 plus numerical Euler, not of S37's actual premises.

All results here are author evidence pending independent review of the
local-action proof, completion adapter, source pair hypotheses and Euler
composition. In particular no red parent becomes green. No four inverse
identities from docs/target.md have been proved for unrestricted sources.


# Part II. Actual endpoint quotient forcing and elimination of semilinear escape

21 September 2026. AUTHOR-PROOF, independent review PENDING. This part was
written after \`source-interface.md\` closed the six-cap (3,7) chosen-cap gap.
It does not repeat that proof. Its inputs are the SAME original finite
normalization and the actual minimal cap/collar/canonical packets. The new
conclusions are:

* the determinant of every actual finite tail is the local cyclic quotient
  order on the finite normalization, hence every actual missing cone order
  satisfies \`a_cap <= p+q-1\`;
* the strict-threshold one-cap family of \`actual-gluing/09\` is impossible,
  so every finite point obeys the stronger branch bound
  \`b_z(p+q) < pq\`;
* the (3,7) exterior survivor family is excluded as an actual source by
  combining the endpoint forcing with S37/C37; and
* for every fixed coprime pair \`(3,q)\`, the aggregate semilinear tail
  parameter \`K\` of \`actual-gluing/08\` is uniformly bounded on actual
  sources. Thus the \`p=3\` branch has no unbounded tail escape.

The unrestricted T123 parent and JC2 remain OPEN.

## 8. Endpoint quotient adapter: the actual tail determinant is local order

Keep the complete irreducible coprime actual-source category of
\`actual-gluing/02,04,05,07\`. Let \`M\` be one missing boundary prime, let
\`e>=1\` be its generic normal ramification index, and let

    M -- E_1 -- ... -- E_s

be its relatively minimal finite type-4 tail. Put \`alpha=1\` if \`s=0\`;
otherwise let \`alpha\` be the positive determinant of the negative
intersection matrix of \`E_1,...,E_s\`, exactly as in \`actual-gluing/02\`.
Let \`a_cap\` be the actual missing filling order, so the marked canonical
corner identity is

    e*a_cap = alpha*L - 1,       L=p+q.                  (6)

The finite normalization used here is the same \`X\` as in
\`docs/ramification-controls-normalization-singularities.md\`. Its Theorem
QS was proved for an arbitrary original plane Keller map using the actual
endpoint chain. At a singular point of a boundary component it gives an
analytic cyclic quotient pair

    (X,M,z) = (C^2,{u=0})/1/n(1,q0),
    1<n<e, gcd(n,e)=1, q0=-e mod n,                     (7)

and each boundary component has at most one such point.

The chain contracted to \`z\` in that theorem is precisely the constant
finite tail \`E_1,...,E_s\`: \`actual-gluing/02\` and the QS endpoint theorem
both factor the same resolved plane source through the same finite
normalization, and both contract exactly the constant curves on the far
side of the same type-3 prime. The order of the cyclic link group is the
absolute determinant of this chain. Hence

    n = alpha.                                           (8)

For an empty tail there is no exceptional fibre and the proper birational
map is an isomorphism at the corresponding point; this is the \`alpha=1\`
case. For a nonempty minimal tail every \`b_i>=2\`, so \`alpha>1\`, and
(7)-(8) give

    alpha < e.                                           (9)

This is not an abstract Hirzebruch-Jung replacement filling. It is the
local group of the ACTUAL contracted source tail. Borisov's primary
Theorem 3.4 independently records that the corresponding finite points
on type-3 curves are cyclic quotient singularities; the stricter
\`n<e\` statement is the repository QS coefficient argument.

There is a useful marking cross-check. If
\`alpha/beta=[b_1,...,b_s]^-\`, packet 04 gives
\`beta*e+1=0 mod alpha\`. Combining this with \`q0=-e mod alpha\` yields

    q0*beta = 1 mod alpha.                               (10)

Thus the quotient character and the plumbing continuant are inverse in
the marked convention. A sign-reversed longitude would fail this test.

### Corollary 8.1: every actual cap order is at most \`L-1\`

If \`alpha=1\`, (6) gives \`e*a_cap=L-1\`, hence \`a_cap<=L-1\`.
If \`alpha>1\`, (9) and (6) give

    alpha < (alpha*L-1)/a_cap,

so \`alpha*a_cap < alpha*L-1\`, and therefore the integer \`a_cap\` satisfies

    a_cap <= L-1.                                       (11)

This removes, at actual-source scope, both six-case rows having one
nonregular cap and no regular cap: those rows require respectively
\`a_cap=L+1\` and \`a_cap=L+A\`.

### Corollary 8.2: the strict-threshold family of packet 09 is empty

Suppose a finite point has \`bL>pq\`. Packet 09 proves, under exactly the
same actual-source/cap hypotheses, that there is one nonregular cap and

    a_cap=L+A,
    e=(L*r-1)/A,
    alpha=((L+A)*r-1)/A,     r>=1, A>=1.                (12)

Equation (11) already contradicts \`a_cap=L+A\`. Independently,

    alpha-e=r>0,

whereas \`alpha>1\` and (9) require \`alpha<e\`. Thus the conclusion does
not depend on a marginal sign choice in one of the two calculations.

Consequently no finite point can satisfy \`bL>pq\`. Equality \`bL=pq\` is
also impossible because

    gcd(L,pq)=gcd(p+q,pq)=1

for coprime \`p,q\`, while \`L>1\`. Hence every finite point of an actual
source in this category obeys the strict source bound

    b_z*(p+q) < p*q.                                    (13)

Combining (13) with the forced-collision theorem of
\`global-balance/04\`, which supplies some finite point with \`b_z>=2\`,
gives the global necessary inequality

    2*(p+q) < p*q.                                      (14)

In particular the small pairs already isolated elsewhere (\`p=2\`,
\`(3,4)\`, \`(3,5)\`) cannot survive this actual-source package. This is a
consumer of the author-level cap and endpoint inputs, not an independent
promotion of those dependencies.

## 9. The exterior \`(3,7)\` survivor is now excluded as an actual source

The concurrent \`source-interface.md\` already proves C37 directly from the
actual one-curve tail resolution, without assuming a quotient
classification. The endpoint adapter gives a second source-to-S37 route
and is useful because it survives for arbitrary tail length.

For the family in \`retention-separation/02\`, put \`h=k+1\`. The actual
simultaneous filling calculation forces all six caps regular. Therefore
the five short caps have

    e=9, alpha=1,

and the long cap has

    e=10h-1, alpha=h.

By Section 8, the short finite pairs are smooth. For \`h>1\` the long tail
contracts to the actual cyclic quotient pair of order \`h\`; for \`h=1\` it
is smooth. Packet 05 supplies normalization degree one. These are exactly
the local pair hypotheses of S37, while the exterior packet supplies
\`mu=21h+84\` and \`d=11h+40\`. S37 therefore excludes every \`h>=1\`.

Thus the infinite \`(3,7)\` family remains a valid unbranched exterior
cover with a chosen topological S3 filling, but NONE of its cap records
can be the actual finite-source gluing of a polynomial Keller source
under the stated source producers. This is source realization failure,
not a claim that the exterior construction itself was wrong.

## 10. No unbounded semilinear tail escape for \`p=3\`

**Theorem P3-TERM.** Fix \`q>3\` with \`gcd(3,q)=1\`, and assume the complete
irreducible coprime actual-source hypotheses of packets 02--08. Then there
is a finite bound \`B(q)\` such that every actual source in the six cap
templates of packet 07 satisfies

    K=sum_j k_j <= B(q),                                 (15)

where \`e_j=e0_j+(q+3)k_j\` and
\`alpha_j=alpha0_j+a_cap,j*k_j\` are the exact semilinear parameters of
packet 08. No finite search is used to infer (15).

### 10.1 All finite intrinsic branches are one-pair and have finite budget

Put \`L=q+3\`. The projective curve has degree \`q\`. Its unique infinity
branch has pair \`(q-3,q)\` (smooth when \`q=4\`) and delta

    delta_infty=(q-4)(q-1)/2.

Subtracting this from the arithmetic genus \`(q-1)(q-2)/2\` gives

    sum_(finite points) delta = q-1.                    (16)

At a finite normalization parameter, an intrinsically singular branch
has multiplicity at most three because the first coordinate has degree
three. Its multiplicity is therefore 2 or 3. Since these are prime, the
first characteristic exponent coprime to the multiplicity terminates the
Puiseux gcd sequence, so every intrinsic finite branch has exactly one
Puiseux pair. Its possible numerical form is

    (2,b), b odd, 3<=b<=2q-1,
    (3,b), gcd(3,b)=1, 4<=b<=q,                         (17)

where the upper bounds follow from (16).

Moreover an intrinsic singular normalization parameter is a zero of the
quadratic polynomial \`P_D'(t)\`. Hence there are at most two such
parameters counted with the appropriate multiplicity: a multiplicity-2
branch consumes at least one zero and a multiplicity-3 branch at least
two.

### 10.2 Every nonresonant tail determinant is explicitly bounded

Take a cap with \`alpha>1\`. Section 8 puts its unique quotient point over
an intrinsically singular selected branch; a smooth selected image branch
would make the local normal extension smooth, as in QS Section 3.1.
For a one-pair branch \`(a,b)\` put \`L0=a+b\`. The resonance divisibility
already proved in Section 7 gives

    alpha*L0-1 divides a*b*(L-L0).                       (18)

If \`L0!=L\`, then

    alpha <= (a*b*abs(L-L0)+1)/L0 < 3q.                 (19)

The last inequality is uniform over (17). For \`a=2\`,
\`abs(L-L0)=abs(q+1-b)<=q-2\`, so the right side is less than \`2q\`.
For \`a=3\`, \`b<=q\` and
\`[3b(q-b)+1]/(b+3)<3q\`.

Thus only a RESONANT branch with \`a+b=L\` can support a sequence with
unbounded \`alpha\` (and hence unbounded \`k\`).

### 10.3 Odd \`q\`: resonance consumes the collision budget

For odd \`q\`, the pair \`(2,q+1)\` is not primitive, so the only resonant
type in (17) is

    (3,q).

Its intrinsic delta is \`q-1\`, equal to the whole finite budget (16).
But \`global-balance/04\` forces a finite normalization collision in every
nontrivial actual source. Any collision of distinct normalization
branches contributes positive additional delta. Therefore \`(3,q)\` cannot
occur in an actual source together with the forced collision. All tails
are nonresonant and (19) bounds every \`alpha\`, hence every \`k\`.

### 10.4 Even \`q\`: the only possible resonance also cannot escape

Now let \`q\` be even. The pair \`(3,q)\` is excluded exactly as above.
The only remaining resonant type is

    beta_0=(2,q+1),       delta(beta_0)=q/2.             (20)

Assume for contradiction that \`K\` is unbounded among actual sources at
this fixed \`q\`. There are only finitely many six-case cap templates and,
by (16)-(17), finitely many finite branch topological profiles and
assignments of the finitely many quotient points. Passing to a subsequence,
hold all of these discrete data fixed. Equation (19) bounds every
nonresonant cap parameter, so after another subsequence they are fixed.
Let \`K_*\` be the sum of the remaining resonant \`k_j\`; then
\`K_* -> infinity\`, and every growing cap has its unique quotient point
over the same branch \`beta_0\`.

The branch (20) consumes at least one zero of \`P_D'\`. There can be at most
one other intrinsically singular normalization parameter. If it exists,
it has multiplicity two; call its pair \`(2,b)\`, with \`b\` odd. (If the
first zero has multiplicity two in \`P_D'\`, no second intrinsic branch is
available.) Smooth branches, including branches participating only in a
normalization collision, have zero local missing defect.

For one unit increase of a resonant \`k_j\`, the canonical equations change

    alpha_j -> alpha_j+a_cap,j,
    e_j     -> e_j+L.                                   (21)

At the quotient branch \`(2,q+1)\`, formula (1) and
\`e_j a_cap,j=alpha_j L-1\` give local degree
\`2 alpha_j(q+1)/a_cap,j\`. Therefore its retained defect increases by

    2(q+1)-L = q-1                                      (22)

per unit of \`k_j\`, independently of the cap order.

If the second intrinsic branch \`(2,b)\` exists, this same missing prime is
smooth there because a boundary component has at most one quotient point.
The smooth local formula gives defect

    e_j*(b-1)/(b+1),

which increases by

    L*(b-1)/(b+1)                                       (23)

per unit of \`k_j\`. There are no other intrinsic branches.

On the other hand packet 08 gives

    d=d0+(3q-L)K=d0+(2q-3)K.                            (24)

The exact source Euler identity is \`sum Delta=d-1\`. All fixed cap
parameters contribute only constants along the chosen subsequence.
Therefore the coefficient of the unbounded \`K_*\` must agree. If no
second intrinsic branch exists, (22) would require \`q-1=2q-3\`, impossible
for \`q>3\`. If \`(2,b)\` exists, coefficient equality is

    q-1 + (q+3)(b-1)/(b+1) = 2q-3,

hence

    5b = 2q+1.                                          (25)

If (25) has no integer solution, we are done. If it does, put

    h0=(b+1)/2=(q+3)/5=L/5 > 1.                         (26)

At the smooth branch \`(2,b)\`, the local surface degree
\`2e_j b/(b+1)=e_j b/h0\` is an integer. Since \`gcd(b,h0)=1\`, this forces

    h0 divides e_j.                                     (27)

But (26) also gives \`h0|L\`. The canonical identity for the same cap says

    e_j*a_cap,j = alpha_j*L - 1.

The left side is divisible by \`h0\` by (27), while the right side is
congruent to \`-1 mod h0\`, a contradiction. Hence no unbounded resonant
subsequence exists.

Sections 10.2--10.4 prove P3-TERM. QED.

## 11. What this closes and what remains

The endpoint quotient adapter removes an entire live mechanism, not just
one numerical example:

1. the strict-threshold one-cap branch of packet 09 is EMPTY at actual
   source scope;
2. every actual finite point satisfies the strengthened branch bound
   \`b_z(p+q)<pq\`;
3. the known infinite \`(3,7)\` exterior/sphere-filling survivor family
   cannot be sourced; and
4. for every fixed coprime \`(3,q)\`, the aggregate unbounded parameter of
   packet 08 terminates.

This does NOT yet prove the universal T123 obstruction. For \`p=3\`, finitely
many bounded actual records may remain for each fixed \`q\`, and \`q\` itself
is not bounded here. For \`p>=4\`, finite branches can have several Puiseux
pairs, so the one-pair resonance theorem is not universal. Special
multi-piece infinity and reducible nongraph divisors are outside the
coprime irreducible packet. The first new open implication is therefore:
extend the endpoint local-degree/resonance calculation to arbitrary
iterated algebraic-knot branches, or obtain a different actual-source
invariant that bounds their tail determinant.

Review status is AUTHOR-PROOF. A fresh reviewer must check the identification
of packet 02's minimal tail determinant with the QS endpoint link order,
the use of the older QS theorem on the SAME finite normalization, the
p=3 finite-delta calculation, and the coefficient comparison in Section
10.4. No authoritative red parent is promoted by this note.
