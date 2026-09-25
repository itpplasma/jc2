# Independent review: frozen shortlist-08 statement

## Freeze

Reviewed the frozen author packet before interpreting the add-only corrigendum.

- Base commit: `d8e6952f4591741faedeaf6854de2a6246be9545` (current `HEAD`).
- Frozen candidate patch: SHA-256 `7d6fbc205683c2cb0cf50bccac7e531e9cea9f797e58327ef2fa6df3f00862cc`.
- Frozen `result.md`: `d173bdc76c775551ff750b6cb2d38a0488f8dc10aeac229f6860feef83b82e06`.
- Frozen `verify_residue.py`: `4452562bf8737ac9d2a1b8bd9479e4bed8ed6db3bd28088f092388961bbdb9f3`.
- Frozen `freeze.json`: `b246d357e78b46a5fb487f957d8115e8410424a165bc988ac661fd016aad77a1`.
- Every path/hash in `freeze.json` matched. The two archived support files at ref
  `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` also matched their pinned hashes.

## Verdict

**FAIL WITH SCOPE** for the all-layer/new-scalar claim. The coefficient identity
and the hostile-control calculation are correct. The claimed support cone and
the resulting novelty/invisibility conclusion omit one cone inequality for
each factor. With both inequalities imposed, the scalar is exactly
`J(P,Q)(0,0)`.

## Exact support intersection

For a supported `a_{k,m}`, the source monomial conditions are
`k+3m >= 0` and `k+2m >= 0`. For its R-partner `b_{1-k,-m}`, they are
`1-k-3m >= 0` and `1-k-2m >= 0`. Put
`alpha = k+3m`, `beta = k+2m`. All four conditions say
`0 <= alpha <= 1` and `0 <= beta <= 1`. Since alpha and beta are integers,
each is 0 or 1. The complete possibilities are:

| alpha | beta | (k,m) | monomial `x^(k+3m)y^(k+2m)` | R multiplier |
|---:|---:|---:|---|---:|
| 0 | 0 | (0,0) | 1 | 0 |
| 0 | 1 | (3,-1) | y | -1 |
| 1 | 0 | (-2,1) | x | 1 |
| 1 | 1 | (1,0) | xy | 0 |

Thus the only nonzero contributions are
`a_{-2,1} b_{3,-1} - a_{3,-1} b_{-2,1}`. The proposed `R_k` support
for every `k >= 2` is false: `a` also requires `m >= ceil(-k/3)`, not just
`m >= -floor(k/2)`. Pairing both factors leaves no integer support for
`k=2` or `k>=4`; only `k=3,m=-1` survives among `k>=2`. For the claimed
high-layer term `t^k D^-floor(k/2)`, the source cone itself fails for every
`k>3`, so it is not a source monomial available to this argument.

## K and coefficient extraction

The coordinate conversion is `x=D/t^2`, `y=t^3/D`, with
`dx wedge dy = -dt wedge dD/D`. Hence `J_xy(P,Q)=1` is equivalent to
`P_t Q_D-P_D Q_t=-1/D`. Multiplying by `t` and collecting the coefficient
of `t^n` gives exactly (K), with right side `-D^-1` at `n=1` only.
For the `D^-1` coefficient at that layer, a term pair has exponents
`m` and `-m`; its multiplier in (K) is
`k(-m)-(1-k)m=-m`. Equating to `-1` proves (R). These steps are valid.

By the four-pair table, (R) is
`P_x(0,0) Q_y(0,0)-P_y(0,0) Q_x(0,0)`, which is precisely
`J(P,Q)(0,0)`. This is the first load-bearing failure: the cone-sharpening
paragraph that keeps only one inequality for each of `a` and `b` asserts
unbounded paired layers. The subsequent claims that R is invisible to every
fixed jet and is a new source-global test therefore do not follow.

## Hostile control and surviving scope

Ran the frozen `verify_residue.py`. It completed its exact SymPy/rational
checks: the shortlist-01 control has R value 0 and `J(P,Q)(0,0)=0`; `(x,y)`
gives 1 and `(x,2y)` gives 2. The extraction routine applies the stated
integer exponent map to each exact polynomial monomial. The hostile control
check is valid, but since R is the origin Jacobian it only rechecks the
control's already reported vanishing Jacobian there. It does not rule out its
valuation pattern for an exact Keller pair beyond the elementary consequence
that an exact Keller pair has `J(0,0)=1`.

The chart substitutions and coefficient towers are compatible with the
exact Jacobian equation, but do not rescue the asserted independent
all-layer test. The frozen result correctly disclaims an actual exact Keller
pair with the hostile pattern and any JC2 conclusion. No claim beyond this
specific scalar identity/control survives as new evidence.

VERDICT: FAIL WITH SCOPE
REVIEWED SCOPE: frozen shortlist-08 result and exact control verifier
FIRST BAD BRIDGE: using one of the two source-cone inequalities per factor
to assert infinitely many paired supports in R
EVIDENCE: complete integer intersection above; R = J(P,Q)(0,0); verifier output
REPLACEMENT ARGUMENT: none needed for identity; R is the origin Jacobian
CONDITIONAL SUFFIX THAT SURVIVES: (K), (R), exact control values, chart transports
UNNECESSARY DEPENDENCIES: archived unbounded-support and source-jet results for R
NON-CLAIMS: no existence/refutation of an exact Keller pair with the signed pattern; no JC2 result
REOPENING CONDITION: an add-only correction may retain R as the origin-Jacobian coefficient, but any independent all-layer claim needs a different extraction whose full paired cone has unbounded support

## Add-only corrigendum audit

The correction packet is independently frozen by `repair-freeze.json`:

- Prior author freeze SHA-256: `b246d357e78b46a5fb487f957d8115e8410424a165bc988ac661fd016aad77a1`.
- Corrigendum SHA-256: `0615bcd823d1de96fba10700868eca7d3a9112d17ae2ca0d8556641fd418a999`.
- Add-only patch SHA-256: `06d0590d98db47fd50823f23257d9617dfc668476a88b3200bbe4ff1326a5b25`.

`git apply --stat` parses the patch as one new 64-line file, `corrigendum.md`.
The original result, candidate patch and freeze retain their pinned hashes.
The correction's two integer cases (`k>=1` and `k<=0`) correctly solve the
same four inequalities and give precisely the four pairs in the table above;
the `m=0` pairs vanish. Its identification of the two remaining terms with
the source-origin Jacobian is exact. Its claims that the all-layer reading
fails and that the hostile control does not imply anything about exact-J
factor valuations are properly scoped.

**Corrected-statement verdict: PASS.** The corrected claim is that this
projection is the origin-Jacobian coefficient, not a new all-layer theorem.
The original frozen result remains **FAIL WITH SCOPE** for its advertised
all-layer novelty. The add-only corrigendum supplies the exact repair and
does not alter that frozen artifact.
