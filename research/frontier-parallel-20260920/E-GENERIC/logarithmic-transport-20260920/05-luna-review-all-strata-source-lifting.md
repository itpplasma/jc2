# Luna review: all-strata logarithmic source lifting

20 September 2026. **PASS WITH SCOPE.** Theorem LS and the normalized
finite-boundary connection pass under the packet's actual-normalization,
open-immersion, characteristic-zero, and complete-nonproper-divisor
hypotheses. The review does not promote packet 01's polarized equation,
does not supply q-infinity bounds, and does not close E or JC2.

## Frozen inputs

```text
HEAD = 57a03d1359f6957bf681fbe620e203546c121bdd
```

| input | SHA-256 |
|---|---|
| `02-all-strata-logarithmic-source-lifting.md` | `05a70d643a1faf23dd2262807c064064fbf3f7d3f0616de4f2a756d5bcff6627` |
| `01-integral-polarized-equation.md` (consumer boundary) | `a228845fe6de951bed948a0943a9e1d11808b59a9776c069ac034ab43d1b1b1f` |
| `03-sharp-infinity-defect-and-bounded-kernel.md` (infinity control) | `46846723aeaad07ed3a89840283cd908f9162225f59b30103f138c9690d6e304` |
| `02-finite-multiplication-escape-luna-review.md` (distinct control; not this review) | `6122d1b415f358b0b8c6e29e5d909c189313c1214f64633d95956dcf8a1fa277` |
| `scripts/proof_context.py` | `6ec659cc6b4ef3b16b56242548d457433f915ee69a253dab5b5c36e6859d4d38` |

The similarly named finite-multiplication review is not evidence for packet
02; packet 02 is reviewed here for the first time.

## L1--L4: finite lifting and globalization

For a target DVR `(h)` and a normal source DVR `(s)` with tame ramification
index `e` and finite separable residue extension, tangency
`theta(h) in h O` extends through the unramified residue-field extension and
the tame relation `h=s^e`. It gives

```text
theta_tilde(s)/s = theta(h)/(e*h) in S,
```

so every integer lattice `s^n S`, including negative `n`, is preserved.
The derivation on the residue field is the unique separable extension; no
constant-residue-field assumption is used. For `e=1`, an omitted prime is
preserved only when the target derivation is tangent to its image. This
correctly retains unramified missing primes instead of confusing the
nonproper divisor with the ramification divisor.

On the normal surface `X=Spec(A)`, the source open `U=Spec(B)` is used as
an explicit hypothesis. The Keller frame makes `U` etale over the target;
ramified height-one primes are therefore missing, while points outside the
complete image `D` are etale. Height-one intersection in the normal domain
globalizes the local lift. Preservation of each missing prime follows from
the same valuation lattice, and preservation of the radical missing ideal
follows after localizing at each minimal prime. The no-isolated-missing-point
argument is valid for this original-plane open immersion: normal
codimension-two extension of `x,y`, followed by separatedness, would force
an isolated point back into `U`.

The converse is also sound. Preservation of a missing prime forces the
lifted derivation to send a local equation `h=s^e u` into `s^e A_E`; since
`v_E` restricts to `e v_h` on the target field, `h` divides `theta(h)`.
Reducedness of `Delta` then gives logarithmic tangency along every factor.

## L3: ordinary product and original-source membership

The trace identity

```text
Tr(theta_tilde(z)*a) = theta(Tr(z*a)) - Tr(z*theta_tilde(a))
```

preserves the codifferent. The same Leibniz argument preserves
`I_M^(-1)`, hence its **ordinary** product with `(A^vee)^2`; no reflexive
hull equality is used. At a missing height-one prime the orders are

```text
A^vee: 1-e,   I_M^(-1): -1,   Mcal: 1-2e,
```

including `e=1`; retained etale primes have order zero. Because all
height-one constraints on the original open are regular, normality of
`B=C[x,y]` gives `Mcal subset B`. Finiteness follows from finite fractional
`A`-modules and finite `A/R`. Residue degrees are not silently counted as
ramification indices.

## L4--L6: base-only connection and controls

After a legal generic target direction makes the reduced `Delta(t,q)` monic
and squarefree over `k=C(t)`, Bezout with `Delta_q` gives

```text
c = -Delta_t/Delta_q mod Delta,
V_c = D0+c Dq,
nabla_c(f)=D0(f)+Dq(c*f).
```

Clearing coefficients of `c` and the logarithmic quotient uses one base
scalar `s(t)`. Applying Theorem LS to `s theta_c` and dividing only after
base localization proves `V_c(N) subset N` and
`nabla_c(Mcal_k) subset Mcal_k`; it never divides by `Delta_q(P,Q)` on the
source. The `c_q` density term is the correct relative Lie derivative on
`f dq`, and residue-field traces/conjugates remain present.

The exact local controls replayed here were:

```text
LS controls: PASS (cusp, odd-n finite lattice, base-pole family)
```

They verify the cusp ideal identity and the displayed odd-degree formulas
for `n=5,7`; they do not replace the curve-level proof or make a Keller
example.

## Scope boundary and first unsupported bridge

The first unsupported implication is precisely the one the packet excludes:

```text
finite-boundary V_c/N/Mcal transport
  => regular transport across q=infinity
  => packet-01's bounded polarized equation or a bounded correction.
```

The finite-normalizer connection has no control over the pole conditions
`v_p(f)>=2m_p+1` and `v_p(a)>=m_p+1` at q-infinity. Packet 03's raw-infinity
criterion and trace-zero localized controls do not supply that bridge. Thus
the source-global implication “actual Keller source supplies packet-01's
`(r,a)`” remains open.

## Verdict

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: L1 tame DVR lifting with residue fields, negative lattices,
  and e=1; L2 normal-surface height-one globalization and prime/radical
  preservation; L3 ordinary fractional product and Mcal subset original B;
  L4 base-only denominator clearing and density connection; L5 cusp/odd-n
  controls; L6 finite-boundary versus q-infinity separation; L7 imported
  classical lifting scope and source hypotheses.
FIRST BAD BRIDGE: finite-boundary transport => q-infinity-compatible bounded
  lift / packet-01 equation; no such implication is proved.
CONDITIONAL SUFFIX THAT SURVIVES: Theorem LS, valuation-lattice/codifferent
  transport, original-source membership, and normalized finite-boundary
  connection under the named open-immersion and normality hypotheses.
NON-CLAIMS: no packet-01 solution, no q-infinity extension, no special-value
  extension, no E or JC2 conclusion, and no reflexive-product identification.
REPAIR: retain this exact finite-boundary scope; a future consumer must add a
  separate q-infinity/polarized argument before using LS for packet 01.
```
