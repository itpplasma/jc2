# Valuation-face ledger at the exceptional roots

26 September 2026. Consumer `W16_SCOPE_ASSEMBLY`. Source-level narrowing;
no promotion. This continues the same unchanged pair and retains every
endpoint over `Sigma`; it does not produce an empty collision fibre.

## Fixed hypotheses and exact bridge

Let `P,Q in C[c,y]` satisfy `P_c Q_y-P_y Q_c=kappa in C*`, with
`m=deg_y P,n=deg_y Q >=1`. Write
`P=sum A_i(c)y^i`, `Q=sum B_j(c)y^j`. The actual coefficient equations
remain

```text
sum_(i+j=l+1) (j A_i' B_j-i A_i B_j') = kappa*[l=0]
                                      (0<=l<=m+n-1).
```

Their top row gives `a=alpha*rho^m0`, `b=beta*rho^n0`, where
`m=d*m0,n=d*n0`, `gcd(m0,n0)=1`; thus `Sigma=V(rho)`.

Fix `c0 in Sigma`. Every branch of the normalized saturated projective
closure over `c0` admits, after a finite ramification, a Puiseux parameter
`z` with `c-c0=z^k` (or the branch is vertical, `c=c0`). If both source
coordinates escape, write `s=u z^-r+...`, `t=v z^-r+...`, `u,v !=0`,
`u!=v`, `r>0`. For coefficient valuations
`nu_i=ord_(c0) A_i`, define

```text
L_P(k,r)=min_i (k*nu_i-r*i),
F_P(k,r;U)=sum_(k*nu_i-r*i=L_P) A_i^[nu_i] U^i,
```

where `A_i^[nu_i]` is the first nonzero Taylor coefficient at `c0`.
Define `L_Q,F_Q` from `B_j` in the same way. The first nonzero terms of
the two collision identities require

```text
F_P(k,r;u)=F_P(k,r;v),   F_Q(k,r;u)=F_Q(k,r;v).
```

If a face value cancels to zero, later Puiseux coefficients must also be
used; these equations are necessary, not sufficient. This valuation-face
form includes all slopes `r/k`, arbitrary actual lower coefficient
vanishing, and every leading ratio. In the top-face case `k*nu_m-r*m`
and `k*ord_(c0)b-r*n` are minimal, the familiar condition reduces to
`lambda=v/u in mu_d\{1}`. At `Sigma`, other faces can be minimal, so the
root-of-unity restriction cannot be imposed on all endpoints.

The one-sided projective endpoints are retained too. At `[1:0:0]`,
`ord(s)<ord(t)` in the pole convention; `t` may be bounded or may also
escape more slowly. The lowest negative-valuation terms of
`P(c,s)-P(c,t)` and `Q(c,s)-Q(c,t)` must cancel, and if they do, the next
valuation must be checked. The symmetric condition applies to `[0:1:0]`.
The diagonal direction `[1:1:0]` has equal leading terms, but is not
discarded: higher terms must witness the exact unit `s-t` supplied by the
Keller identity. A complete endpoint computation must saturate before
specializing and retain these branches and all later cancellation rows.

## What this establishes and the first absent implication

The endpoint problem over each root of `rho` is a finite collection of
Newton-face/Puiseux compatibility problems for the *same* coefficient
arrays, with all actual coefficient valuations visible. The top leading
ratio is only one face. Neither the exact-J coefficient equations nor the
face equations above imply that these compatibility problems have no
solution; nor do they imply that the affine fibre `D_(c0)` is empty.
The first absent implication is from constraints on formal branches at
infinity (even if all such branches are excluded) to absence of finite
off-diagonal solutions on that fibre. A separate same-source empty-fibre
argument is required. Properness plus positive even rank remains compatible
with collisions.

No generic immersion, finite collision search, or constant norm is used as
an injectivity criterion. In particular the required hostile control is
the existing constant-norm degree-drop pencil: its separation norm is
`-4`, yet its saturated closure has exceptional endpoints over `Sigma`.
Any shortcut claiming that constant norm settles these faces is falsified
by that example (its Jacobian is nonconstant, so it is a scope-control,
not a Keller counterexample).

Source hypotheses are precisely an unchanged polynomial Keller pair over
`C`, exact nonzero constant Jacobian, complete finite coefficient arrays,
and the actual missing-prime/source membership data when connecting back
to W16. No cover field or `q=1` to `q>1` transfer occurs here. The
independent behavioral oracle for an asserted endpoint exclusion is direct
Puiseux substitution in both divided-difference equations after projective
saturation, checked against the full coefficient identities; it must also
reproduce the degree-drop control's exceptional endpoints. The exact
valuation-face formulas above are proved by taking the lowest Laurent
valuation of each unchanged polynomial. They provide an exhaustive ledger,
not a computation claiming exclusion. A genuinely empty fibre / rank-zero
producer remains unresolved.
