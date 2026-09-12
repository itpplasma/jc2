# Two-ended endpoint regularity does not annihilate Kummer characters

12 September 2026. EXACT HOSTILE CONTROL; disjoint evidence, not an
authoritative-frontier update. Original unrestricted JC2 remains OPEN.

## 1. Frozen claim under attack

The shortcut under test is:

> source covariance and regularity of a retained Kummer tail at both proper-
> power endpoint fibres force every nontrivial Kummer projector to vanish.

This is weaker than the exact annihilation hypothesis in
`full-kummer-stabilizer-descent.md`, which requires the projector itself to be
regular at every affine divisor as well as at both endpoint fibres.

## 2. Exact family

Let

    N >= 2,   d >= 1,   M > d,   a in C with a != 0 and a^(Nd)+1 != 0,

and take the Kummer curve

    C: Y^N = x^(Nd)+1,

with deck action `sigma(Y)=zeta*Y`, `sigma(x)=x`, where `zeta` is a primitive
`N`th root of unity. Define

    R_(M,a) = Y/(x-a)^M.                         (1)

At every point over `x=0`, use the local branch

    Y = omega*(1+x^(Nd))^(1/N),  omega^N=1.

Since `a != 0` in the concrete choice below, `x-a` is a unit there and
`R_(M,a)` is regular at the complete zero fibre.

At every point over infinity, put `u=x^(-1)` and use

    Y = omega*u^(-d)*(1+u^(Nd))^(1/N).

Then exactly

    R_(M,a) = omega*u^(M-d)*(1+u^(Nd))^(1/N)*(1-a*u)^(-M).   (2)

Thus it is regular, in fact zero, at every infinity point because `M>d`.
This is a genuine negative Laurent tail at infinity: its leading power is
`x^(d-M)`.

The source lift `x=z^beta -> x`, `Y -> Y` fixes `R_(M,a)`, for every source
root action on `z`; it therefore supplies source covariance without mixing the
source and Kummer actions.

## 3. Nontrivial projector and the unavoidable affine pole

The deck action gives

    sigma^k(R_(M,a)) = zeta^k R_(M,a),

so the exact projectors are

    Pi_j(R_(M,a)) = R_(M,a),  j == 1 (mod N),
                       0,     otherwise.              (3)

In particular the forbidden character survives both endpoint fibres and all
source tests. But `x=a` is an affine divisor and, because `a^(Nd)+1 != 0`,
every point over it has `Y != 0`; hence `R_(M,a)` has a pole of order `M` at
each such point.

This is not removable by taking `M` large. The family exists for every
`M>d`, and its affine pole order can be chosen to fit any prescribed budget
at least `d+1`; the endpoint data alone never sees this divisor.

## 4. Keller-compatible embedding of the control

Take the genuine plane automorphism

    A=x,   B=y,

so `J(A,B)=1` and the four polynomial inverse identities hold with inverse
`x=A`, `y=B`. On the auxiliary Kummer extension put

    T=B+R_(M,a)=y+R_(M,a).

Because `R_(M,a)` is independent of `y`,

    J(A,T)=1.                                      (4)

Nevertheless `T` is not in `Frac(C[x,y])`: the Kummer extension has degree
`N` (the radicand has simple zeros), and (3) gives a nontrivial deck action on
`T-B`. Thus even a genuine polynomial Keller base, the same Jacobian, complete
two-ended regularity of the nontrivial tail, and source covariance do not
construct original-plane field membership.

The Kummer cover remains auxiliary; this is not a plane Keller counterexample
and not a Magnus realization.

## 5. Positive theorem and exact first gap

There is an exact uniform theorem, but its hypothesis is precisely the missing
one. Let `Cbar` be a proper normal geometrically integral model over the
source-invariant
coefficient field `K`. If for every `j != 0`

    Pi_j(T) is regular at every point of Cbar,                 (5)

then properness gives `Pi_j(T) in K`; the Kummer action fixes `K`, while
`sigma(Pi_j(T))=zeta^j Pi_j(T)`, so `Pi_j(T)=0`.

The countercontrol shows that replacing (5) by “regular at both endpoint
fibres” is invalid. The first unsupported bridge in the JC2 route is therefore
not the final projector argument. It is proving that the exact complete
`T=B+S_-` has no affine Kummer/source-character poles (and identifying it in
the relevant rational field) while retaining singular and zero-resultant
components.

## 6. Scope and falsifier

The control falsifies only the implication

    two endpoint regularity + source covariance
      => nontrivial Kummer projectors vanish.

It does not falsify the stronger all-divisor pole-budget criterion, because its
affine pole is deliberately retained. A route that proves affine regularity of
the exact projector, not merely of one endpoint expansion, defeats this
control. No endpoint symbols, finite Laurent prefix, source-character
annihilator, or Keller identities alone supply that proof.

Replay:

    check_two_ended_endpoint_regularity_countercontrol.py
