# The named degree-eleven R4 carrier misses the special-infinity R6 entrance

**Disposition: scoped adapter no-go; other R6 branches remain open.** Use the
reviewed conditional R4 two-output carrier with support `D union D'` and
missing primes `(e,f)=(3,2)` over `D` and `(2,1)` over `D'`.

The reviewed CAP-SI scope audit is a marked-cap **entrance**, not a source
exclusion. It assumes SP1 and SP3 on the same carrier: one smooth reduced
missing prime `M ~= A1`, with residue degree one, plus the stated
compactification and marked-cap inputs. The degree-eleven R4 carrier has
two missing primes and one has residue degree two, so it fails SP1/SP3
before the cap can be consumed. CAP-SI itself expressly supplies no R6(b)
exclusion, no several-prime case, and no R6(c) conclusion.

The reviewed direct R6 source theorem excludes a depth carrier only when its
complete active support has exactly two components whose projective closures
are disjoint on the line at infinity. The two R4 components do not meet
that entrance: `D: v^2=u^3` has normalization degrees `(2,3)`, so its
unique point at infinity is `[0:1:0]`. The normalization of `D'` is `A1`
with coordinate degrees `(4,6)`. Its unique normalization point at infinity
also maps to `[0:1:0]`, since the `v` coordinate has the larger pole order.
Thus the closures share an infinity point and the separated-end hypothesis
fails.

The separate reviewed direct R6 bypass also does not apply: it requires
exactly two active support components with distinct points at infinity.
`D: v^2=u^3` has normalization degrees `(2,3)`, so its unique point at
infinity is `[0:1:0]`. The normalization of `D'` is `A1` with coordinate
degrees `(4,6)`; its unique normalization point at infinity also maps to
`[0:1:0]`, since `v` has the larger pole order. The closures therefore
share an infinity point and fail the separated-end hypothesis.

**Exact scope:** the named carrier does not enter CAP-SI/SP1/SP3 or the
separated-two-active direct bypass. This is a conditional comparison of
reviewed packets, not a fresh independent review of their composition. It
does not refute another same-source R6 theorem with different hypotheses,
and it does not show that an actual Keller source has this carrier.
`COVERING_R4_RESIDUAL` remains open.
