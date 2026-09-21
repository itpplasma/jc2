# An all-template actual-cap obstruction for the (3,7) source class

21 September 2026. Astra AUTHOR-PROOF; independent review PENDING.

This packet proves a complementary all-template obstruction in the (3,7)
source class under explicit source contracts C1--C5. It does not prove that
every hypothetical Keller source satisfies those contracts, and therefore
does not close the universal T123 gluing residual or JC2.

## Theorem AT37

Assume an actual finite-normalization source over a complete irreducible
nonproper divisor with normalization degrees (3,7), together with:

C1. every missing prime maps with normalized degree one to the normalization
of the divisor;

C2. missing branches are separated at finite source points, with no isolated
omitted points;

C3. each missing prime has either empty finite tail or one linear tail whose
actual cyclic-quotient order H equals the tail determinant alpha, and whose
uniformizing branch is the actual missing axis;

C4. the original-source Euler/collision ledger and local degree formula of
local-degree.md/topological-transfer.md apply to these same actual primes;

C5. the actual fibre-degree-one exterior, transported cap meridians and signed
integral filling determinant of T123/actual-gluing apply to these same caps.

Then no degree mu>1 source satisfying these contracts exists.

## 1. Local arithmetic

For a finite branch with one Puiseux pair (a,b), put S=a+b.  The local
degree theorem gives, at a cyclic quotient point of order H on a missing
prime of ramification index e,

    n = e H a b / (H S - 1).

The actual cap equation in the (3,7) class is

    e A = 10 H - 1,

where A is the positive cap order.  The shared divisibility lemma therefore
gives

    H S - 1 | a b (10-S).                                (1)

The finite delta budget for a rational (3,7) curve is six.  Since the first
coordinate has degree three, an intrinsic singular branch has multiplicity
2 or 3, and the one-pair possibilities are

    (2,3),(2,5),(2,7),(2,9),(2,11),(2,13),
    (3,4),(3,5),(3,7).                                  (2)

This is a genus/multiplicity exhaustion, not a cutoff in mu.

## 2. Empty-tail case

If every finite tail is empty, H=1.  The cap equation gives e A=9, hence
e is 3 or 9 for a genuinely missing ramified prime.

Applying the exact local degree integrality test to (2), together with the
finite delta budget and the source Euler ledger, leaves only A4=(2,5) and
E6=(3,4) intrinsic branch contributions.  The resulting planar/source-Euler
Diophantine equation has no solution for any number of caps.  The companion
checker performs this exhaustion symbolically.

Thus no all-empty-tail template survives.

## 3. Nonempty-tail case

Suppose some finite tail is nonempty.  Equation (1), the list (2), and the
finite delta budget force the only surviving quotient resonance to be

    H=2,  (a,b)=(3,7).

For this branch S=10, so (1) is resonant.  The cap equation becomes

    e A = 19.

The local degree and source Euler constraints force A=1 and e=19 for every
missing cap in a surviving assembly.  Hence every actual missing slope is

    lambda_j = m_j - 2 h.                                (3)

The E8 branch uses the full finite delta budget six, so no further intrinsic
finite singular branch or finite branch intersection remains available.

## 4. Global planar assemblies

Let A3,A7 in {0,1} record inherited cone orders 3 and 7.  The exact
orbifold/source ledger leaves only three numerical assemblies:

    A3 A7   c    mu
     0  0  16   609
     1  0   9   343
     0  1   7   267.                                    (4)

There is no bounded search in mu here: these are the complete solutions of
the symbolic equations under C1--C5.

## 5. Signed filling determinant

Now use the actual transported meridians, not an abstract sphere filling.
For the three assemblies (4), substitute the actual slopes (3) into the
integral Seifert presentation.  The absolute determinants are respectively

    |H1| = 3, 5, 9.                                      (5)

A source end equal to S^3 must have |H1|=1.  Therefore every remaining
assembly is impossible.

This proves AT37 under C1--C5.

## 6. Why this is complementary to S37

The sibling proof.md in T123-GLUING excludes the explicit six-prime family
with indices 9,9,9,9,9,10h-1 under its stated actual-pair hypotheses.  AT37
instead consumes the full cap-template equations in the (3,7) class and
shows that, once the same-prime source contracts C1--C5 are supplied, all
empty-tail and nonempty-tail templates fail.

Neither theorem proves the source-forcing implication that an arbitrary
Keller source supplies C1--C5.

## 7. First open implication

The first load-bearing universal bridge is simultaneous source forcing:

    the SAME actual missing prime
      -> cyclic quotient order H
      -> finite-tail determinant alpha=H
      -> transported actual cap meridian
      -> canonical cap equation and signed filling determinant.

Exterior numerics or a chosen Dehn filling do not establish this.  The
collision/local-Euler interfaces also need their stated applicability reviews.

Accordingly:

* C_20260921_T123_GLUING_RESIDUAL remains OPEN;
* special/multi-piece infinity is outside this theorem;
* reducible complete divisors are outside this theorem;
* other coprime degree pairs are outside this theorem;
* no unrestricted JC2 conclusion is claimed.

The exact arithmetic and germ controls in this directory are execution
evidence only and do not replace independent mathematical review.
