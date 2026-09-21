# Actual finite-axis obstruction: remove the final signed-filling dependency

21 September 2026. AUTHOR-PROOF, independent review PENDING.
Source refresh: jc2@9b6a7afad7a1565c41ef05b4c51c575176ecb6ab.
This continuation leaves the 13 original archived files unchanged.

## EXACT TARGET

For every finite holomorphic germ F:(C^2,0)->(C^2,0) whose critical divisor
is exactly (e-1)M, M a smooth axis, e>=2, suppose its reduced discriminant
is analytically v^a=u^b, gcd(a,b)=1, 2<=a<b. Let f>=1 be the degree of
M to the normalization of the discriminant. Prove the necessary condition

    f(a+b)-1 divides e*a OR e*b.                         (FA)

Then consume FA for the SAME actual cyclic-quotient missing germ and cap
in the all-template (3,7) packet. The conclusion is that every nonempty
finite tail in that packet is impossible before the final Dehn-filling
homology test. Together with its already proved empty-tail cases, this
removes C5 from the actual-germ consumer. It does NOT remove actual
finiteness, smoothness upstairs, the cap equation, or source-pair matching.

This concerns all local degrees and tangential degrees f, not only f=1.
There is no bound on mu, e, f, cap count or tail determinant. Its consumer
is Theorem A of the restored proof.md at blob 7306c1ed09144d54a4cecec5c919d134697b48d2,
not the defective shortened upload that was replaced at 4a1f75f3.

## FIRST UNSUPPORTED BRIDGE

The root local-degree.md, blob ba862fad98d080649780ed94d5c4e648a4ac1df8,
proves more than its numerical formula: it produces positive homogeneous
coordinates from the actual finite germ by lifting the target circle.
That producer is AUTHOR-PROOF, not independently reviewed. Its numerical
conclusion alone does NOT imply FA. Section 2 states and checks the actual
producer needed here; it is not an assumption that a convenient model
realizes the source.

For source application, the newer root proof.md Part II, blob
e5d19872913457e91e3e9c99dad2bea25edae491, Section 8, now gives an author
argument identifying the actual finite-tail determinant alpha with the
local quotient order H via the older QS theorem on the SAME normalization.
This is new relative to the archived checkpoint. It remains an independent
applicability-review obligation; it is no longer correctly described as
an author argument wholly absent from the repository. We do not duplicate
or independently certify that owner's endpoint proof.

## 1. Falsification before the strengthening

The proposed stronger assertion with AND in place of OR is false.
The genuine quotient control in controls.md has (a,b,H,e)=(2,3,2,3):
C=H(a+b)-1=9 divides e*b=9 but not e*a=6. Its degree-four finite
presentation proves this is an actual local control, not a hypothetical
permutation passport. The smooth A4 control similarly has C=6 dividing
e*a=6 but not e*b=15. Thus either coordinate may supply the pure-axis term.

An integer local degree is insufficient. For (a,b,H,e)=(3,5,2,19),
C=15 and n=eHab/C=38; the canonical equation e*a_cap=10H-1 holds with
a_cap=1. Nevertheless C divides neither 57 nor 95. This is exactly the
numerical residue whose finite realization was still missing. The old
weighted diagnostic is therefore promising only after weights have been
produced from the ACTUAL finite map.

The fixed-cusp maps P=t^2+s^(2k), Q=t^3+(3/2)s^(2k)t have f=1,e=4k.
FA passes for every k>=1. Their retained defects remain 2k and their two
retained normalization degrees remain k. No bounded-defect inference is
reintroduced.

## 2. Produce the weights from the original finite germ

We recall the required portion of the root proof with the application
points explicit. Work after an analytic TARGET change putting the reduced
discriminant in the displayed monomial form. This changes neither local
finiteness nor the critical divisor or f. It does not purport to preserve
unrelated global polynomial coordinate degrees.

The target circle T_theta(u,v)=(exp(ia theta)u,exp(ib theta)v) preserves a
small Euclidean ball B and its discriminant. Take a finite proper germ
representative V->B with just the origin over zero. On the complement of
the full inverse discriminant it is a finite unbranched covering. The
covering homotopy property lifts the real-parameter circle flow starting
at the identity. Lift uniqueness gives the group law. After 2pi the lift
is a deck transformation; the deck group injects into permutations of a
finite fibre. Some multiple 2pi m is consequently a period.

The lifted transformations are holomorphic off the divisor: locally they
are F^{-1} T_theta F on inverse branches. They extend over the divisor
by the removable-singularity theorem. In fact on a smaller target ball
all their coordinate values lie in the compact inverse image of that
closed ball, uniformly in theta; local boundedness is therefore supplied
by finiteness, not presumed. Extend the inverse transformations as well.
Uniqueness on the dense complement gives inverse maps and the group law
on the whole germ. Normal-family compactness and agreement on the dense
complement give continuity in theta after extension. This is a compact
holomorphic circle action fixing the origin and preserving M.

On M choose the normalized parameter t for which F|M=(t^(fa),t^(fb)).
A holomorphic unit in the normalization map has an analytic fth root,
so this choice is legitimate. The lifted real action on M is

    t -> exp(i theta/f)t.

Indeed the normalization parameter downstairs has weight one; its fth
root has this continuous lift starting at the identity. An extra root
of unity cannot vary continuously from the identity.

Linearize the compact action while retaining the curve. The line of
conormal covectors to M is invariant under the differential action.
Average a defining function of M into its normal character. The averaged
function still vanishes on M and has a nonzero normal derivative. Choose
an independent tangent covector and average a coordinate into its tangent
character. The compact representation splits; this also works when the
two characters coincide. The two averaged derivatives are independent,
so these functions are analytic coordinates (s,t), M={s=0}. Write their
rational real-parameter weights as w and 1/f.

The Jacobian is J=s^(e-1)U, with U(0)!=0. Differentiated equivariance
makes its character a+b-w-1/f. Comparing its nonzero s^(e-1) constant-in-t
coefficient gives

    (e-1)w = a+b-w-1/f,
    w = [f(a+b)-1]/(ef) > 0.                            (1)

Both source weights are positive. Thus the convergent Taylor series for
F_1 and F_2 contain only finitely many monomials of weights a and b,
respectively. They are weighted homogeneous polynomials in these actual
analytic coordinates. This is precisely the stronger output of the root
producer which was not used by the old degree-integrality-only test.

This proof uses the smooth source upstairs. On a general singular surface
one cannot introduce these two independent analytic coordinates merely
from a rational homology-sphere boundary.

## 3. Proof of FA, including every f

Put C=f(a+b)-1, so gcd(C,f)=1. The analytic curve {t=0} cannot be contained
in the fibre F^{-1}(0), because that fibre is zero-dimensional by
finiteness. Hence at least one coordinate polynomial restricts nontrivially
to that curve. Its constant term is zero. A surviving pure monomial s^r
has r>=1 and satisfies either

    r*C/(ef)=a,                 or r*C/(ef)=b.

Thus C divides efa or efb. Cancelling the coprime factor f proves FA.
Notice that this is a disjunction, not two simultaneous divisibilities.
The case f=1 agrees with the finite-axis part of the root transverse-root
factorization. The present conclusion also applies to f>1, where that
factorization was not stated there.

For explicit computation, set g=gcd(C,e). Primitive positive integer
source weights are (C/g,e/g); the target weights are
(af*e/g,bf*e/g). The pure-axis test in these integers is equivalent to FA.
This observation is an arithmetic cross-check, not another source producer.

## 4. Couple to the SAME actual missing cap

Let pi:(Y,M)->(C^2,D) have the actual smooth-axis cyclic uniformization
q:(C^2,{s=0})->(Y,M) of order H, free away from the origin. Assume pi is
finite, unramified away from M, of normal index e>=2, and M has normalized
degree one over D. Then F=pi q has the same normal index e and normalized
tangential degree f=H. No quotient is taken of the original global sheet
action or of its Euler characteristic.

Suppose this same prime has actual cap equation

    e*a_cap = S*H-1,         a_cap>=1, S>0,              (2)

where the equality H=alpha and the marking behind (2) have been supplied
by the actual source. Apply FA with C=H(a+b)-1. In whichever alternative
holds, multiply by a_cap and then by a+b. Subtract the multiple of C in

    (a+b)(SH-1)-S[H(a+b)-1] = S-a-b.

This proves the sharper cap-local obstruction

    H(a+b)-1 divides a(S-a-b)
               OR divides b(S-a-b).                    (AX)

No cancellation of e or a_cap is performed. There is no assumption that
those numbers are coprime to C. Smooth ambient points have H=1 and satisfy
the same argument. If S=a+b, both right-hand sides vanish: AX imposes no
bound in this resonant case and must not be advertised as a universal
termination theorem.

## 5. Immediate all-template consumer: no nonempty (3,7) tail

Use the original C1--C4 source hypotheses with ACTUAL finite local germs
as in Section 4, not just numerical records satisfying LD. A finite
normalization collision leaves intrinsic delta at most five; the complete
analytic list is A2(2,3), A4(2,5), A6(2,7), E6(3,4), A8(2,9), E8(3,5),
A10(2,11). The archived proof supplies the budget and empty-tail consumer.

For S=10 the pair of absolute constants on the right of AX and all possible
positive H are:

    branch    ( |a(10-a-b)|, |b(10-a-b)| )    possible H
    (2,3)                 (10,15)               none
    (2,5)                 ( 6,15)                  1
    (2,7)                 ( 2, 7)               none
    (3,4)                 ( 9,12)                  1
    (2,9)                 ( 2, 9)               none
    (3,5)                 ( 6,10)               none
    (2,11)                ( 6,33)               none.

This is positive-divisor exhaustion of seven specified nonzero constants,
not a scan over bounded H. For instance H=2 over E8 would need 15 to
divide 6 or 10. It divides neither. Every nonempty tail has H>=2 and
its quotient point lies over an intrinsically singular owned branch.
The table therefore rules out ALL nonempty tails, irrespective of their
number, length or weights.

When every tail is empty, the archived Cases 0 and I exclude the source
using its actual Euler/collision ledger and coarse sphere cone/planarity
conditions. Neither case uses C5. Explicitly, if there are singular
branches, their A4/E6 counts u,v obey 2u+3v<=5. With t=3+2u+3v in
{5,6,7,8}, the unbounded cap-count equation is

    (30t-168)c9+(10t-42)z+14A+18B=32,
    c9>=0, c9+z>=1, A+z<=1, B<=1.

The four exact arguments in proof.md Case I show it has no solution.
Thus there is no actual-germ (3,7) record under C1--C4 and the root
compact-action producer. The final signed determinant C5 is unnecessary.
This is a removal of a load-bearing dependency, not a promotion of the
source producers. The archived signed-determinant proof remains a valid
independent conditional suffix and its numerical controls are preserved.

## 6. Explicit E8 certificate and controls

At H=2,e=19,a=3,b=5 the primitive source weights are (15,19), and target
weights are (114,190). Solving the two nonnegative monomial equations
15i+19j=114 and 15i+19j=190 gives respectively only (i,j)=(0,6) and
(0,10). Both coordinate polynomials would vanish on t=0. Hence there is
no such finite germ. This is stronger than merely failing a sufficient
criterion: it contradicts a necessary property of the alleged actual map.

The polynomial maps (t^6,t^10) with an unused s coordinate illustrate why
finiteness cannot be omitted from this argument. They are weighted
homogeneous in these weights but have a positive-dimensional zero fibre;
they do not satisfy the finite-germ or nonzero-Jacobian-divisor premises.
They are a control of that step only, not a counterexample to the theorem.

The genuine degree-four quotient control, smooth A4/E6 germs, and the
all-k fixed-cusp family pass FA. Replacing OR by AND rejects genuine
controls. Erasing FA retains the false-positive integral E8 data. Erasing
the collision restriction admits the local (3,7) resonance S=a+b, for
which neither the finite divisor table nor this consumer applies. These
are distinct mutation controls for the relevant bridges.

## 7. Source applicability, ownership, and the surviving frontier

The root owner's newer Part II Section 8 must be used for the actual
endpoint-to-H=alpha argument, not duplicated here. Its stated input is
Theorem QS in docs/ramification-controls-normalization-singularities.md.
QS is itself marked complete AUTHOR-PROOF, independent review pending.
Both texts explicitly retain the same finite normalization. Borisov's
primary Proposition 2.11 and Theorem 3.4 describe the linear finite arm
and cyclic quotient point; those statements alone are not a replacement
for the paired-axis/source-to-collar argument. We read their statements
and proofs, including PDF pages 7,11,12, during this continuation.

Consequently the archive's missing paired-source construction now has an
incoming author argument. The first review obligation is its composition
with the ACTUAL cap marking in actual-gluing/02,04,05, followed by the
compact-circle/extension argument recalled above. We neither label these
independently reviewed nor overwrite their owner's files. This theorem
can be explored conditionally on those author antecedents.

The universal residual is not just the excluded E8 row. It includes
other coprime (p,q), especially S=a+b resonance; finite branches with
several Puiseux pairs; nonprimitive/multi-piece infinity without a central
whole-exterior fibre; and arbitrary reducible complete divisors. The root
Part II P3-TERM bounds tail escape for fixed (3,q), but does not exclude
all its bounded records or bound q. FA is not asserted to finish those
classes. The universal T123 node and all four unrestricted inverse
identities remain OPEN.

No new external classification or novelty claim is made. Fresh review
must reconstruct the actual finite-germ weights, the OR divisibility,
the same-prime use of (2), and the exact consumer with C5 absent. The
checker certifies arithmetic and controls only, not these analytic or
source-topological implications.
