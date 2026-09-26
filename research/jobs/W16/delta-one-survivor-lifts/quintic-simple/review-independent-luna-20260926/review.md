# Independent review: quintic-simple full [5,1] exclusion

26 September 2026. **PASS WITH SCOPE.** I find the equilibrium reduction,
degree bound, four saturated eliminant obstructions, and actual source-line
adapter valid for the frozen selected-chart `[5,1]` candidate. No bad bridge
was found. I was spawned as **gpt-6-luna** for this review, independently of
the Astra candidate; this is the fresh Luna review required by the job. No
additional Luna review remains pending for this frozen claim. Controller
promotion remains outside this review.

## Frozen scope and replay

Reviewed `astra-xhigh-20260926T013522Z/result.md` and `verify.py`, pinned to
base commit `8d79d4c75b1371c08145689836c485408e20c8ab` and candidate patch
SHA-256 `00e7347c99b5e32a84b8c8be1ab9ee49f5f8e85863feb609a4a5c93c2f2882d5`.
Both artifact hashes and all 22 listed input hashes in its `freeze.json`
match this checkout. The checkout HEAD has since advanced; the audit used
those frozen hashes, not later shared-state changes.

Ran:

```text
python3 research/jobs/W16/delta-one-survivor-lifts/quintic-simple/astra-xhigh-20260926T013522Z/verify.py
```

The exact Singular checks passed for cubic, quadratic, linear, and constant
branches. The positivity assertions, positive Keller control, determinant
mutation, corrected R6 control, and historical-prefix falsifier also passed.
Each displayed eliminant is verified to belong to its corresponding
saturated ideal over `Q`; therefore every complex solution of that branch
must have a root of the eliminant in `R=hk/(h+k)^2`. The asserted positivity
on `0<R<=1/4` is exact: the degree-one and degree-two eliminants have positive
coefficients, both cubic factors are positive on that interval, and the
constant branch eliminates to `1`.

## Reconstruction of the decisive argument

For the one unchanged pair and its finite arrays, differentiating the full
power identity gives the exact Wronskian
`h*A*B_z-k*B*A_z=z^(D-1)(D*gamma*rho+E*z)`. The top literal membership cap
gives `A1/A0=p*s^(-2)+O(s^(-3))`; combined with polynomiality of `E`, this
makes `e=E/(D*gamma)` a monic quartic in the original marked coordinate.
The vector field in the candidate then has divergence `(h+k)*kappa`,
eigenfunction identities `X(P)=h*kappa*P`, `X(Q)=k*kappa*Q`, and first
component `-D*gamma*rho*t-E`.

If `E` and `rho` had a common root `alpha`, the first component vanishes
identically on the actual source line `s=alpha`. If both restrictions of
`P,Q` to that line are nonzero, the vanishing Wronskian and
`gcd(h,k)=1` force them to be constant multiples of powers of one polynomial
in `t`; a nonconstant such polynomial has a root where both t-derivatives
vanish, while the constant case has zero t-derivatives everywhere. Either
contradicts `J(P,Q)=kappa!=0`. If one restriction vanishes, the Jacobian
identity on the line makes the other restriction affine with nonzero slope;
both cannot vanish. Thus one restriction is injective on this actual affine
line.

Gwoździewicz, *Injectivity on one line*, arXiv:alg-geom/9305008v1,
Theorem 1.1 and its proof (pp. 1–2), says such a constant-nonzero-Jacobian
plane map over `C` is an automorphism. I checked the v1 primary statement
and proof at [arXiv HTML](https://arxiv.org/html/alg-geom/9305008v1). But
`P,Q in I subset C[u,c]` would then imply `C[s,t]=C[P,Q] subset C[u,c]`,
contradicting `s=u^(-1) notin C[u,c]`. This proves `gcd(rho,E)=1`, hence
`e(a)e(b)!=0`.

Eliminating `t` from the two equilibrium equations gives
`f=N/(s-a)^4`, with `N` as in equation (3) of the candidate. The nonzero
values of `e` at both roots show `f` is a nonzero polynomial, has no root
at either marked root, and its roots parametrize all finite equilibria.
At each such equilibrium, differentiating the eigenfunction identities
there (where `X=0`) conjugates `DX` by the invertible Jacobian matrix to
`diag(h*kappa,k*kappa)`. Direct differentiation of the vector field gives
`det(DX)=nu^2*f'/((s-a)*(s-b))` there. Consequently all roots of `f` are
simple and `f` divides `f'-j*(s-a)*(s-b)`. Since `j!=0`, this forces
`deg(f)<=3`.

After the stated invertible auxiliary normalization to `rho=x^5(x-3)`, the
four possible degrees give precisely the coefficient systems encoded by
`specification()` in `verify.py`. The stated saturations exclude vanishing
leading coefficient and `theta`; the equation `R=hk/(h+k)^2` has
`0<R<1/4` because `h,k>=2` are coprime. The eliminant positivity excludes
every degree. I find these branch equations and saturations consistent with
polynomial division, including the degree-two and degree-one remainder
conditions.

## Limitations

This excludes only the complete delta-one `[5,1]` profile on the selected
`q_chart=1, n=3, beta=s` carrier, with distinct complex `a,b`, even `d>=4`,
coprime `h,k>=2`, the unchanged polynomial pair over `C`, exact nonzero
Jacobian, finite power arrays, both ordinary-`t` endpoints, and every literal
membership row retained. The marked coordinate is not translated or scaled
for membership; the auxiliary normalization is only for the scalar
equilibrium identity. The common-root argument uses an actual line in the
original source plane and the same pair, not a chart-cover transfer.

The review does not establish chart admission or a universal chart entrance,
reciprocal integrality for arbitrary sources, any `[3,3]`, `[4,1,1]`, or
square-profile exclusion, any `q>1` transfer, W16 generally, or JC2. Those
claims need their own source adapters and complete polynomial identities.
