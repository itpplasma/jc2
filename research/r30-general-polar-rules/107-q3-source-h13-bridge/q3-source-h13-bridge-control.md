# q=3 literal-source to H1--H3 bridge: transformation audit

19 September 2026. **FALSIFY/REPAIR — EXACT-COMPUTATION-SCOPED.** This
bounded note audits the red source/passport implication behind
`R30_Q3_ACTUAL_RECTANGLE_FIXED_CELL_CONSUMER`. It does not edit `PLAN.md`,
`docs/proof-graph.yaml`, or `docs/route-ledger.md`. None of the controls below
is a Keller pair, so this note is not a counterexample to JC2.

## Claim and exact target

The consumer's simultaneous hypotheses are:

```text
H1  J(P,Q)=1, supp(P) subset [0,4]x[0,6], [x^4 y^6]P=1.
H2  actual Q rectangle [0,2s]x[0,3s], nonzero northeast corner,
    and an odd-scale representative after legal even target shears.
H3  literal packet-13 data: q=3, ell=0, r=2, maximal degree-six face,
    finite normalized root, removable constant prefix, lambda != 0,
    separated roots, affine submersion and reduced fibers, finite smooth
    contacts, no common polar component, and the 24-unit budget.
```

The intended bridge is a universal implication from the literal RNS
`q=3, ell=0, r=2` reductions and `J(P,Q)=1` to H1--H3. The existing RNS
notes establish the Laurent root and its common prefix only after a
maximal-span face is assumed; they do not establish this whole implication.
The present control tests whether the permitted elementary source/target
operations can fill the missing premises.

## Exact source-translation audit

Use the primitive q=3 carrier

```text
H = y^2 (x^2 y - 1),
K = H + y + xy,
P_prefix = K^2 + K + x.
```

`P_prefix` lies in `[0,4]x[0,6]` and has corner coefficient one. In the
literal chart `x=tZ`, `y=t^{-2}Z^{-1}`,

```text
t^4 K = (Z-1)/Z^2 + t^2/Z + t^3.
```

After a legal source translation `y -> y+c`, the exact transformed carrier
still has face `(Z-1)/Z^2`, but substitution
`Z=1+a_2 t^2+a_3 t^3` gives

```text
[t^2] t^4 K(y+c) = a_2+c+1,
[t^3] t^4 K(y+c) = a_3+1.
```

Thus its approximate common prefix begins
`Z=1-(c+1)t^2-t^3+O(t^4)`, for every `c`; the prefix is not made constant.
For the full `P_prefix=K^2+K+x` branch, put `A=t^4K`; its zero equation is
`A^2+t^4A+t^9Z=0`. Since `A=O(t^2)` on the displayed branch, the `t^2`
and `t^3` coefficients of this equation force the same two cancellations
`a_2+c+1=0` and `a_3+1=0`; the extra terms first enter at order `t^4`.
Therefore source translation covariance cannot justify the H3 “removable
constant prefix.”

An `x -> x+c` translation is also a polynomial automorphism and preserves
the bidegree box, but it is not torus-compatible: the transformed carrier
has

```text
lim_{t -> 0} t^2 [t^4 K(x+c)] = c^2/Z^3,
```

so it acquires negative toric order and leaves the literal q=3 chart. The
source translations therefore preserve neither the full packet chart nor the
prefix premise automatically.

The attained corner is another independent premise. The four-term control

```text
P_leak = H^2 + 2x = x^4y^6 - 2x^2y^5 + y^4 + 2x
```

has the box and corner one, while `P_leak-x^4y^6` remains inside the upper
box and has zero corner. Affine source translations preserve the top
bidegree coefficient, so they cannot create an absent corner. Upper support
bounds in the literal reductions are consequently not an attained-corner
theorem.

## Residual versus submersion

The same four-term `P_leak` has exact terminal expansion

```text
t^8 P_leak(tZ,t^-2 Z^-1) = ((Z-1)/Z^2)^2 + 2t^9 Z,
Z=1+t^4W  =>  W^2 + 2t + O(t^3).
```

It therefore realizes the normalized square face, constant prefix, and a
nonzero direct scalar (`lambda=2`) at the displayed local scale. Nevertheless
its gradient ideal is proper; an exact lexicographic basis is

```text
9x - 4y^4,
8y^9 - 27.
```

Hence it has affine complex critical points and cannot be the first component
of a Keller pair. This is the smallest useful control here for the logical
separation “nonzero residual does not imply affine submersion.”

Conversely, the packet coefficient identity is `lambda=b1+d0`. Its zero
specialization is exactly `P_zero=H^2`, whose gradient derivatives have the
nonconstant common factor `H` (indeed their gcd is `2y^3(x^2y-1)`). Thus
support, corner, and face normalization do not imply `lambda != 0`; and
`lambda != 0` does not imply submersion. The 24-unit budget and reduced-fiber
hypotheses are separate global inputs, not consequences of these local rows.

## Target-shear boundary

For any polynomial `R` and integer `r>=1`, the triangular target move

```text
Q_new = Q - beta P^r,
Q     = Q_new + beta P^r
```

preserves `J(P,Q)` and `C[P,Q]`. It does not automatically preserve H2 or
the Q-side portions of H3. With `P=P_leak` and
`R=x^(4r-1)y^(6r-1)`, the exact control
`Q=beta P^r+R` has old rectangle `[0,4r]x[0,6r]` and nonzero old northeast
corner, but the legal shear leaves `Q_new=R`, whose old corner vanishes and
whose actual degrees drop. A selected remainder can instead land on an odd
rectangle (for example `x^(4r-2)y^(6r-3)`), but that is extra source data, not
a consequence of the shear. An arbitrary legal shear can even leave a
declared box: `Q=x^2y^3+P_leak^2` has the same Jacobian as `x^2y^3` but exceeds
the `[0,2]x[0,3]` box.

The P-side prefix, residual, and submersion properties are unchanged by a
Q-shear because P is unchanged. The actual Q scale, corner, opposite face,
fiber labels, and every packet calculation that indexes Q rows must be
restarted after the shear. This is exactly the boundary in the reviewed
100/101 lemma; target-shear legality is not an H1--H3 transport theorem.

## Repaired theorem and first unresolved implication

The strongest source-faithful statement currently justified is conditional:

> If a literal source already has the attained normalized P corner, the
> actual Q scale/corner, the maximal face
> `C(Z)^2=gamma^2 Z^(-4)(Z-alpha)^2` with `alpha*gamma != 0` (here
> `gamma^2` is the old `x^4y^6` face coefficient, so H1 normalization gives
> `gamma^2=1`), a nonzero
> direct row, and a constant common prefix, then an invertible diagonal
> source/target scaling with `a^2b=alpha` transports it to the packet chart.
> It preserves J, bidegree supports, finite-root multiplicities, and
> submersion. The direct scalar changes by the nonzero factor
> `mu/(ab)`, and the prefix changes by
> `h_new(t)=alpha^(-1)h(t/(ab))`; hence diagonal scaling removes no
> nonconstant prefix. If an even target shear is then used, all H3 premises
> involving Q must be re-established for the new representative.

This is a legal normalization lemma, not a passport theorem. The first open
implication remains

```text
literal q=3 RNS Keller passport/source
  => H1 attained corner and H2 actual scale/corner
  => H3 maximal face, lambda != 0, removable prefix, submersion/fibers,
     finite contacts and budget 24.
```

The smallest exact controls above refute every attempted shortcut through
support, affine translations, local residual rows, or target-shear legality.
They do not refute the full implication with all original RNS and Keller
equations; a genuine critical-point-free Keller source with a bad prefix or
zero residual would be required for that. Until such a source witness or a
source-faithful proof appears, the fixed-cell consumer remains conditional.

## Evidence and replay

Independent checker:

```text
python3 research/r30-general-polar-rules/107-q3-source-h13-bridge/check_q3_source_h13_bridge.py
```

Observed output:

```text
PASS attained-corner boundary and affine source translation
PASS source translation prefix law and q=3 chart boundary
PASS lambda/residual and submersion are independent conditions
PASS target-shear J/algebra preservation versus H2/H3 support loss
scope: exact non-Keller controls; no universal source-to-H1--H3 bridge
```

The checker uses exact SymPy polynomial identities and a Groebner-basis
critical-point certificate; it uses no floating point or network input. Its
finite controls do not certify any universal geometric implication.
