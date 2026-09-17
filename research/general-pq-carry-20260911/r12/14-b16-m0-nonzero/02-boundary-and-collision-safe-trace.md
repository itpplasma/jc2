# R12-14: affine boundary closure and collision-safe q-trace

Decision: FOLLOW THROUGH on the remaining affine all-d obstruction.
Status: AUTHOR PROOF.  This note closes the apparent projective boundary as a source issue and extracts a new finite-algebra trace consequence of the exact q-root differential identity.  It does **not** yet prove affine source emptiness.

Fix an integer `d>=5` and one retained paired source datum `(lambda,xi)`.  Put

    b=xi^2 != 0,   m=q(0) != 0,
    q=m+q2*y^2+...+q_(d-1)*y^(d-1)+y^d,
    A=-m^2/4+b*y-3*b*y^2+...+lambda*y^(2d).

All statements below refer to the complete corrected scalar source equation `E=0` of R10-10 note 02.

## 1. The chi-infinity / mixed weighted boundary is not an actual source stratum

R10-10 note 03 proves scheme-theoretically that after imposing the actual source value

    b=b0=xi^2,  c=-3*b0,

the weighted quotient is the literal source slice `S`, with coordinate

    M=m_bar

and

    chi=M^(2d-1)/b0^d.

The same note proves `O(S)` finite over `K_d[M]`, hence finite over `K_d[chi]`.  Every actual source tuple has finite `M` and therefore finite `chi`.  Any point added by a projective compactification lies over `M=infinity`, equivalently `chi=infinity`, and is outside the affine source chart.

Therefore the apparent `b=c=0` weighted/projective escape occurring before the source slice is **not** an additional `m!=0` B16 source fibre.  No pure-axis boundary lemma is needed for this conclusion, and no affine emptiness is inferred from compactness.  The remaining B16 `m!=0` obligation is exactly the affine finite algebra of R10-10 note 03, equation (8).

This corrects the conservative R12 startup packet, which still listed the mixed projective boundary as open.

## 2. Exact q-root Riccati identity

R10-10 note 13 proves in the finite algebra

    Tq = K[y]/(q)

that `A` and `y` are units and, for the specified rational representative

    X=A/(b*y),

one has

    2*y*X*X' - X^2 + X + 3*y = 0                       (1)

in `Tq`.  Here `X'` means the ordinary derivative of the displayed rational representative before reduction.  Thus (1) is meaningful even when `q` is nonreduced; no derivation on the quotient algebra is being asserted.

## 3. Collision-safe reciprocal trace

Because the marked source has no linear term in `q`,

    q'(0)=0,

while `q(0)=m` is a unit.  Hence multiplication by `y` is invertible on `Tq`, and

    Tr_Tq(y^(-1)) = -q'(0)/q(0) = 0.                    (2)

Proof.  After any algebraic closure, the trace of multiplication by `y^(-1)` is the sum of the reciprocal roots of the monic polynomial `q`, counted with algebraic multiplicity.  That sum is `-q'(0)/q(0)`.  Trace and the displayed rational expression commute with base change, so (2) holds before passage to the closure and also on nonreduced fibres.  Equivalently, (2) follows directly from the companion matrix of `q`.

## 4. New all-multiplicity trace identity

Divide (1) by the unit `y*X` in `Tq`:

    2*X' - X/y + 1/y + 3/X = 0.                         (3)

Taking the ordinary multiplication trace and using (2) gives

    2*Tr_Tq(X') = Tr_Tq(X/y) - 3*Tr_Tq(X^(-1)).          (4)

Substituting `X=A/(b*y)` yields the equivalent polynomial/rational identity

    2*Tr_Tq(A'/y)
      - 3*Tr_Tq(A/y^2)
      + 3*b^2*Tr_Tq(y/A) = 0.                            (5)

Every denominator in (3)--(5) is a proved unit on `Tq`: `m!=0` gives `y` a unit and R10-10 note 04 gives `gcd(A,q)=1`.  Consequently (4)--(5) retain repeated q-roots, collision strata, and nilpotent structure.  No `q'`, discriminant, or root separation has been inverted.

For a reduced control fibre with q-roots `r_i`, (4) reads

    2 sum_i X'(r_i)
      = sum_i X(r_i)/r_i - 3 sum_i 1/X(r_i),

but the finite-algebra trace formulation (4) is the theorem; the pointwise formula is only a check.

## 5. Status and next consumer

The projective/mixed boundary is now CLOSED as a source issue.  The sole remaining theorem for this lane is affine:

> show that the complete source algebra localized at `m` is zero for every `d>=5` and each paired `(lambda,xi)`.

Identity (5) is genuinely on the q-factor, not the A-factor where the previous norm construction collapses to the quartic coordinate.  A terminal continuation must evaluate or constrain the three traces in (5) using the exact degree/marked data and the quartic/differential cofactor structure.  Merely restating (5), or taking another A-side norm, is not closure.
