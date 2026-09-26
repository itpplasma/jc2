# R7 E=0 chain (3,9,3): reduced exact square system and source-transfer audit

23 September 2026. **OPEN.** This packet does not exclude the chain and does not
construct an actual Keller source. It records a smaller exact necessary system
for the old Lemma-R polynomial family, and identifies the first missing
original-source implication for the currently reviewed R7 tools.

## Exact chain model

The assigned residual is the length-three monic cubic chain from
`research/coord-20260922/bb4-r7-chain-3-9-3-henon/proof.md`:

```text
E(s) = s^3 + e2*s^2 + e1*s + e0
B(u) = u^3 + b2*u^2 + b1*u + b0
A(x) = x^3 + a2*x^2 + a1*x + a0
X(s) = s + B(E(s))
Y(s) = A(X(s)) + E(s)
```

It parametrizes a coordinate line before the Lemma-R intersection condition.
The condition is `Y(s)=c(s-a)H(s)^2`, with `deg H=13`, `H` squarefree,
and `H(a)!=0`. Since `Y` is monic of degree 27, absorb the nonzero scalar in
`H` and take `c=1`, `H` monic.

The equation system can be reduced without losing any candidate:

1. Translate the line parameter so its distinguished simple root is `s=0`.
2. Translate the intermediate variable `u=E(s)` to set `e0=0`, compensating
   in `A` and `B`; this leaves the polynomial `Y(s)` unchanged.
3. Translate `x` to set `b0=0`, again compensating in `A` and preserving
   `Y(s)`.
4. Now `E(0)=B(0)=X(0)=0`; the root equation `Y(0)=0` forces `a0=0`.

Thus every candidate is represented in the six-parameter family

```text
E = s^3 + e2*s^2 + e1*s
B = E^3 + b2*E^2 + b1*E
X = s + B
A = X^3 + a2*X^2 + a1*X
Y = A + E
```

and `D=Y/s` is monic of degree 26. The top 13 coefficients of a monic square
`H^2` determine the coefficients of monic `H` recursively. The remaining
coefficients in degrees 0 through 12 give 13 polynomial equations in
`(a2,a1,b2,b1,e2,e1)`. This is a necessary system only; it deliberately omits
the open conditions that `H` be squarefree and `H(0)!=0`. A unit ideal over
`Q` would therefore exclude the candidate; a nonunit ideal would need those
conditions checked.

## Computation

`square_system.sing` constructs the quotient and recursive equations directly
in Singular over `Q`. `recurrence_control.sing` independently checks the
square-recursion behavior on an exact monic square and on its `+1` mutation;
it reports remainders 0 and 1, while an independent gcd check gives degrees
13 and 0.

The six-variable rational `std(I)` and `slimgb(I)` runs both reached the
two-minute timeout after constructing 13 equations. No unit-ideal or
nonunit-ideal result was obtained. These timeouts are not evidence for either
emptiness or existence. The earlier 22-variable formulation in the bb4 packet
also did not finish. Each basis choice has a frozen executable:

```sh
timeout 120 Singular -q research/autonomous-20260923/campaign-r7-e0/square_system_std.sing
timeout 120 Singular -q research/autonomous-20260923/campaign-r7-e0/square_system.sing
timeout 20 Singular -q research/autonomous-20260923/campaign-r7-e0/recurrence_control.sing
```

## Transfer audit against reviewed R7 results

The original-source zero-excess theorem `C_20260922_ZERO_EXCESS_OREVKOV_EXCLUSION`
excludes an actual Keller source if its Orevkov quotient `O(W)` is abelian.
Theorem 1' also gives a weighted meridional-rank necessary condition. Neither
theorem identifies `O(W)` for the (18,27) chain carrier. The closest reflected
one-component result, Lemma R / Theorem P in
`research/coord-20260922/bb1-r7-u1star-uniform/proof.md`, closes the `e=1`
chain and explicitly leaves `e>=3` to an orbit-coordinate argument. Its
remaining `U1*` complement-group question for the (18,27) profile is still
open; the exact (6,9) computation cannot be transferred to this degree.

The source-preserving active-core theorem is a valid consumer once a
source-labelled set of local branch factors generates transitively in one
common tube frame. The chain supplies 13 nodal points in its reflected
component, so reviewed Orevkov branch separation applies locally. It does not
supply ordinary generation by those local factors. The reviewed hostile
control `C_20260923_R7_FIXED_CORE_SETWISE_LOCAL_CONTROL` shows that coherent
local tubes, disjoint branch factors, and the saturated Euler ledger alone
need not preserve their common fixed-sheet core under an unacquired
cross-branch longitude. `C_20260923_R7_TUBE_LONGITUDE_CONTROL` further requires
acquisition of the full local groups at every puncture encircled by a
connector. This is the first unsupported bridge for a retained-sheet
exclusion of this chain.

The reviewed retained-fibre exclusions have a different exact support:
the nodal cubic `y^2=x(x+1)^2`, the cusp cubic
`(y-1)^2=(x+2/3)^3`, and specified active vertical lines. Their marked
presentations and branch corridors do not apply to a single reflected
(18,27) component with 13 self-nodes. No presentation or source-labelled
peripheral comparison for the latter is supplied by those results.

The reviewed R5 whole-boundary Stein argument requires an irreducible,
non-special, coprime `T(r,s)` marked end and specified singular missing-prime
quotient caps. The R6 prime-companion bridge requires the literal
`(4,2s)`, intrinsic `I=1` end. The (18,27) chain has neither admitted marked
end, and its proposed R7 support is reducible; importing a cap, framing, or
Stein trace from either contract would create data absent from this source.
The C3 smooth-normalizer control also supplies no plane-source boundary or
marked cap.

Accordingly, the reviewed principles do not exclude the actual reducible R7
`(3,9,3)` cell on their current hypotheses. A theorem-sized next step would
need one of: (i) a characteristic-zero certificate for the 13-equation
necessary ideal, (ii) a source-specific proof that the common-tube factors
generate and hence activate the fixed-sheet consumer, or (iii) a literal
original-source cap/Stein construction whose marked clauses are derived for
this non-coprime reducible support. The task-relevant proof dependency remains
OPEN.

## Freeze

Initial source-read commit: `074c19167d450cd768108b2b6c9b96eec5ab729c`.
Freeze base: `d23f3842787691667a51614eedc15eee6fb96887`. The checkout and
`origin/main` advanced after that source cutoff; the 21 tracked proof inputs in
`freeze.json` are byte-identical at the freeze base, observed checkout, and
observed `origin/main`. This packet owns only this directory; no authority
document, index, plan, graph, or ledger was changed by this packet.
