# U21-02: two rational exceptional-parameter source compositions

21 September 2026. AUTHOR-PROOF / exact algebra; no independent review of
this packet. This is a bounded source-composition packet for the two
rational values in U21-02. It is not a JC2 proof and does not close the
universal special-infinity producer.

## EXACT TARGET

Fix the polynomial family over Q:

    p(s) = s^4 - s^6
    q_delta(s) = q0(s) + delta (s^3 - 2s)
    q0(s) = s^9 - (3/2)s^7 + (3/8)s^5 + (19/64)s^3 - (3/32)s.

For the two rational exceptional parameters establish these exact,
source-labelled alternatives.

1. At delta = 5/64, the map s -> (p(s),q_delta(s)) is finite birational,
   and its whole normalization fibre over p = 0, namely s = 0, 1, -1
   (with multiplicity four at s = 0 retained in the p-fibre), maps to the
   one target point (0,0). Therefore, if its reduced irreducible image were
   the COMPLETE nonproper divisor of an actual plane Keller map of degree
   mu > 1, the independently reviewed C/267 one-fibre source exclusion
   contradicts that realization. C/267 is used at its stated multibranch
   scope.

2. At delta = 31/1728, the map is finite birational; the only
   normalization parameters at which the branch is intrinsically
   non-immersed are s = +/-sqrt(2/3), and both map to y* = (4/27,0).
   The remaining normalization branches are immersed (they may still meet
   other branches at smooth-branch target nodes). Under the actual complete
   irreducible source hypotheses, let d be the generic retained degree,
   e = mu-d > 0, b_z the analytic branch count, n_z = |F^(-1)(z)|, and

       Delta_z = mu - b_z e - n_z.

   The reviewed source-Euler ledger gives

       e + sum_z Delta_z = mu - 1,
       n_y* = 1 - e + sum_(z != y*) Delta_z,                 (SC)

   because b_y* = 2. If every other finite defect vanishes, (SC) becomes
   n_y* = 1-e, so e >= 2 is impossible and the only surviving ledger value
   is e = 1, n_y* = 0. The all-other-defects-zero clause is author-level and
   remains a review obligation; it is not imported from C/267.

The first branch is an unconditional composition into a reviewed consumer at
the exact actual-source scope. The second is an exact algebraic reduction to
a conditional single-centre defect consumer, not an unconditional exclusion.

## FIRST UNSUPPORTED BRIDGE

For 5/64, no new topological bridge is asserted: the only application step
is the reviewed C/267 theorem, whose review explicitly includes a critical,
multibranch collapsed fibre and requires complete irreducible A1-normalized
support and finite birational parametrization.

For 31/1728, the first unsupported bridge is:

    all finite target values other than y* have smooth branches
        => Delta_z = 0 for every z != y*.

Immersion of each normalization branch does not itself prove this source
defect vanishing. The T123 higher-singularity packet's all-smooth-branch
defect calculation (sections 4--5 of
research/frontier-parallel-20260921/T123/higher-singularities/
01-local-branch-budget.md) and the corresponding C/287 section-5 extension
are author-level; the C/288 review of C/287 did not review that suffix. This
is the exact bridge that must be reviewed before the 31/1728 branch can be
promoted.

## FALSIFICATION PHASE

The tempting stronger claim that C/267 handles both rational values is false
at the source-composition level. At 31/1728,

    q(1) = 13/216,       q(-1) = -13/216,

so the p = 0 fibre is not collapsed. C/267's one-point-fibre hypothesis
therefore cannot be substituted for the 31/1728 defect argument.

The tempting stronger claim that the derivative gcd identifies the only
finite singular target value is also unsupported. At 31/1728, the roots of
24s^4 - 4s^2 - 7 occur in pairs {s,-s} with q(s)=0 and p(s)=p(-s), while
p'(s) != 0 there. They are smooth-branch collision controls, not additional
intrinsically singular branches. Deleting all other Delta_z from the
derivative calculation is invalid without the separate smooth-branch defect
lemma.

Deliberate parameter mutations in the exact oracle reinforce both boundaries:

* changing 5/64 to 3/32 makes q(1) = -1/64 and q(-1) = 1/64, breaking the
  full p = 0 collapse;
* changing 31/1728 to 1/54 gives q modulo (3s^2-2) equal to -s/1296,
  so the two non-immersive branches no longer meet at (4/27,0).

These controls mutate the exceptional premise itself; they are not proposed
Keller examples.

## 1. Common finite-birationality certificate

The map is finite for every displayed delta: s is integral over C[p], since
it satisfies the monic equation

    S^6 - S^4 + p = 0.

Because C[p] is contained in C[p,q_delta], which is contained in C[s], the
same finite generators show that C[s] is finite over the image coordinate
ring. To test the function-field degree without assuming a normal form, set

    H_p(T,s) = (p(T)-p(s))/(T-s),
    H_q(T,s) = (q_delta(T)-q_delta(s))/(T-s).

Exact Euclidean gcd over Q(s)[T] gives, for both delta = 5/64 and delta =
31/1728,

    gcd_Q(s)[T](p(T)-p(s), q_delta(T)-q_delta(s)) = T-s,
    gcd_Q(s)[T](H_p,H_q) = 1.                         (1.1)

The post-diagonal resultants in the same variable order are nonzero:

    Res_T(H_p,H_q) at 5/64
      = s^2(s-1)^2(s+1)^2(3s^2-2)^2
        (8s^6-4s^4-s^2+2)(25s^8-10s^6-11s^4+8s^2+4)/32768.

    Res_T(H_p,H_q) at 31/1728
      = (3s^2-2)^6(24s^4-4s^2-7)
        (77841s^8-44361s^6-32751s^4+19551s^2+8281)
        /470184984576.                                  (1.2)

For a finite polynomial parametrization, the degree of the generic map to
the image is the degree of this collision gcd. Hence (1.1) proves degree
one; the image normalization is A1_s, and both displayed maps are finite
birational parametrizations. The exact oracle
check_rational_exceptions.py independently computes both gcds and both
resultants rather than trusting the factorizations below.

## 2. The 5/64 collapsed fibre and C/267 composition

Direct factorization gives

    q_delta(s) at delta=5/64 = s(s-1)(s+1)(8s^6-4s^4-s^2+2)/8,
    p(s)     = -s^4(s-1)(s+1).                         (2.1)

The set-theoretic p = 0 normalization fibre is {0,1,-1}, and (2.1) gives
q_delta(0) = q_delta(1) = q_delta(-1) = 0 at delta=5/64. Thus every point of that finite
fibre maps to (0,0). The root at s = 0 has p-multiplicity four; it is not
legitimate to replace the normalization fibre by three simple points, but
the conclusion is a one-target-point fibre in either scheme-aware or
set-theoretic reading.

Now suppose the reduced irreducible image at delta=5/64 were the complete nonproper
divisor of an actual polynomial Keller map with mu > 1. The finite-birational
calculation supplies C/267's A1 normalization and parametrization
hypotheses. C/267 section 1 proves local nontransitivity at EVERY point,
including multibranch values, from the actual retained/missing source
interface. Its section 2 proves that a finite projection fibre supported at
one affine target point has a based local group surjecting onto the full
complement group, even when the fibre is critical and contains several
normalization points or singular branches. A transitive actual source cover
of degree mu > 1 would then be both locally nontransitive and generated by
that local image, a contradiction. Therefore this exact family member is
excluded at the reviewed C/267 scope.

This conclusion is not componentwise: it requires that this irreducible
curve be the complete reduced nonproper support of the actual Keller map.
It also does not invoke the author-level aligned-core theorem in final
assembly 02-multibranch-consumer.md.

## 3. The 31/1728 intrinsic branches

At the second rational value,

    q_delta(s) at delta=31/1728 = s(3s^2-2)^2(24s^4-4s^2-7)/216, (3.1)

and

    p'(s) = -2s^3(3s^2-2),
    q'_delta(s) at delta=31/1728 = (3s^2-2)(648s^6-324s^4-81s^2+14)/216,
    gcd_Q[s](p'(s),q'_delta(s)) is associated to 3s^2-2,
    q'_delta(0) at delta=31/1728 = -7/54.                (3.2)

Thus the only common derivative zeros are s = +/-a, a = sqrt(2/3). The
critical projection fibre is

    p(s)-4/27 = -(3s^2-2)^2(3s^2+1)/27.                  (3.3)

Reduction of (3.1) modulo the two quadratic factors gives

    q_delta = 0 modulo (3s^2-2) at delta=31/1728,
    q_delta = -s/8 modulo (3s^2+1) at delta=31/1728.      (3.4)

Therefore the two non-immersive parameters s = +/-a both map to

    y* = (p(a),q(a)) = (4/27,0),

while the other two points over p = 4/27, s = +/-i/sqrt(3), do not map to
y*. At s = 0, which is also a critical point of p, (3.2) shows q'(0) != 0.
At every other parameter p'(s) != 0 or the common derivative factor has
already been listed. Hence every other normalization branch is
smooth/immersed. This statement is branchwise; it does not say that the
image has no ordinary nodes. Indeed, the quartic factor in (3.1) has paired
roots s,-s with equal (p,q) and nonzero p', giving an explicit smooth-branch
collision control.

The p = 0 fibre is not collapsed here:

    q_delta(0) = 0,
    q_delta(1) = 13/216,
    q_delta(-1) = -13/216, at delta=31/1728.              (3.5)

This is why the C/267 one-fibre consumer cannot simply be reused.

## 4. Reconstruction of the single-centre defect formula

Assume, conditionally, that the finite-birational image in section 3 is the
complete irreducible nonproper divisor of an actual Keller map of degree
mu > 1. Let d be its generic retained degree and e = mu-d > 0. For each
finite singular value z, let b_z be the number of analytic branches and n_z
the number of actual source points over z. In the irreducible case the
reviewed C31/C126 bookkeeping uses

    Delta_z = b_z d - (b_z-1)mu - n_z
            = mu - b_z e - n_z >= 0.                     (4.1)

The reviewed C/287 ledger and its C/288 review give, for an A1 normalization,

    e + sum_(z in S) Delta_z = mu - 1.                    (4.2)

Solving (4.1) at a selected centre y, then substituting

    mu = 1 + e + Delta_y + sum_(z != y) Delta_z

from (4.2), gives the exact single-centre formula

    n_y = 1 - (b_y-1)e + sum_(z != y) Delta_z.             (4.3)

At y = y*, b_y = 2, so

    n_y* = 1 - e + sum_(z != y*) Delta_z.                  (4.4)

If a separately reviewed all-smooth-branch lemma proves Delta_z = 0 for
every z != y* in this actual source, then (4.4) reduces to n_y* = 1-e.
Since e is a positive integer and n_y is nonnegative, this forces e = 1
and n_y* = 0; in particular e >= 2 is impossible. With the currently
available evidence, (4.4), not the specialized negative conclusion, is the
promoted author candidate.

The exact remaining review is therefore narrow:

1. Reconstruct the all-smooth-branch Delta_z = 0 implication for the actual
   source, including ordinary self-collisions/tangencies of this particular
   curve, or compute the surviving Delta_z directly.
2. Verify that the actual complete-support and A1-normalization hypotheses
   used in (4.1)--(4.2) apply to this member.
3. Decide whether the surviving e = 1, n_y* = 0 ledger can feed a reviewed
   local-core/source-Euler consumer. C/267 alone does not do so.

The aligned-core proposal in
research/final-assembly-20260921/02-multibranch-consumer.md is explicitly
AUTHOR-PROOF. Its branch-comparison holonomy is an open bridge, so it cannot
be used to delete the sum in (4.4) or to promote this 31/1728 member.

## SCOPE, CONSUMERS, CONTROLS, RESIDUAL, NON-CLAIMS

Scope. The 5/64 branch is one exact finite-birational family member excluded
under the complete irreducible actual-source hypotheses of reviewed C/267.
The 31/1728 branch supplies one exact finite-birational member, one intrinsic
two-branch centre, and a conditional e >= 2 ledger exclusion if the
all-other-defects-zero premise is independently reviewed. Neither branch
closes a parameter family or the universal special-infinity producer.

Downstream consumers. C/267 is the reviewed consumer for 5/64, using its
direct monic fibre-to-local-to-global surjection and multibranch local
nontransitivity. The 31/1728 candidate consumes only the reviewed ledger
C/287--288 plus a still-author-level smooth-branch defect lemma; final
assembly 02-multibranch-consumer.md is a conditional context packet, not a
reviewed input.

Residual class. At 5/64, no member survives within the complete irreducible
finite-birational actual-source scope. At 31/1728, the exact residual is the
e = 1, n_y* = 0 case when all other defects are proved zero; without that
proof the residual is formula (4.4), with nonnegative
sum_(z != y*) Delta_z. All four complex exceptional values of AB4 and the
universal N-sheet source producer remain outside this packet.

Non-claims. No claim is made that a Keller map realizing either member
exists; no claim is made that the 31/1728 curve has no ordinary nodes; no
claim is made that all smooth-branch defects vanish; no claim of universal
R1/R2 coverage, AB4 endpoint attachment, or unrestricted JC2 is made. No
independent review, gate promotion, or topology certification is claimed for
the new composition.

## Frozen dependencies and review request

The packet was written against live main 12444d69 (refresh required again
immediately before integration). Principal dependency blobs at the freeze
preceding this packet were:

    C/267 author one-fibre source exclusion       f166aa1e198943cedc0a1bff183e0a5aa054465d
    C/267 Luna review                              721a66a19e4136996b14c0d12f7315cc60c3e074
    C/201 actual Keller interface                  6b172e8fac3217a752b022708681d8a88e5a352f
    C/202 actual Keller interface review           e6c763738a67c59bb47d75887cf32fa24b9e2dea
    C/251 unibranch saturation                     5f07ad10b490aa8f1f89288e69751ba2904ca7d9
    C/252 unibranch saturation review              104880861cb17facce59e1bc72abace149bca6ab
    C/287 ledger author                            0cdd83ccdd375743d361b5ec4d14ff4182b9513d
    C/288 ledger review                            db6f86eafde5aef79f1e3ad05f3a415339578f3e
    final assembly/02 multibranch author          d2c1b44cce259f9d54143b237c0545e953c7173b
    worker preamble                                7884479f8ad0d9e159b61f1ed820af4219a912ee
    research workflow                              341fecb4e85cdc7f918c6cd0f71cd2ceff6e64bd
    proof graph                                    a3c13beb4f750b650d20d24484fd6f2e646f2074
    PLAN                                           f26adf62b68494e34fa9a4efd0a0d3df1898cb3f
    idea ledger                                    66f470fec84af536fc5c9a4e66d8230db191f089

Fresh Luna review should reconstruct (i) the two finite-birational gcds and
exceptional factorizations, (ii) C/267's multibranch fibre composition at
5/64, (iii) the derivative/residue calculation and branch count at 31/1728,
and (iv) the exact scope of (4.3), especially the unreviewed all-smooth-
branch defect vanishing. The reviewer must not silently promote the
conditional e >= 2 conclusion.

## Final handoff

    LIVE SHA: 12444d69 (refresh before freeze/integration)
    TARGET: exact source compositions at delta=5/64 and delta=31/1728
    STATUS: AUTHOR-PROOF; exact algebra oracle passes; no independent review
    NEW RESULT: 5/64 has a finite-birational full p=0 collapse and is
      excluded by reviewed C/267 at multibranch scope. 31/1728 has exactly
      two non-immersive branches over (4/27,0), with the exact formula
      n_y = 1-e+sum_(z != y) Delta_z.
    FIRST OPEN IMPLICATION: all other smooth-branch target defects vanish
      for the actual source, and then the residual e=1,n_y=0 needs a source
      consumer.
    DOWNSTREAM CONSUMER: C/267 reviewed for 5/64; C/287--288 ledger plus an
      unreviewed smooth-branch lemma for 31/1728.
    EXACT CONTROLS: factorization/gcd/resultants; d5 and d31 parameter
      mutations; d31 quartic smooth-branch collision control; q(1), q(-1)
      at both values.
    RESIDUAL CLASS: 31/1728 formula (4.4), especially e=1,n_y=0 after any
      reviewed all-other-defects-zero result; all complex exceptional values
      and universal special-infinity geometry remain open.
    FILES: proof.md; check_rational_exceptions.py; receipt.txt
    COMMITS: none (coordinator owns authoritative checkpoint and push)
    REVIEW REQUEST: fresh Luna Max review of exact source applicability and
      the all-smooth-branch defect bridge; do not call this packet
      independently reviewed or promoted.
