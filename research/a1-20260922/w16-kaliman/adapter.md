# Irreducible fibres on the same W16 source

22 September 2026. **INDEPENDENT-PASS-WITH-SCOPED-REPAIR**; the review's
scalar normalization repair is applied below.
Base: `f6a32fc40fafbd32a2098e8617a653afc511c728`.
This is a source adapter and an idea-selection constraint. Universal A1 and
unrestricted JC2 remain open.

## Claim and consumer

Let `R=C[P,Q] subset S=C[x,y]` come from a polynomial Keller pair. Let
`Y` be the normalization of `R` in `Frac(S)` and assume an admitted smooth
affine partial open `V=X union M subset Y`, where `X=Spec(S)` and `M=A1`.

There is a polynomial target automorphism giving generators `P1,Q1` of
the **same** ring `R` such that every fibre of `P1` on `X` is irreducible.
The same `X,V,M,Y` remain available for W16 admission. One can subsequently
apply the reviewed same-source linear normalization and recover W16 with
the new degrees. No old degree pair, common face, or approximate root is
preserved by this assertion.

Consequently, a universal A1 integrality theorem may be sought on this
irreducible-fibre presentation, provided it allows arbitrary new degrees
and does not silently reuse degree data from before the target change.
The theorem would still have to prove integrality over literal `C[A1,B1]`.

## Proof of preservation

First put `kappa=J(P,Q)` and apply the target scaling
`beta(P,Q)=(P,Q/kappa)`. Its Jacobian is one, as required in Kaliman's
primary theorem. Let `alpha_K` be the polynomial automorphism supplied
there and set `alpha=alpha_K o beta`. Then `P1=alpha1(P,Q)` has
irreducible fibres. Set `Q1=alpha2(P,Q)`.
The polynomial inverse of `alpha` gives both inclusions in

```text
C[P1,Q1] = C[P,Q] = R.
```

The normalization inside the same field `Frac(S)` is therefore literally
unchanged. Its selected open `V`, the source open `X`, and the prime `M`
are unchanged. The displayed finite map is only postcomposed with the
target automorphism. Its normal ramification indices and the smoothness
of the admitted source are unchanged. The chain rule multiplies the
Jacobian by the nonzero constant `det D alpha`.

The reviewed W16 source admission and same-source degree normalization
apply to this pair because they accept arbitrary source degrees. A linear
source change is an automorphism of `X`, so it preserves irreducibility of
every `P1` fibre. Constant target rescalings only relabel fibre values.
On a resulting admitted chart `theta1`,

```text
A1=P1 o theta1, B1=Q1 o theta1 in C[c,u],
C[A1,B1] = theta1^*(R),
J_(c,u)(A1,B1)=q*kappa1*u^(e-1).
```

The final equality of rings also follows by composing `alpha` and its
inverse on the chart. The retained-reciprocal consumer uses this literal
ring. It requires neither the old chart variable nor the old degrees.
This proves the claimed adapter.

## Consequences for the retained-pole proposal

The reviewed R28 theorem says that, for a nonsingular primitive `P1`, the
obstruction to polynomializing a **supplied** rational Hamiltonian mate is
its componentwise finite principal parts modulo the diagonal. It is zero
when every fibre is irreducible. A Keller component is nonsingular, and
irreducible fibres give the required primitive constant-field condition.

Thus an unmarked vertical-pole obstruction cannot be assumed nonzero in
every W16 presentation. After the target change above it is zero. This is
not an integrality result: a polynomial mate already exists in the Keller
hypotheses, and R28 supplies no reason why the chart variable is integral
over the two generated functions.

An argument that retains the entire selected boundary, or uses a different
joint `P1,Q1` obstruction, still has to produce new information. The
[marked-mate packet](../retained-pole-first-integrals/proof.md) isolates
one possible boundary condition; it does not construct the missing mate.

## The degree trap

If a target shear replaces `P` by `P+h(Q)` with `deg h * deg Q > deg P`,
the new degree pair has one degree dividing the other. Subtracting `h(Q)`
can return to the old pair and lose the irreducible-fibre property.
Therefore the adapter does not give a descent that preserves that property.
It does not resolve the historical Kaliman-to-RNS transfer obstruction.
Nor does it make the common face or the AR46 even-support hypothesis
automatic. Those are separate predicates.

## Sources and review boundary

- Kaliman, *On the Jacobian conjecture*, Proc. AMS 117 (1993), 45–51,
  [primary publisher record](https://www.ams.org/journals/proc/1993-117-01/S0002-9939-1993-1106179-7/).
  Read from cached `literature/kaliman-1993.pdf`, SHA-256
  `1b04d6b922f801976cbbcd093a6b89a94390bc749a5476be12ba0ba57aa979af`:
  theorem and constructive claim on p.45, shear construction on p.49,
  final target-coordinate choice on p.50. This is a theorem/application
  reading, not a new reconstruction of the entire primary proof.
- [W16 admission](../../frontier-prompts-20260922/W16-SOURCE-ADMISSION/02-proof.md)
  and its [scoped review](../../frontier-prompts-20260922/W16-SOURCE-ADMISSION/review-luna-20260922/review.md).
- [Same-source normalization](../../frontier-prompts-20260922/W16-DEGREE-COVERAGE/02-result.md),
  Theorem 1, and its [scoped review](../../frontier-prompts-20260922/W16-DEGREE-COVERAGE/review-luna-20260922/review.md).
- [R28 principal parts](../../r28-integrable-systems/02-native-polar-torsion.md),
  sections 1–3, and [independent review](../../r28-integrable-systems/review-20260920-luna-native-polar-torsion.md).
- [Historical degree obstruction](../../r20-kaliman-transfer/00-compatibility.md)
  remains applicable to preserving the old RNS presentation.

The new audit scope is the same-ring/source transfer and its consequence
for mechanism selection. The cited theorems retain their existing scope.
No computation is needed to replace the two explicit ring inclusions.

The [independent review](../retained-pole-first-integrals/review-luna-20260922/review.md)
passes this transfer after the explicit scalar-Jacobian normalization above.
That prescribed repair is applied here; the review retains the pre-repair
input hashes and its exact replacement, so both revisions are reproducible.
