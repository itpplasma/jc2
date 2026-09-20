# Luna review: A0-14 multiplier rigidity and differential idealizers

20 September 2026. **PASS WITH SCOPE.** Fresh review of
`14-multiplier-rigidity-and-differential-idealizers.md` at current main
`139136ab`.

The multiplier theorem is valid under its explicit hypotheses
`1 in W`, `W` stable under both target derivatives, and `Tr(W) subset A`.
If `R(W)={b:bW subset W}`, then powers of `b` and Newton identities make
`R(W)` integral over `A`; the finite differential-algebra/Fitting argument,
unit discriminant, and connected finite-etale conclusion give `R(W)=A`.
The source intersection `B intersect K=A` is also correct, including the
`mu=1` edge. The PBW normal form and iterated commutator recovery prove the
finite-order differential-operator statement conditionally for the listed
modules. The controls correctly retain tame ramification, nonreduced and
localized cases, and automorphisms.

## First unsupported bridge

The proposed application never proves the required preservation:

```text
E(W) subset W  (or radial-contraction preservation)
```

Thus multiplier/differential rigidity is a no-go theorem for a class of
possible annihilators, not an A0 annihilation theorem. It does not prove
`H=Hsat`, trace regularity, A0 closure, or JC2. The cited
`Tr(Hsat)=A` input remains conditional on A0-04/05.

**Status:** independent pass with scope; useful obstruction to unproved source
multipliers, with the preservation bridge still red.
