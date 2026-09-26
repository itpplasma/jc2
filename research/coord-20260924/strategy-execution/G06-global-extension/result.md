# G06 — simultaneous full-normalizer extension

24 September 2026. Mathematical execution result; no authoritative status or
graph changes. This is an exact characterization and a no-go for treating
simultaneous source-coordinate regularity as an intermediate producer. It is
not a counterexample to JC2 and does not prove a new extension theorem.

## Claim and carrier

Let `F=(P,Q):U=A^2_(x,y) -> A^2_(P,Q)` be an actual plane Keller pair over
`C`, with `J(P,Q)=kappa in C*`. Put `R=C[P,Q]`, `S=C[x,y]`, `L=Frac(S)`,
and let `A` be the full integral closure of `R` in `L`. Write
`X=Spec(A)` and let the original source be its open subset `U`; the reduced
boundary is `E=X\U=union_i E_i`. The cited source theorem gives `A subset S`
and the open immersion `U -> X`.

## Exact valuation test; it is terminal strength

Since `A` is a normal Noetherian domain, it is the intersection of its
height-one local rings in `L`. Both `x` and `y` are already regular at every
height-one point in `U`. Therefore

```text
x,y in A
  iff v_Ei(x) >= 0 and v_Ei(y) >= 0 for every missing height-one prime E_i.
```

This is the precise simultaneous all-prime criterion supplied by divisor
bookkeeping. On this carrier it is equivalent to the terminal conclusion:

```text
x,y in A  iff  A=S  iff  U=X  iff  E is empty  iff  F is an automorphism.
```

For the first implication, `A subset S` is part of the actual-normalizer
theorem, while `x,y in A` gives `S=C[x,y] subset A`; hence `A=S`. The open
immersion is then an isomorphism, and the actual finite normalization map
`X -> Spec(R)` is the original `F` on all of `A^2`. It is finite and etale
because its Jacobian is the unit `kappa`. Its connected complex source is a
finite etale cover of the simply connected `A^2(C)`, so it has degree one.
The project's exact suffix then gives all four polynomial inverse identities.
Conversely, if `F` is an automorphism, `R=S=A`; equivalently `E` is empty.

The same conclusion holds if a named finite set of elements of `A` is shown
to generate `C[x,y]` as a `C`-algebra: that assertion again places both
original generators in `A`. A single extended polynomial, or an arbitrary
one-coordinate extension, is not enough. Any useful weaker consumer would
need a separately proved implication from that weaker membership to a named
nonterminal theorem; none is supplied by the intersection formula.

Thus the missing step is not another formulation of normality. It is a
source-specific proof of the simultaneous inequalities at every `E_i`, and
that proof would itself settle JC2. Local regularity at selected primes,
trace identities, or the identity
`A=L intersect intersection_i O_(X,eta_i)` do not supply those inequalities.

## What the reviewed plane ruling adds

The actual-source ruling supplies a useful simultaneous *pole* statement.
For a generic linear source coordinate `t=a x+b y`, it gives a morphism
`tau:X -> P^1` with `tau|U=t`, `tau^(-1)(A^1)=U`, and

```text
div_X(t pole) = tau^*([infinity]) = sum_i m_i E_i,
v_Ei(t) = -m_i < 0 for every missing prime E_i.
```

Consequently, if the boundary is nonempty, at each missing prime at least
one of `x,y` has negative valuation: otherwise the valuation inequality
would give `v_Ei(a x+b y)>=0`, contrary to `v_Ei(t)<0`. The offending
coordinate may vary with `E_i`; the ruling does not say that a fixed `x` or
`y` has a pole at every component. It does show why the `P^1` projection is
not a regular source coordinate on `X` and why merely placing every omitted
prime in one infinity fibre does not give membership in `A`.

This is the relevant plane-specific information: resolve the actual
polynomial map by point blowups over the source line at infinity, avoid the
finite set of exceptional images with the base point of a linear pencil, and
descend that pencil to the unchanged full normalizer. It identifies a common
pole divisor, but its coefficients are strictly positive rather than the
nonnegative valuations required by the proposed extension criterion. No
further all-order cancellation or pole-removal statement follows.

## Hostile-control audit

| Control | What it checks | Result for this route |
|---|---|---|
| S04, `docs/control-normalization.md` | An actual three-variable constant-Jacobian map has a smooth full normalization free of rank three; the source coordinate `y` belongs to that ring, while a lifted coordinate derivation has a genuine pole. | Refutes any unchanged dimension-free shortcut from finite freeness, smoothness, or extension of one source coordinate. It does not refute the plane ruling: in dimension three the source infinity is `P^2`, exceptional centers may be curves there, and the finite-point pencil-avoidance step is absent. The document labels its computation author-checked and independent review pending. |
| S20, `research/coord-20260924/row8c-negative-sector/proof.md` and `review-luna-low.md` | A rational full-`J` model has a fixed index-three nodal prime with arbitrarily negative `v_M(xy)` and a rational exact primitive. | Refutes pointwise valuation or exactness bounds based only on rational full-`J`/local-normalizer data. Its outputs have poles on `A^2`; its source open is `(C*)^2`, and its two omitted curves meet. It is not an original polynomial-plane Keller source, so it does not refute a theorem using simultaneous global polynomiality on one source. |

Neither control has been promoted into a synthetic plane source. A valid
producer must use information absent from both: one original polynomial pair
on all of `A^2`, together with a global relation that controls both
coordinates at every component of that pair's own full-normalizer boundary.

## Review handoff

**First unsupported bridge:** deriving `v_Ei(x),v_Ei(y)>=0` simultaneously
for all missing primes from the full Jacobian and currently reviewed local,
trace, or boundary data. Assuming this bridge is terminal: it is equivalent
to `E=empty`, hence to the four inverse identities.

**Valid suffix:** the normality intersection test; the equivalence of
simultaneous `x,y` extension with `A=S`; and, under the reviewed actual-plane
source contract, the common `P^1` projection with positive pole order at
every missing prime.

**Scope / status:** author proof of the displayed ring equivalence and
valuation implication, with the cited ruling retained at its existing
`PASS-WITH-SCOPE`. No independent review of this new synthesis has been
performed. No actual noninvertible polynomial Keller source or universal
extension theorem is claimed.

**Reopening condition:** identify a genuinely weaker, nonterminal membership
or compatibility statement with a reviewed consumer, or give a new
plane-source relation coupling `x,y` across all `E_i` that is not simply the
simultaneous no-pole hypothesis above. The producer must be checked on S04
and S20 at their exact scopes.

## Frozen sources

Checkout base and `origin/main` at start: `de4c2a107186eeec260021c83740fa3a409a2290`.
The worktree had unrelated untracked research at that base; none was edited.
SHA-256 pins:

| Input | SHA-256 |
|---|---|
| `docs/proof.md` (actual finite-normalizer contract, Theorems 2–3 and 6) | `fcf5feab4357cb00b28821aafbe53afd58478c5a0772f464b361b65b2bcc9534` |
| `docs/full-normalization-ruling.md` (current proof text) | `323082eafa97b020b9c9b925abfe1af85a613449091459873466e913d05f7a7c` |
| `research/coord-20260922/bp1-normalizer-ruling-pilot/review-luna-max/review.md` | `091d8053fa3ed1c49a1871c4d68d6f784247246f64f1e9a435b91252d3b0393d` |
| `docs/control-normalization.md` (S04) | `6f1d395498899927dd7a4ebea6fa3343e53e38d31cb2f975c287bfaffd6c14e5` |
| `research/coord-20260924/row8c-negative-sector/proof.md` (S20) | `c85c5074c2d2ef2861abe117acb87727c0b64261557045269907e27085b3d95f` |
| `research/coord-20260924/row8c-negative-sector/review-luna-low.md` (S20) | `462162ecb87d2dbcda4202248d771594978399d94f2a5de06e8e8f1d386bc989` |
| `research/coord-20260924/strategy-round/synthesis/idea-triage-draft.md` (G06 card) | `85cf566945578e44314e597cff2500aeeab517bceeea719482b98ba6ac407c3d` |
| `research/coord-20260924/strategy-round/source-index.md` (S04/S20 scope) | `f567c73d23eb6fd210a13e667062ed765c35af27d138f48ccef8726af1c7b3eb` |
| `docs/results-registry.md` | `dc4f4c3203b7ccab6111b141d2c6799906648565a5d4eea5a425170870801022` |

The exact result-file hash and the patch digest for review are recorded in
the adjacent `review-freeze.json`; the only intended new artifact is this
result and that freeze record.
