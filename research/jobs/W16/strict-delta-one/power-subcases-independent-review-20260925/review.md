# Independent audit: W16 delta-one power subcases

25 September 2026. **PASS WITH SCOPE.** The frozen ODE split and its stated
boundary are mathematically consistent. The audit covers only the selected
`q_chart=1,n=3,beta=s` carrier hypotheses and the exact ODE/coefficient/
membership formulation stated in the candidate. It establishes no full-pair
existence or exclusion.

## Frozen identity and provenance

The base commit resolves to `7c5a216578e7f41fe57226079e6d3c55d95c809a`.
The candidate result SHA-256 is
`d0221ae7dd9ad6c3cd126835dd4e8b47f1f60722fced31d970692f836ad5b758`, and
its candidate patch SHA-256 is
`90bf09d74088999a0a8c85c54158a790c557969e1370c0834df697be31a1b417`;
both match `freeze.json`. Every one of the 13 listed source input files
matches its recorded SHA-256.

The frozen source worktree patch digest is independently reproduced against
the pinned base using
`git diff --binary 7c5a216578e7f41fe57226079e6d3c55d95c809a -- <the 13 frozen input paths>`:
57,466 bytes, SHA-256
`4086acc620876394c32d599ba75fd1a12cee988acf46ebe636eee41cabb49c51`.
The review is bound to this exact base and patch digest. Comparing against the
current `HEAD` had yielded an empty diff because those paths are unmodified
relative to the working checkout's HEAD; that was the wrong comparison for
reproducing the frozen worktree patch.

## ODE reconstruction

For `2*S*Z' + S'*Z = eta`, with `eta != 0`, if `S=sigma*rho^2`, direct
factorization gives

```text
(rho*Z)' = eta/(2*sigma*rho),
Z = eta*T/(2*sigma*rho) + C/rho,  T'=1/rho.
```

Thus the homogeneous rational solutions are exactly `C/rho`; a rational
forced solution exists exactly when `ds/rho` has zero residues, since a
rational function has a rational primitive iff all its finite residues
vanish. For `deg(rho)<=3`, a simple root has nonzero residue. The only
nonconstant allowed root shapes are therefore a double root in degree two
and a triple root in degree three. The constant case also works. Substitution
confirms the three displayed particular solutions and their constants. The
other root partitions have a simple root and fail the residue test. In
particular the listed nonconstant power-case solutions are not polynomials.

In the nonsquare case the homogeneous term is `C/sqrt(S)`; it is not in
`C(s)` for `C != 0`, so each rational forced solution is unique. Intersecting
the complete `deg(S)<=6` rational-solvability list with nonsquare root shapes
removes the square cases of degree zero, four (`x^4`), and six (`x^6`). The
remaining shapes are exactly `[1]`, `[3]`, `[3,1]`, `[5]`, `[5,1]`,
`[3,3]`, and `[4,1,1]`; the last retains its symmetric-simple-root
condition. Direct substitution into the ODE gives zero residual for every
listed `Z`. Every survivor of degree at least three has a pole; the degree-one
solution is constant. The carrier divisibility and `deg(rho)<=6` conditions
remain part of the scope.

## Same-pair equations and first gap

The candidate keeps `P,Q` unchanged throughout: its common-power identity,
every Jacobian coefficient `E_m`, and every exact membership row constrain
the coefficients of this same pair. The first membership compatibility row
is explicitly only a necessary additional equation and is not promoted to a
contradiction. The stated first gap is correct: no ODE survivor or finite
prefix has been shown to solve or contradict the complete same-pair system.
The ODE-only controls are not presented as source pairs.

**First invalid bridge:** None within the claimed scope.

**Scope boundary:** No full-pair exclusion or construction, strict-degree
exclusion, chart admission, `q_chart>1` transfer, literal integrality, graph
promotion, or JC2 conclusion follows from this artifact.
