# Source-degree upper bound: immediate falsify

2 October 2026. Consumer: `W16_SCOPE_ASSEMBLY / U2`. Mode: DISCOVER;
FALSIFY exit. Outcome: scoped no-go for this candidate as an intermediate
producer. The proposed inequality is the already-audited all-prime source
budget target and is equivalent, on the stated domain, to excluding every
actual source with nonempty missing boundary. It is not a new bound supplied
by the infinity ledger.

## Quantified claim and exact source map

Before: for every hypothetical nonautomorphic Keller pair `P,Q in S=C[x,y]`
with `J(P,Q)=kappa in C*` and nonempty actual missing boundary
`M_1,...,M_r` (`r>=1`), prove in one common generic determinant-one linear
source frame

```text
d <= mu + sum_i q_i f_i deg(Gamma_i),
d=max(deg P,deg Q),
R=C[P,Q] subset S, K=Frac(R), L=Frac(S), mu=[L:K].
```

Keep the literal same `R,K,L`; let `A` be the integral closure of `R` in
`L`, `Y=Spec(A)`, and `pi:Y -> Spec(R)` the finite normalization map. The
`M_i` are all actual affine divisors of `Y` omitted from the polynomial source
`X=Spec(S)`, and `Gamma_i=pi(M_i)` with actual residue degree `f_i`;
`q_i=-v_(M_i)(x)>0`. Use the enlarged common generic source frame chosen
simultaneously for every `M_i` and every target-infinity valuation, not a
frame selected per chart. Chart ramification remains `e_chart=s*e_M` and is
not identified with a target-infinity index. Normalize
`P2_[1:P:Q]` in `L`; let `W_j` range over **all** primes above its line at
infinity and put `E_j=e(W_j/Linf)`,
`F_j=[C(W_j):C(Linf)]`, and `m_j=-v_(W_j)(x)`. These `W_j` are distinct
from the affine missing primes and their chart/cover fields.

After checking the conventions against the frozen norm-at-infinity packet,
its complete actual-source identity and strict bound are

```text
d = sum_i q_i f_i deg(Gamma_i) + sum_j F_j m_j,
m_j >= E_j+1 for every j,       sum_j E_j F_j = mu.
```

The set of `W_j` is nonempty since `mu>=1`; hence
`sum_j F_j m_j >= mu + sum_j F_j >= mu+1`. Therefore every source in the
proposed `r>=1` domain satisfies the strict reverse inequality

```text
d >= sum_i q_i f_i deg(Gamma_i) + mu + 1.
```

## Falsify result and first unsupported bridge

The requested upper bound and the reviewed identity cannot both hold for any
source in the quantified domain. More exactly, the universal upper-bound
statement implies that there is no actual Keller source with `r>=1`; if there
is no such source, the universal statement is vacuous. With the established
`r=0` Keller automorphism case, this is exactly the missing-boundary
exclusion (W16), not an intermediate source-degree producer. The first
unsupported bridge is thus the proposed whole-polynomial-source
degree/image-degree comparison itself: proving it would already prove the
conclusion it was meant to help establish. No norm, different, adjunction,
or complete divisor rewrite supplies an independent upper estimate; the
complete divisor rewrite gives the strict lower estimate above.

The required controls remain controls only. `(P,Q)=(X,Y+X^2)` has `r=0`
and defeats the inequality outside the claim's domain; it is not a
counterexample to the `r>=1` assertion. The finite singleton normalization
`pi_d(a,t)=(a,t^d+a*t)` has valid local counts but is not the polynomial-plane
source `Spec(C[x,y])`. `(X^2,Y^2)` drops the exact constant-Jacobian
hypothesis. None falsifies the full Keller-source statement. The actual
source infinity identity is the decisive reason to exit; no profile search
or synthetic ledger can change this implication.

## Conditional suffix, non-claims, and review status

Conditional suffix: if a valid theorem independently excludes every actual
`r>=1` source, this upper-bound sentence holds vacuously. The reviewed
identity itself also yields the necessary condition
`sum_i q_i f_i deg(Gamma_i)+mu+1 <= d`; it does not exclude singleton or
multiple-prime sources. This result does not construct an actual
nonautomorphic Keller source, prove JC2, or promote any mathematical status.

The all-prime identity and `m_j>=E_j+1` have a prior independent PASS review
for their stated actual-source scope. This worker note records the logical
equivalence/no-go; it is not a fresh independent review of a decisive new
theorem. No shared state was edited. No tests, commits, or pushes were made.

## Frozen provenance

- Base commit: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
- Tracked worktree patch SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty).
- Decisive input `research/jobs/W16_REFILL/global-source-budget/all-prime-degree-upper-bound/result.md`:
  SHA-256 `876730cfe8f26878d3f78dde2daddbf3ef0541ba3710ddd0b4a0005b2a36f21a`.
- Independently reviewed actual-source identity
  `research/jobs/W16_REFILL/boundary-prime-count/single-prime-norm-divisor/astra-xhigh-20260926T013522Z/result.md`:
  SHA-256 `2b3bf5cfe768f1ed4e4917266372ceb0b3cbf8f22ebc30190577047520561a89`.
- Its independent review verdict is PASS in
  `research/jobs/W16_REFILL/boundary-prime-count/single-prime-norm-divisor/astra-xhigh-20260926T013522Z/review-astra-xhigh/review.md`.
- Synthesis source `research/coord-20260926/proof-paths/w16-assembly.md`:
  SHA-256 `9830e9b197dcf5cbac48eb528e576ad84e85ef0c443e53da2156f7658e8a5d10`.
