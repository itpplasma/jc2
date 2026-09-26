# Repeated-root exclusion from the complete strict-profile endpoint

**Disposition: scoped proof for the dispatched strict delta-one profile.** The
complete same-source system cannot have a repeated root of the affine
weighted-Wronskian slope. Thus both repeated-root fiber branches (`B_K(a)=0`
and `B_K(a)\ne0`) are absent for this carrier. This uses the actual top
endpoints and the highest coefficient of each exact same-pair eigen-equation;
it makes no claim for a general affine-Wronskian pair or another source
profile.

## Same-source setup and endpoint

Keep the dispatched unchanged pair in
`I=C[t,st,s^2*t,c]`, `c=s+s^3*t`, with `J(P,Q)=kappa\ne0`, coprime
`h,k\ge2`, and the complete strict profile

```text
p=d*h, q=d*k, d=2m>=6,
P=t^p A(s,1/t), Q=t^q B(s,1/t),
A_0(s)=alpha*(s-a0)^(m*h), B_0(s)=beta*(s-a0)^(m*k), alpha,beta != 0.
```

All arrays retain indices `0..p`, `0..q`, and `0..w`; the complete power
identity, every Jacobian coefficient row, and every literal membership row
for this same pair remain imposed. In particular the actual degree of `P` is
`p` and its actual top coefficient is `A_0`, with
`deg_s(A_0)=m*h=p/2`. No transverse germs are introduced.

Use the exact same-pair affine identity

```text
K = k*P_t*Q-h*P*Q_t = A_K(s)*t+B_K(s)
```
and weighted Euler pullback `D=U*d_s+V*d_t` with

```text
U=-K/kappa=F(s)*t+g(s),  D(P)=hP,  D(Q)=kQ,
U_s+V_t=h+k.
```

The exact source adapter supplies `F\ne0` and `deg_t(U)=1` on this
unchanged pair. These identities follow from the full arrays and exact
Jacobian/power equations; they are not formal truncation assumptions.

## Exact highest row rules out both branches

Write `P=sum_(j=0)^p c_j(s)t^j`. Since divergence is `h+k`, integration
in `t` gives

```text
V=-F'(s)*t^2/2+(h+k-g'(s))*t+C(s).
```
In the coefficient of `t^(p+1)` in the exact identity `D(P)=hP`, only
`F*t*d_s` and `-F'*t^2/2*d_t` contribute. Therefore

```text
F*c_p'-(p/2)*F'*c_p=0.
```
Since `c_p=A_0` is a nonzero polynomial and `F\ne0`, this identity in
`C(s)` gives `A_0=C_P*F^(p/2)` for a nonzero constant `C_P` (differentiate
`A_0/F^(p/2)` in the rational function field). Here `p/2=m*h` and
`deg_s(A_0)=m*h`; hence `deg_s(F)=1`. Comparing zero divisors in the same
identity then gives

```text
F(s)=C_F*(s-a0), C_F != 0.
```
Consequently `A_K=-kappa*F` has exactly one root, `a0`, and that root is
simple. There is no root `a` of multiplicity at least two at which either
fiber case could arise. This rules out the `B_K(a)=0` invariant-fiber form
and the `B_K(a)\ne0` non-invariant-fiber form at once. The independent top
row from `D(Q)=kQ` is consistent with the same conclusion:
`B_0=C_Q*F^(q/2)`.

## Full-array scope and boundary

This obstruction is a necessary consequence of the exact same-pair
identities on the actual finite arrays. It does not replace, truncate, or
relax any power row, any Jacobian row, any endpoint, or any literal
membership row: a pair satisfying all of them would in particular satisfy
the exact derivation equation and its highest row, which already forbids the
repeated-root assumption. Thus separate elimination of the lower rows is
unnecessary for this conditional exclusion. It retains `kappa!=0`, the
actual source degrees, all literal `I`-membership conditions, and the
specified source field. There is no transfer from `q_chart=1` to `q_chart>1`
or from the source to a cover.

The decisive hypothesis is the fixed endpoint
`A_0=alpha*(s-a0)^(p/2)`, whose degree is exactly `p/2`. Without this
profile, the highest row only says `A_0=C_P*F^(p/2)` and permits
`deg_s(F)>1`, including repeated roots. Therefore the earlier repeated-root
narrowing remains valid for general affine-Wronskian sources; this result
closes only the dispatched strict-profile branch and does not advance the
open W16 integrality consumer beyond that conditional source exclusion.

## Reproducibility

Base commit: `cad573c12911ab688aa21afc9cea734e9539237a`.
The exact profile endpoint and full-array definitions used here, and the reread
capsule records, were present at this base with these hashes:

```text
f807d6626f7dc3a531bb63c260d733349728df3d620c138bffdd79bf071ddad9  repeated-root-fiber-split-20260926/result.md
86920e73c5e8760083fc1fab07b312bedf286c0c441d5bbcd2839cfa693ad241  repeated-root-operator-20260926/result.md
a2e0a893cdce2dccc7d5369b6cbcd5eed7d33c41ee12fc97e8c126fc08b08901  luna-worker-20260926/result.md
e54d70021b11e748cf8d13aa0a6dc36b7b04b742b19308856a9b975df34be0fd  W16/strict-delta-one/strict-one-certificate/result.md
0665e01eaf23926caf274469feb15cf98dd805d72e7d6fda47f9886d8c4df748  W16/strict-delta-one/exact-profile-delta1-20260925/result.md
```
The endpoint-to-degree argument above is the independent reconstruction. No
shared state was changed and no promotion was performed.
