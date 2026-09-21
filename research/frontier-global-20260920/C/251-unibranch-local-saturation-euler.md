# Unibranch local saturation: a source-Euler obstruction

21 September 2026. AUTHOR proof; independent review required.
This replaces the exact smooth-branch count in the earlier pure-power
candidate by the weaker general retained inequality that already suffices.

## Abstract actual-source theorem

Let F:A2->A2 be Keller, of generic degree mu>1, whose COMPLETE reduced
nonproper divisor C is irreducible and normalized by A1. At any point y0
where C has exactly one analytic branch, the image of the actual local
complement group L_y0 on the original sheets cannot be transitive.
More strongly, the actual source fibre over y0 is nonempty.

Use the reviewed original-source C31 retained cover and C201--202/C126
boundary interface. Let d be the retained degree on the smooth curve
stratum. Choose a finite stratification set S containing every singular
point and y0 (even if y0 is smooth); enlarge it if the chosen covering
stratification requires additional smooth values. For y in S, let b_y be
the number of analytic target branches and n_y=#F^(-1)(y).

Each branch test R_(y,j) has size d in the same actual local sheet set.
C126 says that their complements are pairwise disjoint. Every point of
the actual source over y is etale, contributes a singleton local orbit,
and is retained by every branch test. Different source points give different
sheets. Therefore

    n_y <= |intersection_j R_(y,j)|
        = b_y*d-(b_y-1)*mu.                         (1)

Only this UPPER BOUND is used. A missing singleton or a retained/missing
prime meeting is not mistaken for an actual source point. For b_y=1 the
bound is simply n_y<=d; the pairwise-complement claim is vacuous.

The normalization is A1, so

    chi(C minus S)=1-sum_y b_y,
    chi(A2 minus C)=sum_y(b_y-1).

Euler on the ORIGINAL source is consequently

    1=mu*sum_y(b_y-1)+d*(1-sum_y b_y)+sum_y n_y
     =d+sum_y [n_y-b_y*d+(b_y-1)*mu].                (2)

Every bracket in (2) is nonpositive by (1). The bracket at y0, where b=1,
is n_y0-d. Keeping that bracket and discarding the other nonpositive ones
gives

    1 <= d+(n_y0-d)=n_y0.                          (3)

Thus every unibranch value on the complete irreducible nonproper divisor
has an actual preimage. Its etale local section supplies a sheet fixed by
all of L_y0. If the local action were transitive and mu>1 there could be no
such fixed sheet, contradiction. No exact missing-orbit point count is
required, and no smoothness is imposed on the other analytic branches.

## Totally ramified normalization-coordinate corollary

Suppose additionally C admits a finite birational parametrization

    t |-> (t^r,q(t)),   r>=2.

At y0=(0,q(0)) there is only one normalization preimage, so its germ is
unibranch, whether singular or smooth. A generic vertical line u=epsilon
near zero meets C at r distinct points, all near y0. A vertical disk in a
small local ball therefore contains all r punctures. Their based meridians
belong to the image of L_y0 in G=pi1(A2 minus C).

They generate G by affine van Kampen: the resultant equation is monic in v,
the parametrization is birational, and bounded u bounds t and hence q(t),
so projection has no finite-base escape. Choose the basepoint in that disk;
the local-to-global inclusion contains the entire generic vertical fibre
group image. Thus L_y0 surjects onto G. The actual complement action of G
is transitive, making the local action transitive too, contrary to (3).

This excludes the COMPLETE curve for every mu>1. There is no restriction on
deg(q), gcd(r,deg(q)), reality, or the other finite singularity types.
Finite birationality of this parametrization and completeness of C are
essential. No assertion is made that an arbitrary special-infinity curve
admits this totally ramified coordinate.

## Review boundary

Check (1) using actual retained tests and the exact C126 missing-branch
interface, not merely fixed points of meridians. Check the generic retained
cover/stratified Euler hypotheses of C31 and that the local vertical disk
indeed carries all the global generators. This proof does not infer a
polynomial source from abstract monodromy and does not claim universal JC2.
The earlier smooth-branch exact-count lemma is unnecessary to this theorem.
