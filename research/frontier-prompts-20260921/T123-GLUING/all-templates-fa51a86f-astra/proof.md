# All marked (3,7) cap templates: an exact local-to-global consumer

21 September 2026. Complementary session `all-templates-fa51a86f-astra`.

**Status: AUTHOR-PROOF of the explicit contract theorem below; CONDITIONAL
actual-source application; fresh independent review PENDING. NOT PUSHED.**
This is not a proof of universal T123 or JC2. In particular it proves none
of the four terminal inverse identities in `docs/target.md`.

## 0. Ownership, purpose, and the precise advance

The live root T123-GLUING owner owns the smooth/cyclic-quotient local degree
producer. We consume, not re-prove, its `local-degree.md`, Git blob
`ba862fad98d080649780ed94d5c4e648a4ac1df8`, read at main
`04ba2bb11782e916c9bb4a82451fcfc62c5bf6e0`. Its status is AUTHOR, not reviewed.
The root checkpoint originally assigned its first application to the
six-cap exterior family. Fable's separate live assignment concerns the
single-cap below-threshold family. Neither file set is modified here.

Final synchronization at `00e848b30688a357d9b7dc7758d4d3193a971751`
found and read the root owner's `proof.md` (blob
`95e944e65d3bc238699dffdee5970ad78b2e06a7`) and
`topological-transfer.md` (blob `1051d150f8467e77a11e2b42643b8423219e80a8`).
The former proves the six-cap consumer and also the divisibility lemma
recalled in section 4 below. That lemma is shared input, not claimed as
this suffix's distinct result. The distinct result is the ALL-template
signed-gluing consumer. The latter root file is author-level; the present
proof retains its literal analytic-normal-form contract and does not need
to import the new topological completion argument.

The new consumer rules out **every** marked (3,7) cap record satisfying the
contracts in section 1: arbitrary map degree, cap count, finite-tail
weights, retained normalization degrees, and all finite branch incidences.
It is not a bounded passport enumeration. Its last case is excluded by the
SIGNED simultaneous filling determinant, not by an unjustified assertion
that an integral local degree produces a finite local map.

Write `mu` for the finite surface-map degree. Write `(p,q)=(3,7)` only for
the degrees of a primitive polynomial normalization of the COMPLETE reduced
irreducible nonproper divisor. These are different degrees.

Theorem A is a contradiction of explicit numerical/local/topological
contracts, proved completely below. Corollary B applies it to actual sources
only when the indicated source-to-contract producers have been supplied.
The theorem must not be promoted to an unconditional source theorem by
silently dropping that last requirement.

## 1. Exact contract

All integers below are genuine ordinary integers, not formal rational
ramification indices. An admissible record consists of the following data.

### C1. Missing components, retained sheets, and local points

There are `c>=1` missing primes M_j, with generic ramification indices
`e_j>=1` and normalized residue degree ONE over the normalized target
curve. Set

    M = sum_j e_j,       d = mu-M >= 1,       mu > 1.

At least one `e_j>1`. A missing prime has one point over each point of the
target normalization. Distinct finite local missing branches do not merge
into one surface germ. Over a singular target point, a given missing germ
owns just one of its analytic branches; all other target branches are
unramified on its local sheet orbit.

Every missing prime has an empty finite tail (`alpha_j=1`), or a single
nonempty minimal linear tail of determinant `alpha_j>=2`. There is then
exactly one finite cyclic-quotient point of order `alpha_j` on that prime;
all its other finite surface germs are smooth. At the quotient point the
analytic pair has a smooth-axis cyclic uniformization. In particular the
local surface order H is alpha_j at that point and 1 elsewhere.

This is an ACTUAL pair assertion, not the assignment of an arbitrary
Seifert cone to a putative cap. It is part of the source contract.

### C2. Exact local-degree input LD

Each intrinsic singular target branch B under consideration is analytically
of type `(a,b)`, namely normalization `z -> (z^a,z^b)`, with coprime
`2<=a<b`. At its point on M_j the finite local degree and defect satisfy

    n_{jB} = e_j H a b / (H(a+b)-1) in Z_{>0},
    r_{jB} = n_{jB}-e_j >= 0.                           (LD)

The input is section Q of the root owner's frozen `local-degree.md`, with
its hypotheses on the actual quotient pair, unique critical branch,
finite map, and residue degree one. No retained component is assumed to
have normalized degree one. Smooth owned target branches give H=1 and
r=0. A target branch with e_j=1 must be smooth.

The last assertion also has an elementary verification: on a smooth-axis
cyclic uniformization, the composite map has no divisorial Jacobian zero
when e_j=1. A nonzero holomorphic function on the smooth surface cannot
have an isolated zero, so that Jacobian is a unit. The inverse-function
theorem makes the composite degree one. Thus H=1 and the image of the
missing axis is smooth. This uses the actual finite germ, not just LD.

### C3. Finite collision, branch budget, and source Euler

The normalized target curve has at least one finite collision of distinct
normalization points. All its intrinsic singular branches, counted
separately even when they meet at the same target point, have total
intrinsic delta at most 5. Their possibilities are

    A2=(2,3), A4=(2,5), A6=(2,7), E6=(3,4),
    A8=(2,9), E8=(3,5), A10=(2,11),

with delta respectively `1,2,3,3,4,4,5`. The exact source ledger is

    Delta = sum_B sum_j r_{jB},
    mu = 1+M+Delta.                                    (E)

Smooth owned branches contribute zero, irrespective of their contact
with other branches. Actual collision capacity supplies

    mu >= 2M.                                         (K)

Section 3 explains the finite budget and its exhaustion. The point of
(E) is that one counts the ACTUAL local germs, not an abstract quotient
Euler ledger.

### C4. Marked cap identity and the actual exterior

The actual connected whole exterior is a degree-mu, fibre-degree-one
cover of the positive (3,7) torus-knot exterior. Write m for its target
positive normal meridian and h for its oriented regular fibre. Fix

    x^3=h^{-1},   y^7=h^2,   m=(xy)^{-1},   [h]=21[m].

For a missing torus the transported primitive meridian m_j lifts
`m^{e_j}` and the ACTUAL complementary cap has primitive meridian

    lambda_j = a_j m_j - alpha_j h,
    a_j>=1, gcd(a_j,alpha_j)=1,
    e_j a_j = 10 alpha_j - 1.                          (C)

A retained boundary component is an actual retained sheet and is filled
along m_j. There are d such components. No Fox replacement cap is used.

Let A and B be the numbers of inherited cone points of orders 3 and 7.
The only possible inherited orders are 3 and 7, because 3 and 7 are prime
and the fibre degree is one. The completed actual boundary is S^3. Thus
the covered base is planar, at most two genuine cones survive, and two
surviving orders are coprime. These cones include newly filled cones of
orders `a_j>1`.

### C5. Simultaneous filling, with its sign retained

In the marking of C4 the actual completed boundary has

    |H_1(Z;Z)| = Qcap * |mu/21 - sum_j alpha_j/a_j| = 1,
    Qcap = 3^A 7^B product_j a_j.                      (D)

A zero expression inside the absolute value leaves positive first Betti
number and is also disallowed. Formula (D) is a determinant of an integral
presentation, not a deduction about integral torsion from rational homology.
The derivation is recalled in section 2.

## 2. Two exact boundary identities

The fibre-degree-one assumption implies that x and y act with cycle
lengths in `{1,3}` and `{1,7}`. Their numbers of fixed points are A and B.
The target meridian has d retained fixed points and c missing cycles.
The genus-zero permutation-cover Euler identity is therefore

    (mu+2A)/3 + (mu+6B)/7 + (d+c) - mu = 2.

With d=mu-M, it becomes

    10mu + 14A + 18B - 21M + 21c = 42.                (P)

This identity needs the original connected exterior action. It is not
transported to a quotient action. The proof below only weakens its cycle
integrality restrictions, so no extra records are inadvertently excluded.

For (D), homological transfer sends the target meridian to the sum of all
lifted meridians and the target fibre to mu copies of h. Transfer of
`[h]=21[m]` yields

    sum_all_boundary m_j = (mu/21)h

in rational homology. In an integral genus-zero Seifert presentation,
eliminate each inherited cone variable of coefficient 3 or 7 and each
missing cap relation `a_j m_j-alpha_j h=0`. Retained cap relations are
`m_j=0`. The final rational coefficient is
`mu/21-sum alpha_j/a_j`; multiplying the eliminated diagonal coefficients
recovers the determinant of the ORIGINAL integer presentation. This gives
(D), including its minus sign. The actual marking and the identification
of actual caps are the source inputs; this algebra does not construct them.

## 3. Why the branch list is finite, without bounding mu

For an irreducible polynomially normalized curve of degrees (3,7), its
projective degree is 7. Near its unique infinity point, affine coordinates
on the projective chart have orders (4,7): divide the degree-3 coordinate
and the homogenizing coordinate by the degree-7 coordinate. Their orders
are coprime, so there is one Puiseux pair and delta_infinity=9. The
arithmetic genus is `(7-1)(7-2)/2=15`; the normalization is P^1. The total
finite delta is consequently 6.

At a multibranch point, delta is the sum of the deltas of its intrinsic
branches plus the positive pairwise intersection multiplicities. A finite
collision consumes at least one unit, leaving at most 5 for intrinsic
branches. This statement does not bound contact orders by pretending every
collision is a node; larger contacts only reduce the remaining budget.

A plane branch of multiplicity m has delta at least m(m-1)/2. Thus m<=3.
For m=2, completing the square in a Weierstrass equation gives a branch
analytically equivalent to `y^2=x^{2k+1}`, with k<=5. For m=3 the first
characteristic exponent coprime to 3 is at least 4, and its contribution
to delta is b-1. The budget permits only b=4 or 5. Since 3 is prime there
is no later characteristic pair after that coprime exponent. These are
the simple branches E6 and E8.

For clarity, the analytic normal-form step, not just the topological
Puiseux pair, is required by the literal LD input used here. One can
justify it by the simple-singularity normal forms, or by elimination of
higher weighted terms: for `y^3-x^b`, b=4 or 5, a basis of its Jacobian
algebra is `x^i y^j`, `i<=b-2`, `j<=1`; its maximum (3,b)-weight is
`4b-6<3b`. Thus there is no higher-weight modulus. Finite determinacy
then removes the higher terms. Primary comparison: Marais--Steenpass,
arXiv:1303.7114v3, Proposition 5 and Table 1. The analytic applicability
of this standard classification is an explicit review item; no extension
of LD to arbitrary equisingular germs is presumed from an unread file.

The genus and branch facts above are the producer for the budget part of
C3. The collision existence, actual local ledger, and missing-component
incidence are separate source inputs, not consequences of genus alone.

## 4. Shared local-to-end divisibility input, with proof recalled

This arithmetic lemma holds for any positive S, not just S=10.
Suppose a tail point has local quotient order H=alpha, and let

    e a_cap = S H - 1,
    n = e H a b / (H(a+b)-1) in Z.

Put `C=H(a+b)-1`. Since gcd(C,H)=1, integrality implies `C | eab`.
Multiplication by a_cap gives `C | ab(SH-1)`. Multiplying by a+b and
subtracting a multiple of C proves

    H(a+b)-1 divides ab(S-a-b).                        (L2E)

No relative-primality assumption about C and e was used. When S differs
from a+b, (L2E) bounds H by the divisors of a specific NONZERO integer.
When S=a+b it gives no bound: this resonance is deliberately left open.
Thus this lemma is not an all-degree finite-termination theorem.

For S=10 and the seven branch types of section 3, exact positive-divisor
exhaustion gives the following superset of possibilities. Signs on the
right of (L2E) do not matter for divisibility.

| branch (a,b) | abs(ab(10-a-b)) | possible H |
|---|---:|---|
| (2,3) | 30 | none |
| (2,5) | 30 | 1 |
| (2,7) | 14 | none |
| (3,4) | 36 | 1 |
| (2,9) | 18 | none |
| (3,5) | 30 | 2 |
| (2,11) | 66 | none |

For example H=2 in the E8 row gives `8H-1=15`, a divisor of 30.
These are not declared finite germs; they are only necessary integer
possibilities. In particular every NONEMPTY finite tail must have
alpha=2 and lie over an E8 branch. A tail cannot lie over a smooth owned
branch by C2.

## 5. Theorem A: no admissible record exists

We exhaust all possibilities in C1--C5, without any bound on mu.

### Case 0: there are no intrinsically singular target branches

All local defects vanish, so (E) says `mu=1+M`. Collision capacity (K)
then gives `M<=1`. But one missing component has e_j>1, whence M>=2.
Contradiction. Arbitrary contacts between smooth branches do not change
this argument: the owned-branch smoothness, not the total point's ADE
name, is what makes its defect vanish.

For the remaining cases at least one intrinsic branch is singular. Each
missing prime maps with degree one to the target normalization, hence
has a point over that branch. The e=1 clause of C2 therefore gives
`e_j>=2` for EVERY missing prime.

### Case I: all finite tails are empty

Equation (C) gives `e_j a_j=9`; after excluding e_j=1, the options are

    (e_j,a_j)=(9,1) or (3,3).

At every intrinsic branch the surface is smooth (H=1). Checking LD for
e=3 and e=9 against the finite list leaves only A4 and E6. Their defects
are respectively `(2/3)e_j` and `e_j`. Let u and v be their numbers,
counted by normalization branch. Then

    2u+3v<=5,   u+v>=1,
    (u,v) in {(1,0),(2,0),(0,1),(1,1)}.

Set `t=3+2u+3v`, so t is one of 5,7,6,8. Let c9 be the number of regular
caps (e=9), and z the number of new order-3 caps (e=3). Put L=3c9+z.
Then

    M=3L,     Delta=(2u+3v)L,     mu=1+tL,
    c=c9+z>=1.

The sphere cone constraints imply

    A+z<=1,       B<=1,

because two order-3 cones are not coprime, nor are two order-7 cones.
Substitute these formulas in (P):

    (30t-168)c9 + (10t-42)z + 14A + 18B = 32.          (*)

There are no solutions with c9>=0 and c9+z>=1. Here is an unbounded-c9
proof, not a finite search.

* t=5: `-18c9+8z+14A+18B=32`. If z=1 then A=0 and the last three
  terms are at most 26; if z=0 they are at most 32, with equality only
  A=B=1 and c9=0, which has no caps.
* t=6: `12c9+18z+14A+18B=32`. For z=0 the four numerators
  `32-14A-18B` are 32,18,14,0; only the last is divisible by 12,
  and it gives no caps. For z=1,A=0, the two numerators for 12c9 are
  14 and -4; neither is a nonnegative multiple of 12.
* t=7: c9>=1 makes the first term 42>32. Thus c9=0,z=1,A=0, and
  the left side is 28 or 46, not 32.
* t=8: a positive c9 gives at least 72, and z=1 gives at least 38.

This closes EVERY empty-tail record, regardless of map degree and
retained-component normalization degrees.

### Case II: at least one finite tail is nonempty

Section 4 puts its quotient point over an E8 branch and gives alpha=2.
There is only one intrinsic E8 branch, since its delta is 4 and the
intrinsic total is at most 5.

Every OTHER nonempty tail must also lie over that SAME E8 branch: the
divisibility table forbids every other branch and every other order.
An empty-tail prime has e=3 or 9 and a smooth germ over this E8 branch,
where LD would give `n=15e/7`, not an integer. Consequently NO empty-tail
prime exists. All missing primes have alpha=2 and their quotient point
lies over the unique E8 branch.

Now (C) gives `e_j a_j=19`. Since e_j>=2, every prime has

    e_j=19,       a_j=1,       alpha_j=2.              (R)

At the E8 point, LD gives `n=38` and r=19 per prime. The only possible
additional intrinsic singularity under the budget would be A2, at a
DIFFERENT normalization point. Each missing prime is smooth there, and
LD would give n=57/2. Thus it cannot occur. All other owned branches are
smooth and contribute no defect. We obtain

    M=19c,       Delta=19c,       mu=1+38c.

All new caps in (R) are regular. Thus A,B each belong to {0,1}.
The planar identity (P) reduces to

    2c+14A+18B=32.

It has exactly three positive-cap solutions:

| A | B | c | mu | mu/21-2c | Qcap | H1 order |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 16 | 609 | -3 | 1 | 3 |
| 1 | 0 | 9 | 343 | -5/3 | 3 | 5 |
| 0 | 1 | 7 | 267 | -9/7 | 7 | 9 |

The fourth pair A=B=1 gives c=0 and is forbidden. In all three remaining
cases the ACTUAL cap slopes are `m_j-2h`. Formula (D), not merely cone
orders or planarity, gives the final column. None can be S^3. Contradiction.

Cases 0, I, and II exhaust C1--C5. This proves Theorem A. QED.

## 6. Corollary B and its first unclosed source implication

**Conditional actual-source corollary.** No hypothetical Keller source
whose complete irreducible nonproper divisor has primitive normalization
degrees (3,7) can simultaneously supply the actual-source interfaces C1--C5.
In particular all members of the known six-cap `(3,7)` exterior family
fail actual source realization once those interfaces have been supplied.
This includes the k>=3 half-degree survivors and k=5 degree-210 abstract
quotient control; neither exterior existence nor its chosen sphere
fillings are refuted.

For k=0 the displayed six-cap family belongs to Case I. For k>=1 it has
five empty tails and a nonempty tail, which Case II rules out even before
the final determinant. The theorem is strictly wider than that family:
it does not fix six caps or a chosen monodromy group.

For an ACTUAL source, the intended producers are:

* Borisov minimal compactification and the paired cyclic-uniformization
  adapter, together with higher-singularities/01 for finite branch
  separation and normalization points (C1);
* the root owner's frozen `local-degree.md` applied to these ACTUAL
  pairs, not to formal quotient orders (C2);
* global-balance/04 collision exclusion, exact local/source Euler, and
  the genus calculation in section 3 (C3);
* actual-gluing/02,04,05 for cap construction, collar transport, and
  the fibre-degree-one primitive exterior (C4);
* actual-gluing/07 and the determinant derivation in section 2 (C5).

Some of these are author-level producers. C/126 independently reviews
only higher-singularities/01 sections 1--3. C/83 independently reviews
actual exterior connectedness but explicitly does not certify the whole
C65 source-incidence consumer. Neither review supplies the whole list.
The root local-degree proof is also pending independent review. Therefore
this packet DOES NOT mark the actual (3,7) source stratum reviewed/closed.

The first still-unclosed implication for integration is: **every actual
source in this stratum supplies the frozen local quotient pair and the
same marked cap data simultaneously**, so that LD and (C),(D) can be
applied to the very same missing prime. Review must also validate collision
and finite-germ Euler coverage. The consumer above is not a substitute
for these source maps.

## 7. Exact controls and why the universal parent remains open

`controls.md` supplies a finite degree-4 quotient germ, a weighted-axis
finiteness test, the fixed-cusp unbounded-defect calibration, and the
weakened degree-609 numerical record. The latter satisfies local degree
integrality, half-degree, planarity and source-looking Euler numbers but
has signed determinant 3. It is not asserted to come from a finite
permutation action, a target curve, or a Keller source.

The failed proposal was to infer finite local realization from integrality
of LD plus the canonical cap equation. A weight-axis test rejects its E8
candidate, but invoking that test universally would need an additional
weighted source producer. The main theorem avoids that extra premise:
it permits the candidate through the local arithmetic and excludes all
of its remaining global assemblies by the actual marked determinant.

Other coprime degree pairs, the resonance S=a+b in (L2E), reducible
nonproper divisors, special fibre degree N>1, and multi-piece infinity
are not covered. The exact universal T1/T2/T3 residual therefore stays
OPEN. No reconstruction via unreviewed Ramanujam/Fujita/purity is used.

## 8. Verification boundary

`check_all_templates.py` reproduces the divisor exhaustion, finite branch
profiles, unbounded-linear equation elimination, and the three signed
filling determinants using exact integers and rational arithmetic.
`check_germs.py` verifies polynomial identities and the monic quotient
presentation. They do not prove the source producers, execute a Lean
formalization, certify novelty, or replace a fresh independent review.
The proof of universal coverage WITHIN the explicit contract is the
case division and divisibility theorem above, not any finite run.
