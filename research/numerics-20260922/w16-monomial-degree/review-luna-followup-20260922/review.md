# Luna follow-up audit: W16 monomial-degree packet

Reviewer: Luna
Date: 2026-09-22
Review target: research/numerics-20260922/w16-monomial-degree
Current checkout: main@db742325e9aafb8d3ee9538f9d1d1e9871fe3cdf

## Frozen current bytes

The packet is untracked in the shared checkout. The current bytes were frozen
by these SHA-256 hashes:

| file | SHA-256 |
|---|---|
| 01-theorem-control-handoff.md | f8206021090365371c9ebb8b48bc2e840385cdfe2567f80d123199f1de7b0dc2 |
| README.md | 7fe5b9498dd81ff76f68e9d34e818a753005545eaa73e3686d713b0fb6cec551 |
| linear_monomial_scan.sage | f71da49bbe51177088242c416421a11800fd124f845a650a2ba58805972d1f93 |
| nonconstant46_scan.sage | cad555ffd84ef05ae1cd613f0f2e4ff5bf32505070af9b6eb25620a90805c5d3 |
| verify_controls.sage | 332f2fa97ebbf6c6882ff6be9367322bc345ae06fa7667832fdd4a3bee230584 |
| receipt.txt | 8d915fa209b51e2e0d042cf323b83b5fb8de5497a8f8c0ed192371e8d9120445 |
| prior review.md | 41c06fc51d5ae35b7571161c574b2925a152585ee14a6efa21d4cc7372e52440 |
| prior independent_oracle.py | 7ea83871a1292ce74aaf8d446fb7ef63d610b791456defb56c3b732136081ead |

No author or authoritative file was edited. This follow-up review is the only
new file in its review directory.

## Verdict

**PASS at the repaired packet scope; no further repair is required.**

The three requested repairs are present and verified:

1. The second h=u (4,6) witness family has its own exact Jacobian and
   monic u-integrality relation.
2. The scan semantics and aggregate wording now state that the solver reports
   one representative per successful (A,r), not all points of the affine
   B-solution space.
3. The separated-content lemma and its conditional W16 boundary consumption
   are unchanged.

This is not a universal degree theorem. The finite boxes remain bounded
discovery controls, and the arbitrary common-H / general Newton adapter
remains open.

## 1. New second (4,6) family

For epsilon equal to plus or minus one, the repaired controls certify

    A = u^2 Z^4 + epsilon*u*Z
    B = u^3 Z^6 + (3 epsilon/2) u^2 Z^3 + (3/8)u.

Direct exact differentiation gives

    Jac_(Z,u)(A,B) = (3 epsilon/8)u.

With E=B^2-A^3, exact substitution gives

    3u^4 + 64B u^3 + 384E u^2 - 4096E^2 = 0.

The leading coefficient is the nonzero constant 3. After division by 3,
this is a monic relation for u over C[A,B]. The two signs are both checked.
Adding a constant to A is a target translation and does not change the
generated subalgebra, so the printed constant translates are covered.

The original separated-content family is independently still checked:

    A = u^2(Z^4+aZ),
    B = u^3(Z^6+(3a/2)Z^3+(3a^2/8)),

with Jacobian (9a^3/8)u^4 and its stated monic relation. The mutation
checks still show that the primitive coefficient and the location h=u are
load-bearing.

The new Sage verifier explicitly includes both families; the independent
SymPy oracle checks the second family without importing the Sage expressions.

## 2. Solver semantics and aggregate wording

The two scan scripts solve, for each fixed A and each candidate exponent r,
the full stated B coefficient box and lambda by exact affine linear algebra
over QQ. They return one solution with lambda nonzero, count that successful
(A,r), print it, and break to the next A. They do not claim to parametrize
the affine kernel or to certify every B point in that kernel.

The repaired handoff says this explicitly in the nonconstant section and in
the box section. It calls the outputs representatives, records the h=u
table as 12 successful representatives from families (46) and (46b), and
states that integrality is not asserted for every point in the affine
solution spaces. The README has the same qualification.

The remaining summary sentence, “every survivor found is integral in u,” is
exact under that clarified meaning: every printed representative in the
replayed scans is one of the two certified h=u families, with signs and
target-constant translations. It is not an exhaustion claim about the
unprinted affine solution spaces.

## 3. Exact scan replay

Using SageMath 10.9 and rational arithmetic, I reran all six scans:

    (4,10), t=1, support<=2: A_cases=51, survivors=6
    (6,8),  t=1, support<=2: A_cases=243, survivors=2
    (4,6),  t=1, support<=3: A_cases=131, survivors=0
    (4,6),  t=2, support<=2: A_cases=163, survivors=0
    h=u,   nonconstant (4,6): A_cases=289, survivors=12
    h=u+1, nonconstant (4,6): A_cases=289, survivors=0

The h=u output contains exactly the two certified shapes:
the r=4 separated-content family with u^2 Z term and the r=1 second
family with u Z term, together with signs and constant A-translates.

The finite box definitions are unchanged and exact. Independent slot counts
are 5/30 for (4,10), 11/20 for (6,8), 5/12 and 9/21 for the two (4,6)
boxes, and 12/24 for the nonconstant rectangle. The sparse case counts
are respectively 51, 243, 131, 163, and 289.

## 4. Script and independent-oracle results

The repaired Sage verifier exited successfully with:

    PASS nonconstant (4,6): two witness families, monic u-relations, mutations
    PASS constant (4,10): J=u, monic H-relation, u in QQ[A,H], mutation
    PASS constant (6,8): J=4u/9, monic H-relation, u in QQ[A,B,H], mutation

The existing fresh SymPy oracle also exited successfully:

    PASS separated (4,6): Jacobian, monic relation, mutations
    PASS h=u scan's second (4,6) witness pair: Jacobian and monic relation
    PASS constant (4,10): coordinate map, Jacobian, monic relation, mutation
    PASS constant (6,8): coordinate map, Jacobian, monic relation, mutation
    PASS finite box specifications: slot counts and signed supports
    INDEPENDENT ORACLE: all exact checks passed

The Sage scan output, Sage verifier, and independent oracle are distinct
checks; none is being promoted as a universal proof.

## 5. Separated-content lemma and source consumption

The lemma remains correct at exactly its stated scope. For

    A=alpha+h^p f(Z),  B=beta+h^q g(Z),

with nonconstant h and p,q at least one, direct differentiation gives

    Jac(A,B)=h^(p+q-1) h' (q f'g-p f g').

A nonzero monomial in u forces the parenthesized factor to be a nonzero
constant. Integrating then gives

    h^(p+q)=c*u^(r+1)+d.

A nonzero d would give simple nonzero roots on the right, impossible for a
(p+q)-th power in characteristic zero. Hence d=0 and h=gamma*u^s.
The boundary restriction is constant.

The source consumption is unchanged and correctly conditional: once the
literal W16 source chart exists, its boundary restriction is finite and
nonconstant onto the missing divisor. Therefore a separated-content chart
cannot be an actual admitted W16 chart. This does not apply before source
admission and does not address a mixed common-H lowest face.

## 6. Remaining scope

The packet still makes no universal claim for arbitrary common-H faces,
arbitrary nonconstant leading factors, all (4,10) or (6,8) pairs, or
unsearched coefficients/support/weights. The exact controls are not actual
Keller sources and do not close W16/RL or JC2.

The first open implication remains the stated one: force an arbitrary
composite-gcd common-H face into separated content in the same source frame,
or derive a monic approximate-root/resultant-leading invariant for the
general Newton system.

## Final record

VERDICT: PASS

Passed at the repaired evidence scope:
the new second-family certificate, the solver/aggregate semantics, the
separated-content lemma and conditional source use, all exact scan
replays, and the independent oracle.

No first invalid bridge remains in the repaired packet.
