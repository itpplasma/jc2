# R8 CI: audit of the GGV 2014 monicity mechanism

**Purpose and evidence.** This note is a literature applicability audit, not a
new proof of CI. Primary source: J.A. Guccione, J.J. Guccione, C. Valqui,
*A system of polynomial equations related to the Jacobian Conjecture*,
arXiv:1406.0886v3 (2024 revision of the 2014 paper), especially Theorem 2.3,
Corollary 2.4 and Lemma 3.1. The statements below distinguish what can be
imported from what would be circular in the present residual problem.

## 1. What the source actually proves

For their system `S(n,m,(lambda_i),F_(1-n))`, Theorem 2.3 proves invertibility
of the Jacobian matrix at a solution under an explicit Bezout identity

    A P' + B Q' = 1.

Corollary 2.4 then extends scalars to an algebraic closure of the fraction
field and invokes the Jacobian criterion: the solution variety is
zero-dimensional, hence finite.

For the homogeneous system, Lemma 3.1 uses that FINITENESS as follows. For a
coordinate `Z_(-k)`, take the finite set of its values on all solutions and
form the monic polynomial having those values as roots. A power of that
polynomial lies in the extended ideal by Nullstellensatz. The proof descends
from the finite extension, expands coefficients in `K((Y^-1))`, and takes one
weighted-homogeneous component. The result is a polynomial in

    K[Y,Z_(-k)] intersect I^(h)

whose leading term is a pure power of `Z_(-k)`.

Thus the paper contains a genuine general recipe

    finite solution set + grading  =>  monic coordinate eliminants.          (1)

It is not a direct coefficient-by-coefficient triangularity theorem.

## 2. Why importing Lemma 3.1 directly would be circular here

For the R8 prefix, the target is precisely that

    J_d=(R_(2d),...,R_(3d-2))

has origin support, hence finite colength. Applying (1) to J_d would first
require proving that its solution set (or an appropriate normalized projective
slice) is finite. That is already essentially the missing CI support theorem.
Therefore the implication

    'GGV Lemma 3.1 gives q_r^N + lower terms in J_d'

without a separately proved finite-solution hypothesis is FORBIDDEN as
circular.

Weighted homogeneity makes the issue sharper: any nonzero solution of J_d
comes with its C* weighted orbit. Hence the affine zero set cannot be finite
unless it is the origin. The ordinary Jacobian of the homogeneous rows also
has the Euler scaling vector in its kernel at every nonzero zero. So the
source's nonsingular-affine-solution argument cannot be copied verbatim.

## 3. The non-circular core that is usable

The committed R8 norm-support theorem provides a replacement for the first
half of Lemma 3.1. For a monic finite-free cover U/B and the remaining actual
rows f_i, define

    N(T;q)=det(sum T_i M_(f_i)),
    C=(coefficients in T).

Then

    Supp_B(U/(f_i))=V(C).

If one proves independently that a scalar polynomial

    g_r=u_r q_r^N + G(q_1,...,q_(r-1))

belongs to the remaining-row ideal in U, certificate transfer gives
`g_r in radical(C)`. Conversely, if a norm coefficient itself has this
triangular form, no Nullstellensatz/finiteness bootstrap is needed.

This is the correct analogue of the OUTPUT of GGV Lemma 3.1 while avoiding
its circular INPUT.

## 4. A second potentially useful source idea

Theorem 2.3 identifies tangent vectors to their coefficient system with
truncated Laurent variations and kills them using a Bezout identity for
`P',Q'`. For our weighted-homogeneous prefix the full affine Jacobian cannot
be invertible at a nonzero zero because the Euler vector is always present.
A viable adaptation would therefore have to work on a normalized chart
`q_r=1`, quotient the Euler direction, and prove the augmented Jacobian

    Jac(R_(2d),...,R_(3d-2), q_r-1)

has maximal possible rank on that chart. This would prove the projective zero
set is reduced and zero-dimensional, but NOT empty. An additional invariant
or norm coefficient would still be needed to exclude the finitely many
points. Therefore this tangent route is a fallback, not the primary closure.

## 5. Provenance and recommendation

Primary-source facts used above:

- GGV14 Theorem 2.3: invertible Jacobian under `AP'+BQ'=1`;
- Corollary 2.4: finite solution set over an integral domain after scalar
  extension and the Jacobian criterion;
- Lemma 3.1: from that finite set, Nullstellensatz plus weighted-homogeneous
  extraction produces a polynomial in `K[Y,Z_(-k)] cap I^(h)` with pure-power
  leading term.

The recommended R8 use is methodological only: aim directly for the monic
coordinate OUTPUT using actual residual identities or norm coefficients. Do
not cite GGV14 as having proved finite colength of our corrected normalized
GGV prefix; it has not.

**First gap unchanged:** mixed low-coordinate support. The new quartic-pivot
note closes the scalar pure-mode coefficient throughout the next strip; a
polynomial mixed-tail/norm argument is still required.
