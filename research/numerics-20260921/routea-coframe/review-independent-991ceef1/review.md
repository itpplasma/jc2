# Independent Route-A collar/coframe audit

## Frozen scope

The review input is the packet in
`research/numerics-20260921/routea-coframe/` as present at main
`991ceef1`.  The packet is untracked in this checkout and its README retains
the older source pin `293d91bc`; the input is therefore frozen by the exact
file hashes in `receipt.md`, not by that stale pin.  No packet file or
authoritative graph/PLAN file was edited.  The live proof-context consumer is
`A_20260921_SINGLE_MISSING_TRACE_REGULARITY`, whose status remains OPEN.

The reviewed claims are deliberately narrower than JC2:

1. For `x=t^-1`, `y=g(t)+t^(a+1)z`, with first nonzero coefficient
   `g=c_m t^m+...+c_a t^a`, `2<=m<=a`, the four displayed polynomials
   `y`, `H=x^(m+1)y-c_m x`, `xy`, and `K=x^m y` are collar-integral and
   satisfy the all-parameter bracket identity.
2. The packet's finite exact rank tables and mutation controls faithfully
   implement their stated bounded search.
3. The resulting negative conclusion is only that the proposed *linear*
   functional mechanism fails; the nonlinear decomposability/Pluecker and
   actual-source questions remain open.

## Independent execution

The clean-room oracle `independent_oracle.py` does not import the packet
scripts.  It expands a collar monomial into a Laurent dictionary in `(t,z)`
and computes coefficient-vector Poisson brackets directly.  It was run with
Homebrew `uv` and a pinned SymPy environment (`uv 0.11.25`, Python 3.14.6,
SymPy 1.14.0); commands and hashes are in `receipt.md`.

Results in `independent-results.json`:

- A symbolic `m,c` calculation gives the identity exactly.
- Arbitrary signed rational tails pass collar-integrality for all 120 pairs
  `2<=a<=16`, `2<=m<=a` (not merely the packet's fixed tail).
- The clean-room rank replay agrees with every one of the packet's 120 rows,
  field-for-field (`integral_dim`, bracket count/rank, augmented rank, and
  span flag).  This includes the duplicate `(a,m)=(2,2)` dense/pure profile
  encoded twice by the packet.
- The independently added endpoint `(a,m,D)=(6,6,8)` has `1` in the bracket
  span.  Every tested pure profile rejects `1` through `D=m+1` and first
  accepts it at `D=m+2`; the dense signed profiles have first order `m=2`
  and first accept at `D=4`.
- All 60 stored non-span left-null certificates were recomputed against the
  independent bracket matrices.  All annihilate every bracket and pair
  nontrivially with the constant.
- Replaying the packet scripts reproduces every result byte-for-byte,
  including the internal payload hashes.  The direct identity oracle has
  120/120 passes.  Wrong-coefficient and dropped-cancellation mutations have
  0 passing rows; dropping collar integrality makes the constant span at
  degree two; zeroing bracket constants keeps the constant out of the span.

The rank result is a bounded computation.  The replay does not turn the
finite pure/dense profile list into a theorem for arbitrary higher tails or a
universal lower-bound theorem for all collar-integral polynomials.  The
packet itself correctly records this non-claim.

## Algebraic audit

With the convention `{f,h}=f_xh_y-f_yh_x`, direct differentiation gives

```text
{y,H}  = c_m-(m+1)x^m y,
{xy,K} = -(m-1)x^m y.
```

Since `m>=2`, `m-1` is invertible in characteristic zero, and therefore

```text
( {y,H} - ((m+1)/(m-1)){xy,K} ) / c_m = 1.
```

The collar orders are also exact, with `z` of order zero:

```text
ord(y)  >= m,
ord(xy) >= m-1,
K       = t^(-m)g+t^(a+1-m)z,
H       = sum_(j=m+1)^a c_j t^(j-m-1)+t^(a-m)z.
```

Thus all four source polynomials are integral for arbitrary higher collar
coefficients.  The correction `-c_m x` in `H` cancels the only `t^-1` term;
the independent mutation leaves that term and fails.  The formula is not a
finite numerical pattern: it is an all-parameter characteristic-zero
identity and works over any such coefficient field with `c_m != 0`.

## Logical verdict

```text
VERDICT: PASS (at the packet's exact algebraic and bounded-computation scope)
REVIEWED SCOPE: all-parameter two-bracket identity; collar integrality;
  exact 120-row rank replay; D=8 endpoint; stored certificates; mutations;
  specification-to-code correspondence
FIRST BAD BRIDGE: none in the stated scope.  A bounded rank table must not be
  promoted to an all-collar/all-degree theorem.
EVIDENCE: independent clean-room oracle and exact packet replays above
REPLACEMENT ARGUMENT: not needed for the stated negative control
CONDITIONAL SUFFIX THAT SURVIVES: the nonlinear fibre
  Lambda^2(V_integral)->QQ[x,y] over 1 and its Pluecker/decomposable
  intersection remain a distinct live target
UNNECESSARY DEPENDENCIES: none for the identity; finite normalization,
  global etaleness, trace regularity, and source realization are not used
NON-CLAIMS: no single pair P,Q with {P,Q}=1; no actual Keller source
  exclusion; no one-prime normalization result; no trace regularity; no JC2
  conclusion
REOPENING CONDITION: only a source-faithful nonlinear test or a new invariant
  involving actual one-prime/global-etale data can reopen this route
```

The exact identity refutes the proposed linear residue functional: any linear
functional annihilating every bracket of collar-integral polynomials also
annihilates their displayed sum, hence annihilates `1`.  It does **not** put
`1` in a single decomposable bracket, and it says nothing about whether the
actual finite normalization/global-etale source ring realizes the relevant
collar subspace.  The proposed nonlinear/Pluecker intersection is therefore
not falsified by this packet and should be treated as the next distinct
source-faithful question, rather than by merely increasing the rank cutoff.
