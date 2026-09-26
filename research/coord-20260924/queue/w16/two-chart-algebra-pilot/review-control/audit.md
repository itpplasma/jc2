# Independent control chart audit

24 September 2026. Independent review of the concrete same-field chart only.

## Verdict

**PASS**, with scope restricted to `S=C[s,t]`, `T=C[u,c]` in
`C(s,t)`, `s=u^(-1)`, `t=u^3*c-u^2`, and the displayed `P_m,Q_m` family.
I found no invalid bridge in the reviewed intersection, conductor, membership,
Jacobian, or nonintegrality arguments. This review does not transfer the
same-field result to `q>1`, and the polynomial family is not an exact Keller
pair.

## Exact intersection

Set `h=s*t`, `j=s^2*t`, `g=s^3*t+s`. Under the chart substitution these become

```text
t = u^3*c-u^2,  h = u^2*c-u,  j = u*c-1,  g = c.
```

Thus `C[t,h,j,g]` is contained in `S intersect T`. For the reverse inclusion,
write `F in S intersect T` as `sum_(i=0)^d p_i(u)c^i`, where `d=deg_t(F)`.
The top `t` coefficient is `a_d(s)=s^(3d)*p_d(1/s)`. Since `p_d` is a
polynomial in `u`, `a_d` is a polynomial in `s` of degree at most `3d`.

For every `0<=r<3d`, write `r=3k+delta` with `delta in {0,1,2}`; then `k<d`
and

```text
g^k * (s^delta*t) * t^(d-k-1)
```

has `t`-degree `d` and top coefficient `s^r`. For `r=3d`, `g^d` has top
coefficient `s^(3d)`. Since `t,st,s^2t,g` are the claimed generators,
linear combinations remove the entire top coefficient of `F` while staying
in both rings. Induction reduces to degree zero, where the intersection is
`C[s] intersect C[s^(-1)]=C`. Hence

```text
S intersect T = C[t, st, s^2*t, s^3*t+s].
```

The coefficient test is also exact: for `G=sum_i p_i(u)c^i`, the coefficient
of `t^ell` after substitution is
`s^(2*ell) * sum_(i>=ell) binom(i,ell) s^i p_i(1/s)`; `G` is in `S` iff each
such Laurent expression lies in `C[s]`.

## Both chart conductors

For `I=S intersect T`, the stated chart conductors are

```text
{f in I : f*S subset I}=0,       {f in I : f*T subset I}=0.
```

If nonzero `f in I` has `t`-degree `d` and top coefficient `a_d(s)`, then
`deg_s(a_d)<=3d` and `ord_s(a_d)` is finite. For large `k`, `s^k*f` has top
coefficient of degree greater than `3d`; no element of `T` that is also in
`S` can have such a top coefficient. Thus `s^k*f` is not in `I`. Likewise,
`u^k*f` has top coefficient `s^(-k)*a_d(s)`, which has negative `s`-order
for large `k`, so it is not in `S` and not in `I`. Each proposed conductor
therefore contains only zero. These are pair-only chart conductors; they do
not assert vanishing of a conductor relative to `C[A_m,B_m]`.

## Control membership and determinants

With `k=s^2*t+1=j+1=c*u`, `v=k^2(k-1)`, `p=k(3k-2)`,
`a=-4/27`, `S_m=(3k+1)/4 * sum_(i=0)^(m-1)(v/a)^i`, and
`q_m=(k-1)S_m`,

```text
P_m = g*(3j+1),       Q_m = t*S_m(j+1),
A_m = c*(3cu-2),      B_m = u^2*q_m(cu).
```

These formulas prove membership in the exact intersection and give polynomial
chart pullbacks. For the determinant, `p=v'` and
`(3k-2)^2(3k+1)=27(v-a)`, so

```text
p^2*q_m = v*(1-v/a)*sum_(i=0)^(m-1)(v/a)^i
         = v*(1-(v/a)^m) =: f_m(v).
```

Writing `P=s*p(k)`, `Q=s^(-2)*q_m(k)` and using
`det(d(s,k)/d(s,t))=s^2` gives
`J_(s,t)=p*q_m'+2p'*q_m=f_m'(v)=1-(m+1)(v/a)^m`. The cancellation of `p`
in differentiating `p^2*q_m=f_m(v)` is an identity in the domain `C[k]`.
Since `ds wedge dt=u*dc wedge du`, the ordered chart determinant is
`J_(c,u)=u*J_(s,t)`, exactly as claimed. `v(cu)=c^2*u^2*(cu-1)`, so the
normalized chart determinant is `1 mod u^(2m)` coefficientwise in `C[c]`.
The source determinant is nonconstant for every `m>=1`.

## Nonintegrality and retained pole

Both outputs lie in the normal ring `S`, and `u=1/s` is in `Frac(S)` but not
in `S`. If `u` were integral over the literal image `C[A_m,B_m] subset S`,
the same monic equation would make it integral over `S`; normality would force
`u in S`, a contradiction. This argument is source-faithful and does not
depend on a surrogate normalization or a boundary-only calculation.

For the separate rational model, its denominator is `3k-2=3s^2*t+1` and is
coprime to the numerator `t`; hence `t/(3k-2)^2` has a genuine retained-source
pole. In the chart the denominator restricts to `-2` at `u=0`, so this pole
does not meet the boundary chart. It cannot be combined with the polynomial
arbitrary-jet family.

## Exact calibration and evidence freeze

`calibrate.py` performs bounded exact linear algebra for the intersection
spaces through source total degree `8`, and exact SymPy expansions for
`m=1,...,4`. The intersection and generated-span dimensions agree at every
cutoff (`1,2,4,7,11,15,20,26,33`); all tested membership, source/chart
Jacobian, jet, and nonconstancy checks pass. The retained-pole denominator
gcd is `1`, and its chart denominator at `u=0` is `-2`. These are calibration
only; the all-degree conclusions above use the algebraic arguments.

Frozen inputs: repository base `e087731c5c40f7830cfd666c066154d4e4e4699e`;
lead `result.md` SHA-256
`87300814125226b3b834891469a87e5cae0f82fe97fc38d6458e036cbbd8218f`;
author `proof.md` SHA-256
`4b825d72d9144b3ac3ef0bf9496d0ed1fe551e4d5fc6f9575cd29df716dea605`.
Calibration used SymPy 1.14.0. Reproduction command:

```sh
python3 research/coord-20260924/queue/w16/two-chart-algebra-pilot/review-control/calibrate.py
```

See `calibrate.log` for the retained run output.
