# Singleton boundary: exact target-logarithmic stabilizer

**AUTHOR-LEVEL — genuine narrowing / scoped no-go; independent review pending.**
Worker 5.1, consumer `W16_SCOPE_ASSEMBLY`, 26 September 2026.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The singleton boundary is fixed by actual pair-stabilizing automorphisms. It
cannot be invariant under both Keller derivations. More precisely, the target
polynomial vector fields whose lifts preserve the actual normalization are
**exactly the vector fields tangent to the singleton's target image curve**.
This characterizes the missing regularity premise; it does not exclude a
hypothetical singleton source. No finite coefficient prefix is extended.

## Carrier and established inputs

Keep one unchanged pair `P,Q in S=C[x,y]`, `J(P,Q)=kappa in C*`, literal
`R=C[P,Q]`, `K=Frac(R)`, `L=Frac(S)`, and its finite normalization `A` in
`L`. The reviewed source open is `X=Spec(S) subset Y=Spec(A)`. Assume its
**entire** complement is one prime divisor `M`, with prime ideal `p`.
Write `p intersect R=(h)`, where `h(P,Q)` is irreducible in the target
polynomial ring, and `a=v_M(h)` for the actual ramification index.
The residue degree is arbitrary and separable, not assumed one.

The reviewed Fitting theorem and its review prove that some actual missing
prime ramifies whenever the boundary is nonempty. Thus **here `a>1`**.
This is an inherited singleton specialization, not the new result.
The reviewed derivation lattice already gives the regularity defect `a-1`;
its newer intrinsic-defect continuation retains a compatible denominator
and does not remove it. The faithful-descent theorem is already valid for
every boundary count; repeating injectivity would add nothing.

Use `delta_P=kappa^(-1)J(-,Q)` and `delta_Q=kappa^(-1)J(P,-)`. They preserve
`S` and lift the two coordinate derivations of `R` to `L`. All following
coefficients `b,c` lie in **literal `R`**, not arbitrary `A` or `S`.

## Exact theorem

For `D0=b partial_P+c partial_Q` on `R`, let
`D=b delta_P+c delta_Q` be its unique lift to `L`. Then

```text
D(A) subset A
    iff D(A) subset A and D(p) subset p
    iff D0(h) in hR.                                      (1)
```

Consequently evaluation on `(P,Q)` identifies the target-defined derivations
preserving `A` with the module

```text
Der_C(R)(-log h) = {(b,c) in R^2 : b*h_P+c*h_Q in (h)}.     (2)
```

This is an exact global characterization, not just a necessary pole bound.
It is deliberately restricted to target coefficients. The reviewed lattice
for arbitrary `A`-coefficients contains additional source-dependent data.

**Proof.** At the generic point of the image curve choose a target parameter
`z` such that `dh,dz` are independent. Its differential determinant relative
to `dP,dQ` is a unit there. In compatible completions of the actual DVRs,

```text
O_target=F[[h]],       O_M=E[[t]],       h=u*t^a,
E/F finite separable, u a unit.
```

Take coefficient fields algebraic over `C(z)`. The extended `partial_h`
kills `E`, and `partial_z` induces its separable residue derivation. Direct
differentiation of `h=u*t^a`, with `u_t` regular, gives

```text
partial_h(t) = t^(1-a)/(a*u+t*u_t),
partial_z(t) = -t*u_z/(a*u+t*u_t) in t*O_M.                 (3)
```

The denominator is a unit since `a!=0` in characteristic zero. Decompose
`D=D0(h) partial_h+D0(z) partial_z`; both coefficients are regular at `M`.
If `D0(h)` is not divisible by `h`, it is a target-DVR unit, hence a unit
at `M`. Formula (3) gives **`v_M(D(t))=1-a<0`**: the other term has order
at least one and cannot cancel it. Thus `D` does not preserve this DVR.
The same failure occurs on `A`: take an element of `p` of valuation one,
whose existence follows from `p A_p=t A_p`. Its normal leading derivative
has order `1-a` and its tangential derivative cannot cancel it.

If `D0(h)` is divisible by `h`, its valuation is at least `a`; (3) gives
`D(t) in t O_M`. The residue coefficients also differentiate regularly, so
`D(O_M) subset O_M` and `D(t O_M) subset t O_M`. These conclusions descend
from completion. Every other height-one point of `Y` lies in `X`, where
the unchanged exact source Jacobian makes `D` regular. For every `f in A`,
therefore, `D(f)` belongs to every height-one localization of `A`; normality
gives `D(f) in A`. Applying the same argument to `f in p` also retains its
positive `M`-valuation, so `D(f) in p`. This proves (1). In particular,
isolated quotient points do not leave an extra gap in this function-based
derivation-extension test. No global smoothness is assumed. QED.

## What this says about the proposed stabilizer

For an actual source automorphism `phi` preserving `R`, monic equations
show `phi(A)=A`. It preserves `X`, hence the unique `M`, and its induced
target automorphism preserves `(h)`. The reviewed faithful restriction map
therefore embeds this group into `Aut_C(R,(h))`. No surjectivity is asserted.

But the two Keller derivations are not thereby infinitesimal generators of
that group. Equation (1) says they would require respectively
`h_P in (h)` and `h_Q in (h)`. Total degree in characteristic zero makes
each divisibility equivalent to the corresponding derivative being zero.
Both would make nonconstant `h` constant, a contradiction. More sharply:

* `delta_P` preserves `A` exactly when `h` is a scalar multiple of `Q-c0`;
  `delta_Q` preserves `A` exactly when it is a multiple of `P-c0`.
* A nonzero constant combination `b delta_P+c delta_Q` preserves `A`
  exactly when `h` is an affine linear equation constant in that direction.
  Indeed an invertible linear target change turns this derivative into
  `partial_U`; irreducibility of `h in C[V]` then makes `h` linear.
* Thus if the actual image curve is nonlinear, **every nonzero constant
  target direction has exact pole order `a-1` at `M`**. No assertion here
  excludes the affine-line image case; even there both coordinate lifts
  cannot be regular simultaneously.

Tangency would also give an immediate independent contradiction by
contracting the preserved ideal `p` to `(h)`: both target partials cannot
preserve a nonzero proper principal prime of `C[P,Q]`. This is the surviving
conditional suffix. The missing premise is actual boundary-preserving
regular lifts, not faithfulness of a permutation action on one object.

## Hostile controls and the failed formal-flow repair

For the finite-cover control `P=t^a+z^2, Q=z`, the image equation is
`h=P-Q^2`, and the two lifts are

```text
delta_P = t^(1-a)/a * partial_t,
delta_Q = partial_z - 2*z*t^(1-a)/a * partial_t.
```

The tangent target field `2Q partial_P+partial_Q` lifts to `partial_z`,
whereas adding `partial_P` immediately restores the pole. The field
`h partial_P` lifts to `(t/a) partial_t`. For `a=1` both coordinate lifts
are regular but not both tangent: this refutes dropping the inherited
ramification premise from (1). Marking only `t=0` makes the complement
`G_m x A^1`, not the required source `A^2`. This is no Keller counterexample.

The separate rational coordinates `x=t^-1,y=t^(a+1)z` give `J_xy(P,Q)=-a`,
but `P=x^-a+x^(2a+2)y^2` is not polynomial on the retained line `x=0`.
Thus retaining a constant rational Jacobian does not repair that adapter.
The capsule's smooth affine-plane-open control
`C[X,Z,W]/(XW-Z(1-Z)) subset C[x,y]` has a singleton boundary and a
nonregular lift `partial_x`, but fails `R subset A` for `P=x,Q=y`.
These controls remain separate; none is spliced into an actual source.

A formal-flow argument does not supply the missing regularity either.
Already for `R_*=C[h,z] subset A_*=C[t,z]`, `h=t^a`, `a>1`, the formal lift
of target translation sends

```text
t -> (t^a+s)^(1/a)
   = sum_(n>=0) binom(1/a,n)*t^(1-a*n)*s^n.
```

It is integral over `R_*[[s]]` in the larger field-coefficient series ring,
but is not in `A_*[[s]]`. Every displayed binomial coefficient is nonzero,
and their `t`-valuations are unbounded below. Integrality after a formal
translation therefore does not show that the *fixed* normalization family
is preserved. This exact all-order control blocks that repair without a
finite-cutoff claim. As before, this finite cover is not a Keller source.

`verify_controls.py` independently inverts the finite-map differential
matrix for `a=1,2,3,5` and residue degrees `f=1,2`, including tangent,
transverse, and deliberately mutated fields. **48 exact local cases pass**;
the separate rational Jacobian control also passes. These checks audit the
formulas, not the universal theorem or source existence. Reproduce with
`timeout 120s python3 verify_controls.py` from this result directory.

## Transfer, first gap, and next action

The proof supplies a uniform cross-profile identity. For an arbitrary
complete boundary, let `H_ram` be the squarefree product of target image
equations that have at least one **ramified missing** prime above them, and
`H_all` the product of all missing-prime image equations. Repeated images
appear once. For target-polynomial `D0` and its actual-source lift `D`,

```text
D(A) subset A  iff  D0(H_ram) in (H_ram),
D(A) subset A and every missing p_i is preserved
                 iff  D0(H_all) in (H_all).
```

For an unramified missing prime, the local computation gives regularity
automatically but tangency still requires `D0(h_i) in (h_i)`. Normality
glues exactly as above. The empty product is one. This explains precisely
why fixed does not mean retained and why `r=1` does not create new vector
fields. These identities compress the target-defined portion of the full
derivation lattice; they do not prove a common exclusion.

All statements are in the original `L`, including arbitrary admitted
`q>1`. No Kummer field, cover derivation, selected endpoint, or finite row
system replaces the source. The full polynomial pair, nonzero Jacobian,
retained divisors, and every boundary point stay in the hypotheses.

**First unresolved implication:** source polynomiality plus a singleton
boundary has not been shown to force any extra target symmetry, or any
condition on the actual image curve `h=0` incompatible with its logarithmic
derivations. A finite group fixing `M` gives neither Keller flow.

**Strongest next discriminator:** for a proposed actual-source symmetry,
compute its target generator `D0` and test the exact polynomial remainder
`D0(h) mod h`. A nonzero remainder, together with an independent proof
that the symmetry acts on the actual normalization, would contradict (1).
Producing that symmetry from the same source is the missing input; choosing
a transverse target translation does not produce its source action.

**Change to next action:** retire singleton permutation/faithfulness as an
exclusion mechanism. Any continuation must supply that new source symmetry
or a new restriction on the actual target image curve. Merely proving more
denominator identities or redoing the regular lattice is dominated by the
reviewed results. No `r>=2`, `A=S`, reciprocal integrality, affine-line image
exclusion, or JC2 conclusion is claimed. Fresh Astra xhigh review is required
before promotion; this worker neither reviews itself nor promotes state.

## Exact evidence and provenance

The sibling `provenance.json` hashes the result, exact control script, and
the current input files, records the base commit and base-relative input
patch digest, and freezes a reproducible result/control patch digest.
Load-bearing reviewed inputs: `pair-stabilizer/result.md` and its review;
`derivation-boundary-lattice/result.md` and its review;
`ramification-fitting-ideal/result.md` and its review;
`integral-generator-derivative-continuation-20260925/addendum.md` and its
review; and `multichart-gluing-20260925/result.md` and its review. The manifest
also pins the newest intrinsic-defect and two-prime/lower-row continuations
read to avoid repeating completed work. No external theorem was added.
