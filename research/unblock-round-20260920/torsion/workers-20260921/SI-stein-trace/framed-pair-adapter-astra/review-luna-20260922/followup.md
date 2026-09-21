# Focused follow-up: framed-pair repair

22 September 2026.  This is a fresh audit of the exact uncommitted repair
to the Astra `proof.md`; it is not an audit of the earlier author bytes.  I
did not edit the author packet, `PLAN.md`, the proof graph, the route ledger,
or any status file.

## Freeze

```text
author commit: 274eacbfe89f0c255cde86f80eada70cec4f14e7
author proof SHA: eaa0cdc36daca28bc60d5849ace6a368e432c19ae87fe3aba66395050a3f5ca3
repair diff SHA:  8d9c29db33301142d1a7de8c1db3e40236daa4da557bc1c3a484ecfb279ddc26
```

The repair diff contains only the two requested changes: the relative metric
replacement in Section 1 and the common-resolution/positive-coefficient
argument in Section 2.  `git diff --check` passes.

## Verdict

```text
VERDICT: PASS
```

At the exact stated source/cap scope, the two gaps identified in the first
audit are repaired.  No unsupported load-bearing bridge remains in Claim F.
The result is still conditional on the supplied marked source/cap contract;
this follow-up does not promote that contract or extend it to special
infinity, singular normalization, higher residue degree, or multiple missing
primes.

## Repair 1: relative metric, not relative frame

The revised Section 1 now explicitly refuses to interpolate the finite `u`
frame with the infinity-collar frame.  It correctly notes that their
transition can live on an annulus and can have nonzero winding.

The replacement is valid.  On the finite patch, away from the SNC crossing,
the canonical section has the form `s_D=u e` for a local frame `e` of
`O(D)`.  Starting with the actual Hermitian metric fixed near the boundary,
multiply it by a positive smooth function which makes `||s_D||` equal to a
constant times `|u|` on the smaller `J` patch.  Set the multiplier to one on
the fixed boundary collar and interpolate its real logarithm.  The ratio is
positive and smooth (the factor `|u|` cancels the vanishing of `s_D`), so no
phase or winding is being extended.  This leaves the complex normal bundle,
the boundary transition, and the cap attaching slope unchanged.

The local product strip is only required over the contractible `J` patch;
there the honest `u` coordinate fixes the radial circle and its angular
orientation.  The nonzero transition winding, if present between `J` and the
infinity collar, remains encoded in the actual cap and is not silently
removed.  Relative radial isotopy of the resulting tubular neighborhoods is
therefore legitimate and preserves the cap data.  This is the exact repair
of the first audit's annular-winding objection.

## Repair 2: full-boundary positivity on the common resolution

The revised Section 2 supplies the missing source-resolution statement.  The
resolution is relative to `X`, and every boundary component has a
divisorial valuation with a pole in at least one of `x,y`.  If both
valuations were nonnegative, the valuation ring would contain
`C[x,y]` and give a center in `Spec C[x,y]=X`; uniqueness of centers on the
separated common model contradicts the center being the generic point of a
component of `E=Z\\X`.  Thus every boundary component maps into the source
line at infinity.

Consequently `j^*Z_0` has strictly positive order on every component of `E`,
and `j^{-1}(A2_source)=X`.  Since `p` is also an isomorphism on `X` and all
its centers lie in `D`, `p^{-1}(D)=E`; the pullback of the canonical section
of the full effective divisor `D` has positive order on every component,
including later exceptional curves.  Therefore both logarithmic exhaustions
have positive coefficients in every SNC chart.  This is exactly the input
needed for the simultaneous radial field.

The finite `J` patch remains untouched: the `h`-exponent argument gives a
nonzero homogeneous value after multiplying `[x:y:1]` by `u^h`, so no
resolution center is introduced there.

## Recheck of the remaining construction

With the two repairs in place:

* tangent radial fields at resolved marked ends and the prescribed
  `V_*=-|u| partial_(|u|)` on `J` can be covered so that every local field
  used on a marked end is tangent to that end; partition of unity preserves
  tangency and both strict positivity inequalities;
* the convex functions `G_s` have their complete zero-set family in one
  compact annulus, because both exhaustions diverge uniformly on `E` and are
  bounded above off a small boundary neighborhood;
* `dG_s(V)>0`, so the displayed time-dependent field is smooth near the
  entire zero-set family; a spatial cutoff equal to one there gives a
  complete ambient flow and the identity
  `partial_s G_s+dG_s(Z_s)=0` on every zero set;
* on `J`, the flow is radial with `c` and `arg u` fixed.  It therefore maps
  both marked fibre circles and the full normal strip/thickening, not just
  two unframed endpoint knots;
* embedded resolution retains every other end of both reduced algebraic
  closures as a distinct transverse labelled axis, and tangent fields carry
  all those intersections through the level family;
* the compactly supported flow is isotopic to the identity in the complex
  source, fixes the unbounded side, preserves boundary orientation, and
  preserves linking.  Passing from `u` to `t=1/u` reverses both component
  orientations and does not change their linking number.

Thus the conditional implication is now established:

```text
round-chart ordered pair
  -> actual ordered pair on S_R
  -> ordered pair of Theorem-S plumbing fibres on S_pl
  -> n_actual = w(beta_M)-q-e.
```

The Chern evaluation and chart identity remain consumers of the separately
reviewed trace packet, not consequences newly proved here.

## Scope and non-claims

The proof applies only when the actual source supplies the smooth
one-missing-prime marked cap, `M=A1` with one compactification end,
`Mbar=P1`, the full SNC boundary, and the reviewed local cyclic-cover chart
which is biholomorphic on the selected tube.  It does not construct those
objects for an arbitrary special/nonprimitive infinity source.  It does not
compute Bridge B's branched-cover value `n+e`, prove universal source
coverage, or settle JC2.

```text
CONDITIONAL REVIEWED SCOPE:
  smooth residue-one one-prime marked source/cap contract, with the actual
  finite normalization and full source boundary

PROMOTABLE CONTENT OF THIS FOLLOW-UP:
  the framed ordered-pair transfer of Claim F at that scope

NON-CLAIMS:
  no special-infinity cap entrance, no Bridge-B computation, no singular,
  higher-residue, or multi-prime extension, and no JC2 conclusion

REOPENING CONDITION:
  a change to the source/cap hypotheses, the local chart, or either repaired
  construction; then review the changed exact bytes again.
```
