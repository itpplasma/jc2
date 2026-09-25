# Independent audit: shortlist 05 double-root cusp

**Verdict: FAIL AS A SOURCE-PLANE GENUS IDENTITY; local normalizer cusp verified.**
The local germ on the smooth actual chart is an ordinary cusp, with the stated
infinitely-near multiplicity sequence and delta invariant one. The candidate
then applies that delta invariant to the projective closure whose degree is
the source-plane factor degree. The source chart map to that plane is
birational, not a local coordinate isomorphism at the marked boundary point.
In the source projective plane the forced branch is a multiplicity-four
branch at infinity with delta invariant 17. This missing birational
pushdown correction invalidates the displayed exact coupling and its claim
that the resulting coarse inequality is automatic for every block size.

## Frozen packet check

The seven input hashes in `freeze.json` all match their specified base blobs
(five history/worktree files and the mathematical contract). The source
manifest records 33 validated entries and zero failures. The candidate patch
hash is
`b857e4bd03f2c00cfbb25163bb43da170576145f8adc85f6c152d6a0fbb0b837`; the
candidate result hash is
`e8debc2fda3438087604f9fdad1d00a3a37ab6e4b6ac81f91345c15b6d4747ce`.
Both match `freeze.json`. I read only those frozen source/output versions.

## Local cusp calculation on the actual chart

At the double root the source review gives local branch orders
`ord(t)=2`, `ord(u-u0)=3`. Since `t,u` are smooth coordinates on the actual
chart, after units and analytic coordinate changes its normalization is
`t=s^2`, `u-u0=s^3`. This is the irreducible `A2` germ with semigroup
`<2,3>` and local delta invariant 1.

The embedded resolution sequence in this chart is correctly stated as
`(2,1,1)`. The first blowup makes the strict transform smooth and tangent to
the first exceptional. The second puts it at the intersection of the two
exceptionals; the third separates the triple point. The total-transform
exceptional coefficients `2,3,6` and relative canonical coefficients
`1,2,4` follow by adding the strict multiplicity and, respectively, the
canonical coefficients through each center. For the germ on this smooth
chart, the genus losses are `2·1/2 + 1·0 + 1·0 = 1`; equivalently the
adjunction-degree loss is 2. There is no error in this local computation.

## The chart-to-source-plane map changes the plane branch

The `m9_source` chart coordinates are actual source rational functions
`x=D0/t^2`, `y=t^3/D0`, with `D0=1+t^2w` on `U0`; the double root lies on
`M0`. Because `M0 -> Gamma0` is a local isomorphism at this smooth marked
point, `w-w0=a s^3+O(s^4)` for a nonzero `a`, after rescaling `s`. Substitution
gives

```text
D0 = 1 + w0 s^4 + a s^7 + O(s^8)
x  = s^-4 + w0 + a s^3 + O(s^4)
y  = s^6 - w0 s^10 - a s^13 + O(s^14).
```

In the source projective plane chart at infinity `X != 0`, use
`U=Y/X=y/x` and `V=Z/X=1/x`. Then

```text
V = s^4 - w0 s^8 - a s^11 + O(s^12)
U = s^10 - 2 w0 s^14 - 2 a s^17 + O(s^18).
```

The image branch has multiplicity 4, not 2. To read its Puiseux data, replace
the parameter by `tau=V^(1/4)`, an analytic uniformizer. In this parameter
`U=tau^10 + (w0/2)tau^14 + (a/2)tau^17 + higher terms`; the coefficient of
order 17 is nonzero. The characteristic exponents are `(4;10,14,17)` when
`w0 != 0`, and `(4;10,17)` when `w0=0`. In either case the gcd chain is
`4 -> 2 -> 2 -> 1`, so the delta invariant is
`((4-2)·10 + (2-2)·14 + (2-1)·17 - 4 + 1)/2 = 17` (omit the zero-weight
14 term if `w0=0`). Its source-plane infinitely-near multiplicities are
`(4,4,2,2,2,2,2)` before the strict transform becomes smooth, giving genus
loss `6+6+1+1+1+1+1=17`.

Thus the `(2,1,1)` resolution is a valid calculation for the germ on `Y`,
but it is not the resolution ledger of the degree-`d_B` source-plane
closure. The blowdown/chart map adds further infinitely-near corrections.
The source result explicitly defines the plane factor degrees through
`deg f3(P,Q) = sum d_B`; no frozen claim identifies that projective plane
closure locally with the chart surface. Any additional source-plane branches
at the same infinity point can only increase its total delta correction.

## RH signs and the corrected coupling

The RH accounting itself has the right sign and scope. The `r` distinct
forced residue points have `e=3`, hence contribute `2r`. If `R_rest` includes
every other finite ramification point and every point above target infinity,
then for a finite degree-`delta_B` map to `P^1` normalization,

```text
2r + R_rest = 2g_B - 2 + 2 delta_B.
```

For a source-plane curve of degree `d_B`, let `Delta_plane` be the total
normalization defect (sum of local deltas at all finite and infinite
singularities). Then `g_B=(d_B-1)(d_B-2)/2-Delta_plane`, so the exact identity
is

```text
R_rest + 2 Delta_plane
  = (d_B-1)(d_B-2) + 2 delta_B - 2r - 2.
```

The forced source-plane branch contributes at least 17 to `Delta_plane`.
If it is isolated as `delta_infinity` and all remaining singularity defect
is `Delta_other`, the corresponding form is

```text
R_rest + 2 Delta_other
  = (d_B-1)(d_B-2) + 2 delta_B - 2r - 2 delta_infinity,
  delta_infinity >= 17.
```

If there are no other branches at that plane point, `delta_infinity=17` and
the constant subtracted is 36, not 4. All other finite/infinite plane
singularities stay in `Delta_other`; all other finite/infinite map
ramification stays in `R_rest`. This preserves the candidate's correct
bookkeeping conventions while repairing the local singularity currency.

## Coarse inequality and first missing bridge

The reviewed plane-degree ledger gives `d_B >= 2r+2` for the block, and the
local adapter gives target-map degree `delta_B >= 3`; these are different
degrees. With the forced source-plane branch the necessary bound is at least

```text
(d_B-1)(d_B-2) + 2 delta_B >= 2r + 36.
```

The stated lower bounds do not imply this for `r=1` or `r=2`: at their
respective degree floors the left lower estimates are 12 and 26, while the
right sides are 38 and 40. They do imply it for `r>=3`, since
`(2r+1)(2r)+6 - (2r+36)=4r^2-30 >= 0` then. This does not itself exclude a
block; it shows the candidate has not established its asserted automatic
consequence for all `r` and may create a constraint for small blocks once
the actual degree and defects are controlled.

The first missing bridge is therefore not the local cusp classification.
It is the conversion of the actual `Y`-germ and its resolution data into the
complete singularity defect of the projective source-plane factor to which
`d_B` and plane adjunction apply. After that correction, global same-factor
grouping and all remaining branch/ramification data are still open. The
source adapter proves the seven local incidences, not the hypothesized
same-factor block; no partition exclusion or promotion follows here.

## Disposition

Reject the candidate's equation (1) and its universal coarse-consequence
claim as stated. Retain the local chart cusp calculation `(2,1,1)`, delta 1,
and chart adjunction loss 2 with its explicit surface scope. Reopen the
source-plane genus calculation using the birational pushdown above and retain
all global infinity and RH remainder terms. No authority documents were
edited, and no commit or promotion was made.
