# Adapter and surviving lower-row retest

26 September 2026. Scope: `W16_SCOPE_ASSEMBLY`, one unchanged source pair
`P,Q` with `J(P,Q)=kappa!=0`, and its full set of actual missing-prime
records. This is a branch-wise application and exact-row audit; it gives no
source-wide selector.

## Applying the two reviewed adapters

For any actual record whose same-source compression has the common leading
forms in architecture-fallbacks.md §D and delay `ell=2`, the source
delay-one barrier applies in that frame. It yields `e_i>=2q_i`; its reviewed
equality consumer excludes `e_i=2q_i` under that consumer's complete
hypotheses, leaving `e_i>2q_i`. The implication is record-wise. It does not
force a record to have `ell=2`, common leading forms, or equality, and the
strict branch survives.

For `ell_i>=3`, if the same-source leading Euler coefficient has a simple
root and the full coefficient hypotheses of the independently reviewed
higher-delay chart hold, the construction adds an actual prime with
`q_new=1,e_new=ell_i-1`. This preserves the original `P,Q` and does not
replace the old record. At `ell_i=3` it supplies the normalized selected
chart, but a selected exclusion also needs the exchanged source degrees and
residual degree recalculated. For larger delay it supplies no selected-profile
exclusion. The leading identities recorded in the selector test do not force
a simple root. Thus in the singleton branch the simple-root case moves to a
multi-prime branch; no contradiction follows. The root-free/repeated-root,
delay-one, and failed-common-leading-form branches remain. In the `r>=2`
branch these implications may be applied independently to each qualifying
record while retaining every other smooth or singular, mixed-q record.

## Exact q>1 source-coordinate rows

Write the unchanged source arrays in an original source frame as
`P=sum_{i=0}^p p_i(s)t^{p-i}` and `Q=sum_{j=0}^v q_j(s)t^{v-j}`. The
coefficient of `t^(p+v-1-m)` in their actual source Jacobian is

```text
J_m(s) = sum_{i+j=m} ((v-j) p_i'(s) q_j(s)
                       - (p-i) p_i(s) q_j'(s)).
```

Here indices outside the array ranges are omitted. The exact lower system is
`J_m=0` for `0<=m<=p+v-2`, with `J_(p+v-1)=kappa` (equivalently the
constant term of the Jacobian); this is just coefficient extraction before
any chart substitution. In the common-leading-form branch, `J_0` and `J_1`
are the known top equations. The first additional row is

```text
(v-2)p_0' q_2 - p p_0 q_2'
 + (v-1)p_1' q_1 - (p-1)p_1 q_1'
 + v p_2' q_0 - (p-2)p_2 q_0' = 0.                 (J_2)
```

For the already-recorded q=2 residual `p=dh`, `v=dk`,
`p_0=alpha*rho^h`, `q_0=gamma*rho^k`, and branch `p_1=q_1=0`, set
`E=p_2/p_0`, `F=q_2/q_0`. Direct division of this row by `p_0q_0` gives
`v E' - p F' + 2(kE-hF)rho'/rho=0`. In particular `p_2=q_2=0` passes
this next row. This verifies that the first surviving lower Jacobian row
alone does not eliminate the residual or force the field model; it is not a
control satisfying the later rows or a Keller pair. A stricter q=2 profile
`(q,e,n,d,R,h,k,beta)=(2,1,3,3,3,2,3,w^2)` is already conditionally
excluded by the exact weight-9 membership row on `Q`; this exclusion remains
conditional on that actual chart admission.

For an actual q>1 chart with `x=u^(-q)` and
`y=u^(q+e)(c-beta(1/u))`, the exact membership rows of the same source
polynomial `F` are obtained by the finite Taylor expansion

```text
[c^r] F(u^(-q), u^(q+e)(c-beta(1/u)))
  = u^((q+e)r)/r! * (partial_t^r F)(u^(-q),-u^(q+e)beta(1/u));
```

each coefficient must have no negative powers of `u`. This keeps `u` in the
cover field and uses original `s,t` coefficients. For the listed q=3 mixed
chart, it specializes to the first unprovided rows
`[u^(-1)c^r]F(u^(-3),u^4c-a u^2-bu)=0`, for every `r`, for both outputs.
The existing q=3 residual record does not provide the actual `p_i,q_j`
arrays or ordered paired lower Jacobian/membership rows, so these equations
cannot be expanded to a later same-array discriminator. No claim that the
formal leading arrays realize a source is made.

## Disposition

The adapters narrow qualifying records but do not select one in either
`r=1` or `r>=2`. The q=2 `J_2` test leaves its residual arrays open, while a
single specified q=2 terminal profile is separately removed by its exact
membership row. For the q=3 `t=0` branch, the first source-coordinate
membership equations are explicit, but the capsule lacks the same-pair
coefficients required to test later rows. The exact next gap is either a
source implication selecting a reviewed exclusion (with degrees recomputed
after chart changes), or joint elimination of all `J_m` and membership rows
on the same arrays, preserving all actual primes, endpoints, and
`K_source`/`K_cover`. No W16 or JC2 consequence follows.
