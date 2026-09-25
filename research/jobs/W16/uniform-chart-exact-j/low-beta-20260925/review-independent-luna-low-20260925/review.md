# Independent proof audit: low-beta q=1 obstruction

25 September 2026. Fresh reconstruction of the frozen result packet.

## Verdict

**PASS, with the stated scope.** The constant-leading-coefficient profile
cannot satisfy the exact source Jacobian and the full intersection
membership conditions for any `lambda,A,D,kappa` in `C*`. The power rows are
additional restrictions and are not used by the contradiction.

## Reviewed scope

One actually admitted per-prime chart, conditional on the cited source
adapter, with `q=1`, `e=2`, `n=3`,
`u=s^(-1)`, `c=s^3*t+beta(s)`, and
`beta=s+lambda*s^2`, `lambda != 0`. The claim concerns only exact
`t`-degrees `(2,3)` and constant nonzero leading coefficients. It neither
selects such a chart for every source nor excludes other profiles or charts.

## Frozen-input check

The candidate result hash is
`9cadb9963be858e03e861c2f5d72cdb9026dde8c2f07568ad71d0e7f3d34f16b`; its
result-only no-index patch hash is
`722e6bf33ec0d7e6e7c891eb238ad3d8a87fe0b996a11eb4115c1d280b952156`.
Both match the adjacent author freeze. The freeze hash is
`6486ba64d2b94b824ee59a9b6fa1ab84761a8c97ed0bf6b17dcb5e005353c247`.
`HEAD` and `main` both resolve to the frozen base
`7e1db32b30944d129a72fed76bbfc66fb66c661d`. I independently compared all
17 listed input hashes with blobs read from that base; all match. Together
with the result and patch checks, all 19 checks pass.

## Evidence

For `F=sum_(j=0)^m f_j(s)t^j`, substitute
`t=s^(-3)(c-beta)`. This gives

```text
F = s^(-3m) sum_(ell=0)^m H_(ell,F)(s)c^ell,
H_(ell,F) = sum_(j=ell)^m binom(j,ell) f_j(s)(-beta)^(j-ell)s^(3(m-j)).
```

Since `c` is transcendental over `C(s)`, membership in `C[u,c]` is
equivalent row by row to `s^(-3m)H_ell(s) in C[s^(-1)]`, or
`deg_s(H_ell)<=3m`. This yields exactly the three P rows (bounds 6) and four
Q rows (bounds 9) displayed in the candidate. In particular, the rows are

```text
P: A; 3s^3*b-2beta*A; s^6*c-s^3*beta*b+beta^2*A.
Q: D; 3s^3*e-3beta*D;
   s^6*f-2s^3*beta*e+3beta^2*D;
   s^9*g-s^6*beta*f+s^3*beta^2*e-beta^3*D.
```

The P middle row gives `deg(b)<=3`; otherwise its `s^3*b` leading term
cannot be canceled by `beta*A`, whose degree is 2. In the last P row, the
terms other than `s^6*c` have degree at most 8, so `deg(c)<=2`. With
`b=b_0+...+b_3*s^3` and `c=c_0+c_1*s+c_2*s^2`, the degree-8 and degree-7
coefficients are respectively `c_2-lambda*b_3` and
`c_1-b_3-lambda*b_2`. Thus (M) follows exactly:
`c_2=lambda*b_3`, `c_1=b_3+lambda*b_2`.

Expanding `P_s Q_t-P_t Q_s` gives, from `t^3` through `t^0`, exactly

```text
3D*b'-2A*e'=0;
2e*b'+3D*c'-2A*f'-b*e'=0;
f*b'+2e*c'-2A*g'-b*f'=0;
f*c'-b*g'=kappa.
```

There is no `t^4` term because the leading coefficients are constants. The
first row integrates in characteristic zero to
`e=rho*b+E`, where `rho=3D/(2A) != 0` and `E` is constant. Hence
`deg(e)<=3`. The Q `H_1` row then gives `deg(f)<=3`: if `deg(f)>=4`,
`s^6*f` has degree at least 10 while its other terms have degree at most
8. The Q `H_0` row gives `deg(g)<=2`: if `deg(g)>=3`, `s^9*g` has degree
at least 12 while its other terms have degree at most 11. The Q `H_2` row
is retained and, with `deg(e)<=3`, has degree at most 6, so it satisfies
its bound 9 automatically.

Substitution of `e=rho*b+E` into the `t^2` Jacobian equation gives

```text
rho*b*b' + 2E*b' + 3D*c' - 2A*f' = 0.             (J_2)
```

If `deg(b)=m>=2`, the first term has degree `2m-1` with nonzero leading
coefficient `rho*m*b_m^2`. The other terms have degrees at most `m-1`, 1,
and 2, respectively, using (M), `deg(c)<=2`, and `deg(f)<=3`. Since
`2m-1` is strictly larger than all these bounds for every `m>=2`, (J_2)
forces `deg(b)<=1`. Then `b_2=b_3=0`, and (M) makes `c` constant.

The `t^0` row is now `-b*g'=kappa`, so `b` is nonzero and divides a
nonzero constant in `C[s]`; it is therefore constant. The `t^2` row gives
`f'=0`, and the `t^1` row gives `g'=0`. This contradicts the `t^0` row.
The case `b=0` is already impossible from that row. No leading or
lower-coefficient case is omitted.

No division by `lambda` occurs, so every nonzero `lambda` is covered; the
algebraic contradiction in fact does not need `lambda!=0`. The nonzero
condition is needed for the separate marked-orbit distinction. The
argument uses only `A,D != 0` (to define nonzero `rho` and divide by `A`)
and `kappa != 0`; it has no exceptional parameter values. If the outputs
are exchanged, relabel the degree-2 output as `P` and the degree-3 output
as `Q`; the Jacobian changes sign but remains a nonzero constant, so the
same proof applies.

For the marked beta action at `q=1,n=3`, coefficients below degree 3 are
multiplied by nonzero scalars and the source shear adds only an element of
`s^3*C[s]`. Thus the degree-2 coefficient's zero/nonzero status is
invariant: `lambda` remains nonzero and cannot become the zero quadratic
coefficient of `beta=s`. Intersecting the marked group with the
literal-target stabilizer only takes a subgroup and cannot remove this
obstruction. This does not classify unmarked source automorphisms.

The per-prime adapter permits this beta because it is in `s*C[s]` and has
nonzero interior coefficients below degree 3. `q=1` is essential to the
same-field intersection argument. The result is conditional on an actual
prime and chart satisfying the adapter; it does not prove that a source
has such a prime or that every source enters this class.

The six displayed `pi_j` are the full coefficients of
`Q^2-(D^2/A^3)P^3` after normalization by `t^6`; their formulas check by
direct expansion. Algebraic independence from a nonzero Jacobian ensures
this difference is not identically zero. Those power rows are not needed:
exact Jacobian plus all intersection rows already contradict. No
cancellation-order case is assumed or discarded.

One chart-notation clarification: since the displayed `theta` maps source
coordinates `(s,t)` to chart coordinates `(u,c)`, the pullback with chart
variables `(c,u)` is `P o theta^(-1), Q o theta^(-1)`. With
`s=1/u`, `t=u^3(c-beta(1/u))`, the inverse chart map has
`Jac_(c,u)(s,t)=u`, hence the chart Jacobian is `kappa*u`. This is a
directional notation issue only; the source coefficient proof above is
independent of that sentence.

## Proof-audit record

**FIRST BAD BRIDGE:** None in the local coefficient claim. The chart
composition notation noted above should be read or edited in the inverse
direction.

**REPLACEMENT ARGUMENT:** None needed for the coefficient proof. For the
chart identity, use the inverse map explicitly as recorded above.

**CONDITIONAL SUFFIX THAT SURVIVES:** The entire exact-J and membership
contradiction survives as stated for the fixed profile. The marked-orbit
and per-prime statements survive with their stated scope.

**UNNECESSARY DEPENDENCIES:** The full power array, beta=s controls, and
prior exact-J reductions are not required for this contradiction; the
displayed membership rows and exact-J coefficient equations suffice.

**NON-CLAIMS:** No all-source chart selector, no result for nonconstant
common factor `r`, other degree profiles, other `q` or beta classes, no
W16-wide exclusion, and no JC2 conclusion.

**REOPENING CONDITION:** Any broader source claim needs its own actual-source
chart-selection or admission argument; any coefficient extension needs a
separate proof for the changed profile.
