# Whole-orbit characters do not make high-jet transport pole-free

2026-09-15. GPT-6 Astra Pro. **AUTHOR PROOF; independent review pending.**
Decision: INVENT NEW PATH by optimizing the character-weighted test, not
selecting one sheet. This proves a sharp auxiliary theorem and an explicit
all-order construction. It does NOT prove universal H10 source survival.

R10-05's selector theorem was read at
7ddb85a33c6b10bcd8921bc4c5c4599980a4da34. That theorem concerns values
1,0,...,0. The present problem has NONZERO character values at every point
of an orbit; its degree calculation is different and is derived here.
The cover order r below is NOT automatically the toric deck degree h.

## 1. General curve budget for character-valued jets

Let X be a smooth connected projective curve of genus g over an
algebraically closed field of characteristic zero. Let p_0,...,p_(r-1)
be r distinct points in a cyclic orbit, r>=2. Fix a primitive r-th root
zeta, an integer 1<=d<r and local parameters t_i. Suppose E is a rational
function with

    E=zeta^(d*i)+O(t_i^M) at p_i, M>=1.                 (1)

Assume its poles are disjoint from the orbit, with total order e and
s distinct pole locations. Then

    e >= M*gcd(d,r),                                    (2)
    e >= r*(M-1)-2g+2-s.                                (3)

Proof of (2). Exactly gcd(d,r) character values equal 1. The function
E-1 has a zero of order at least M at each corresponding point, and
has the same polar divisor as E. It is not identically zero because
the character is nontrivial. Equality of the zero and pole degrees of
a nonzero principal divisor gives (2).

Proof of (3). The values in (1) are not all equal, so dE is a nonzero
rational differential. It vanishes to order at least M-1 at every p_i.
At a pole of E of order e_j>0, characteristic zero gives a pole of
order exactly e_j+1 for dE; there are no other poles. Therefore

    deg div_zero(dE)=2g-2+e+s >= r*(M-1),

which is (3). QED.

This argument does not require E to be a global eigenfunction. If it is
one, extra symmetry can sharpen the bound, as below. For a disconnected
normalization, use the theorem separately on each connected component
with the ACTUAL distinct orbit points on that component. A stabilizer,
ramification or collision is not permission to count nonexistent sheets.

The standard curve fact used here is deg(div(dE))=2g-2. Its primary
reference is the Stacks Project, Riemann-Roch, Tag 0B5B, Lemma 53.5.2,
HTML checked 2026-09-15. The rational-curve theorem below is elementary
and does not need this fact.

## 2. Exact minimum on the rational cyclic cover, for every r,d,M

Consider X=P1_z and the cyclic map y=z^r-1. The r points over y=0 are
z=zeta^i. Require the only allowed pole of E to be z=infinity, so E is
a polynomial. Require character d:

    E(zeta*z)=zeta^d E(z), 1<=d<r.                       (4)

**Theorem 1 (sharp orbit-character budget).** Among polynomials satisfying
(1),(4), the least degree is exactly

    r*(M-1)+d.                                         (5)

There is a unique polynomial of that least degree. It is

 E_(r,d,M)(z)=z^d sum_(k=0)^(M-1)
                    binom(-d/r,k)*(z^r-1)^k.            (6)

All solutions in this character are

 E_(r,d,M)(z)+z^d*(z^r-1)^M*B(z^r), B in C[z^r].         (7)

In (7), equivalently write B_0(z^r) with B_0 an arbitrary one-variable
polynomial; the notation means no additional independent character.

Proof. Character (4) is equivalent to E=z^d A(z^r) for a polynomial A:
compare monomial exponents modulo r. At z=1 put w=z^r-1. It is a local
parameter, since its derivative is the nonzero scalar r. The jet
condition becomes

    (1+w)^(d/r)*A(1+w)=1 mod w^M,

hence

    A(1+w)=sum_(k=0)^(M-1)binom(-d/r,k)w^k mod w^M.     (8)

Every coefficient displayed, including k=M-1, is nonzero. Thus
 deg A>=M-1. Equality gives (6) uniquely, and the possible corrections
are exactly w^M B_0(1+w), proving (7). At z=zeta^i the same parameter
w has a nonzero linear term and z^d=zeta^(di)(1+w)^(d/r). Equation (8)
therefore proves all r jet conditions, not just the one at z=1. QED.

The degree bound also follows from (3) with g=0,s=1, which gives
 deg E>=r(M-1)+1, together with deg E == d mod r. Formula (6) shows that
the bound compatible with the character is actually attained.

For the TRIVIAL character d=0, E=1 works for every M and has degree zero.
The nontrivial-character hypothesis is essential. When r=2,d=1, (5)
is 2M-1: whole-orbit character transport has the SAME minimum degree as
the two-sheet selector in R10-05, despite never setting a sheet to zero.

The polynomial theorem holds over every nonzero C-algebra as well:
(8) is an identity in a truncated polynomial ring with complex unit
coefficients. Its highest forced coefficient cannot disappear in a
nilpotent specialization. The geometric differential-divisor theorem
in section 1 is a theorem about smooth curve fibres, not nonreduced curves.

## 3. Weighted residues over an entire orbit

Suppose sigma(p_i)=p_(i+1) and sigma^*alpha=zeta^-d alpha for a meromorphic
one-form alpha. Assume the pole order of alpha at each p_i is at most M.
If E satisfies (1), then

    Res_(p_i)(E alpha)=zeta^(di) Res_(p_i)(alpha).

Indeed (E-zeta^(di))*alpha has no pole contributing a residue. Residues
are invariant under the local isomorphism sigma, so

    Res_(p_i)(alpha)=zeta^(-di) Res_(p_0)(alpha).

Consequently

    sum_i Res_(p_i)(E alpha)=r*Res_(p_0)(alpha).          (9)

Thus character pairing CAN preserve a nonzero source while summing the
whole orbit. It does not require a 1,0,...,0 selector. But the multiplier
E carries the pole cost in (2),(3), and in the rational model the exact
cost (5). The global residue theorem supplies compensating residues at
its other poles unless the actual marked adjoint allowance excludes them.
One may not set those other residues to zero by character terminology.

No claim is made that every possible adjoint must arise by flattening a
multiplier to constant M-jets. The lower bound applies to the specified
transport construction. A genuinely different eigenform can escape its
hypotheses, but then its pairing and polar allowance must be proved afresh.

## 4. Consequence for the two distinct deck constructions in H10

For the ORIGINAL toric action of degree h, note 01 proves that the whole
raw Jacobian target has the source character. Its Laurent density dual
is invariant. Projecting onto another density character kills the source
as well as the columns; there is no rank-one reduction by that action.

For a SEPARATE cyclic coefficient/source-root cover, a source form can
have a nontrivial character. Equation (9) is the correct whole-orbit
alternative to single-sheet selection. Equations (3),(5) show exactly
why its opposite pole contribution cannot be assumed negligible. The
cover's connected components, stabilizers and branch points must first
be identified; r is not silently set to h, m, a root-kernel gcd, or mW.

The cofactor adjoints of note 02 have a different residue realization:
the finite two-variable coefficient pairing of note 01. That construction
avoids sheet selection altogether and is valid on nilpotent/rank-drop
coefficient rings. It does NOT identify its ambient pole bound (01,(9))
with the smaller divisor of a global curve-level adjoint. An equality
between those objects would be an additional theorem.

## 5. Checks and the next exact obstruction

Predictions before execution: for r=2,...,5, every 1<=d<r and M=1,...,4,
(6) has degree r(M-1)+d, the required character support, E-1 divisible by
(z-1)^M, and E' divisible by (z^r-1)^(M-1). For r=2,d=1 it has degree
2M-1. These are regression tests of the all-integer proof, not its basis.

FOLLOW THROUGH with the finite adjoint atlas: its source evaluations
are explicit augmented minors and its bottom-cochain extension is (17)
of note 01. A universal nonzero-source result still needs to show that
these values cannot all vanish on any admissible H9 incidence stratum,
or a different actual marked adjoint with a proved polar allowance.
Neither the sharp pole theorem nor the existence of (6) supplies that
missing nonvanishing. Universal H10 is not promoted.
