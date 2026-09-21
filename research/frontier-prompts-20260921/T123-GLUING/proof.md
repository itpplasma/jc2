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
