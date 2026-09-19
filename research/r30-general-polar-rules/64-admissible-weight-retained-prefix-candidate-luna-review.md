# Luna Max review — `(u,v)=(2,19)` retained-prefix sparse control

19 September 2026. **PASS WITH SCOPE.** This independent review audits note 63
and its exact checker. It certifies the displayed P-only family, its ramified
prefix chart, and its local primary resultant calculation only. It does not
promote `PLAN.md`/`docs/proof-graph.yaml`, establish a source bridge, or make a
Keller/JC2 claim.

## Frozen inputs

The frozen candidate base is

```text
b4a6029d63625b9309390851aba57ba5fcbbdbe3
```

The requested preceding main marker `9db7376e` is an ancestor of this base;
the named candidate/checker bytes are unchanged at the replayed base. Their
SHA-256 digests match the supplied freeze exactly:

```text
bb62d340ee168de110642429a018194321fa6b31a82b69ad4f6cee3a519e5e6d6  63-admissible-weight-retained-prefix-candidate.md
2ec75fc16a3d5760ca17f18e1ebf02e0267419d139e5c9e83249d85ec3501ca2  check_admissible_weight_retained_prefix.py
```

For the untracked review packet, the `/dev/null` binary-patch digests are

```text
bf222adc5154feac25f754d8e1431ef9d659eae9b09004158c3de6a3f1c72559  candidate
614a7cfb1bd6c646182acd1c73ca7d018d08afef414e30333d3c038f69c95684  checker
```

No PLAN or proof-graph file was edited.

During this audit the author lane made a bounded wording/output repair to the
untracked candidate and checker after the affine-count qualification below
was identified. The originally supplied frozen bytes were the ones reviewed
above; their hashes remain the freeze record. The current worktree bytes now
hash to

```text
9fad5b1ac0ef810a2f1aef04ef409e67106ff3faa4e4f11d4e07156cd78a5635  candidate (current)
c173e59ebe6da513efaa3c18693a5323f62e9278d3d579a0ced953a26bfd2e99  checker (current)
```

The corresponding current `/dev/null` patch digests are
`31cd83aa29b2135741f3b399a12ea5296060012294e2f9e739261dc7c45c7736` and
`4c89834cfae2ebf982ba6da8a5a6b7427658176c7ce55b9f2a08f77293a1ebbd`.
The diff is confined to narrowing the `49` count to the `beta=0` member and
changing the checker label; the displayed chart, factorization, resultant,
and assertions are unchanged. I replayed the repaired bytes as a separate
metadata/scoping check; no substantive repair was made by this review.

## Weight data, support, and chart

The arithmetic is literal:

```text
(a,b,k,r)=(2,9,10,2),  (u,v)=(2,k+b)=(2,19),
q=1+a*(k-1)/b=3,
M=ar=4,  N=(k+b)r=38,  D=M+N=42.
```

With `H=x^2*y^19-y^10` and
`P=(H+beta*x)^2+lambda*x`, expansion gives exactly

```text
x^4*y^38 - 2*x^2*y^29 + y^20
 +2*beta*x^3*y^19 - 2*beta*x*y^10 + beta^2*x^2 + lambda*x.
```

Thus the asserted `[0,4] x [0,38]` support and unit northeast coefficient
are correct. No mate or Keller identity is introduced.

For `x=t^9` and

```text
y=t^(-2)-(beta/9)*t^27+(w/9)*t^18,
q=w-beta*t^9,
A=1+(t^20/9)*q,
```

the exact identity

```text
H=t^(-20)*(A^19-A^10)
 = (q/9)*A^10*(1+A+...+A^8)
```

holds. Therefore `H+beta*t^9=w+O(t^20)` and direct expansion gives

```text
P_hat=w^2+lambda*t^9+(28/9)*w^3*t^20+O(t^29).
```

The stated `O((t^9)^2)` is valid only in the declared `t`-valuation sense:
`20 >= 18`; it is not a claim that every term is a power series in `x`.
The chart determinant is exactly
`det d(x,y)/d(t,w)=t^26`, so this is a ramified local chart, not a polynomial
source automorphism.

## Primary projective calculation

Homogenization in the `Y=1` chart is exact:

```text
Phi=(X^2-sigma^11+beta*X*sigma^20)^2 + lambda*X*sigma^41,
F=Phi_X,
G=42*Phi-sigma*Phi_sigma-X*F
 =2*(19*X^2-10*sigma^11)
     *(X^2+beta*X*sigma^20-sigma^11).
```

The checker reproduces the displayed characteristic-zero resultant

```text
Res_X(F,G)=-8*lambda^2*sigma^115 * (
  12960 - 36556*beta^2*sigma^29
  -15884*beta*lambda*sigma^39
  -6859*lambda^2*sigma^49
  +14440*beta^4*sigma^58).
```

The constant bracket term is nonzero, so `lambda != 0` gives exact selected
primary order `115` for every specialization of this displayed two-parameter
control. The leading coefficient is `-103680*lambda^2`; there is no hidden
degree-drop or leading-coefficient cancellation in this chart. The arithmetic
prediction also checks:

```text
M*(D-k-1)-b = 4*(42-10-1)-9 = 115.
```

This is a local primary resultant statement. It does not control the opposite
chart, global common components, or total affine/projective polar count.

## Replay and critical-count qualification

The exact command returned:

```text
python3 research/r30-general-polar-rules/check_admissible_weight_retained_prefix.py
PASS (u,v)=(2,19), q=3 retained-prefix sparse control
normalized rows: P_hat = w^2 + lambda*t^9 + O((t^9)^2)
primary projective polar order: 115
toric prediction M*(D-k-1)-b: 115; beta=0 affine critical count: 49
broader native/source/Keller uniformity: OPEN
```

The companion sparse-seed checker also passes and records `(115,49)` for the
`beta=0` seed:

```text
python3 research/r30-general-polar-rules/check_toric_primary_critical_determinant.py
PASS R30 sparse toric primary/critical determinant theorem
... (2,9,10,2,115,49)
```

The `49` count must be read as the sparse `beta=0` member (or as the recorded
arithmetic control), not as a uniform count for all retained-prefix
specializations. An independent Sage ideal-colength check gives affine
critical-scheme length `49` for `beta=0,lambda=1`, but `67` for
`beta=1,lambda=1` (the latter has a torus saturation length `58` plus the
axis contribution). The candidate's checker does not assert a `49` count for
`beta != 0`; no mathematical repair to the resultant claim is needed. If the
phrase “the same control” was intended uniformly, it should be narrowed to
the sparse `beta=0` member.

## Verdict and scope

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: exact support reconstruction, `(u,v)` and q arithmetic,
  retained-prefix cancellation, t-valuation expansion, chart Jacobian,
  homogeneous Phi/F/G factorization, exact resultant and order-115 claim
  for every displayed specialization with lambda != 0, plus the P-only
  sparse beta=0 `(115,49)` control.
FIRST UNSUPPORTED BRIDGE: identifying this square-completed P-only control
  (or its ramified chart) with every native q=3 RNS/Keller source, and
  extending the local primary order to a global polar budget. Those bridges
  remain explicitly OPEN.
SCOPED REPAIR: the author lane applied the bounded metadata/output repair
  during review, qualifying affine count 49 as beta=0/sparse-only and
  changing the checker label accordingly. No checker identity or resultant
  mathematics changed; no further repair is required.
CONDITIONAL SUFFIX: the displayed family and order-115 local calculation may
  be consumed only after separately proving source/chart applicability and
  any global properness or opposite-chart hypotheses.
NON-CLAIMS: no uniform native coefficient-image result, no Keller mate, no
  source-to-chart theorem, no global resultant budget, and no JC2 conclusion.
```
