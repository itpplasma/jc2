# Independent Luna Low audit: vertical exact-Jacobian packet

Disposition: **CONDITIONAL PASS, scoped**.

Audited the frozen candidate `result.md` and its verifier against base
`886aeacd8f61ab7ee22c2b37270cc9670a735f25`. The recurrence, degree
contradiction, exact finite-prefix calculations, and distinction between the
scoped theorem and prefix control are sound. One sentence overstates the
orientation conclusion unless “both orientations” is read across the two
swapped exponent profiles. For a fixed `(h,k)=(2,3)` profile, the argument
excludes the `P(a,t)=0` orientation only; the `Q(a,t)=0` orientation has
vanishing exponent `k=3`, so the exponent-two lemma does not apply. Likewise,
for `(h,k)=(3,2)`, it excludes the `Q`-zero orientation. Narrow that sentence
to those respective orientations for an unconditional PASS.

## Exact-J degree cut

Use ordinary Taylor coefficients at `x=s-a`, with `P=ΣU_i x^i`,
`Q=ΣV_i x^i`, `U_0=0`, `V_0=ct+e`, and `cκ≠0`. The coefficient of `x^n`
in `P_x Q_t-P_t Q_x` is `Σ_(i+j=n+1)(iU_iV'_j-jU'_iV_j)`. The `j=0`
term is `(n+1)cU_(n+1)`, giving the displayed recurrence and

```text
U_1=κ/c,
U_2=-κ V'_1/(2c²),
U_3=-κ V'_2/(3c²)+κ((V'_1)²-V_1V''_1/2)/(3c³).
```

When `hm=2`, positivity and integrality force `h=2,m=1`. From
`[t^p]U_2=αr_1²`,

```text
[t^(p+1)]V_1=-2c² αr_1²/(κ(p+1)) ≠ 0.
```

Thus `V_1=A t^(p+1)+...`, `A≠0`. The quadratic expression in `U_3` has
coefficient `κA²(p+1)(p+2)/(6c³)≠0` at `t^(2p)`. Meanwhile
`deg(V'_2)≤q-1≤2p-1` when `q≤2p`; it cannot cancel that coefficient.
Polynomial termination of `P` requires `deg_t U_3≤p`, a contradiction
since `2p>p`. This proves the claimed degree cut. It uses the fixed exact
Jacobian and leading-form row, not membership rows.

For `(h,k)=(2,3)`, `m=1` gives `q=3d≤4d=2p` for every `d≥3`, so the
`P`-zero fibre is excluded. After swapping, for `(h,k)=(3,2)`,
`p=3d≤4d=2q`, so the `Q`-zero fibre is excluded. These are dual
profile/orientation conclusions; they do not exclude both zero-output
orientations within either fixed profile. This is the first overbroad bridge
in the prose. No corresponding exponent-two argument applies to the other
orientation of either fixed profile.

## Exact prefix and verifier

Ran `python3 research/jobs/W16/vertical-fibre-exact-jacobian-20260925/verify_exact_prefix.py`;
it passes. The membership routine builds each literal `H_j` from the
coefficient of `t^ell` after substituting `s=1/u`; `sp.Poly(row,u)` rejects
any negative `u` powers. It checks all 7 rows for `P`, all 16 for `Q`, and
all 29 for the actual `W=Q²-P⁵` (degree 28), not just top rows. The stated
fibre, leading coefficients, coefficient arrays, and profile arithmetic
also pass exact SymPy identities.

The Jacobian Taylor coefficients at `x^0,x^1,x^2` are exactly `1,0,0`.
The power coefficients through `x²` match the displayed values and have
degrees `2,8,14≤15`. At `x³`, the coefficient of `t^20` in `W` is
`-46656/637`, and the Jacobian row is nonzero. Also `deg_t(W)=28`, not the
required `w=15`. Consequently this displayed pair is only finite-prefix
control and is not a full solution. The swapped pair has Jacobian `-1` and
preserves the corresponding fibre data and membership checks, as stated.

The verifier’s degree-cut assertions are concise arithmetic controls; the
nonzero general coefficient and no-cancellation argument above were checked
directly from the recurrence, independently of those assertions.

## Boundary

Accept the degree theorem with the orientation qualification above and the
finite-prefix calculations. This audit establishes no result for other
exponents or multiplicities, no full-array solution or contradiction, and no
W16/JC2 promotion. No first invalid bridge occurs in the core degree proof;
the only correction is the stated orientation scope.
