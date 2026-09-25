# Independent audit: source-open denominator ideal

25 September 2026. **MATHEMATICAL PASS, contingent only on the final consumer
wording correction**. The live result now states the supported principal-ideal
scope. The earlier result hash recorded in the candidate's still-stale freeze
overclaimed that every route assuming a global denominator in `A` was ruled
out. The theorem proof itself passes: it establishes routine nonprincipality
of the actual boundary ideal and a valid common-denominator identity from the
two exact-J derivations. It proves no derivative stability or contradiction
for an actual Keller source.

## Carrier and hypotheses

The carrier is correctly stated conditionally: `R=C[P,Q]` is the literal
target subring of `S=C[x,y]`; `K0=Frac(R)`, `L=Frac(S)`, and `A` is the
integral closure of `R` in `L`. Since `J(P,Q)=kappa!=0`, the differentials
`dP,dQ` are independent, so `P,Q` are algebraically independent,
`R` is a polynomial ring, and `L/K0` is finite separable. Its normalization
`A` is finite over `R`; normality of `S` also gives `A subset S`. Neither
fact asserts `S` finite over `A`.

The assertion that `X=Spec(S)` is an open subset of `Y=Spec(A)`, with
nonempty complement the finite union of the actual boundary curves, is a
separate actual-source/normalization hypothesis. The frozen W16 admission
inputs state that carrier and its per-prime boundary coverage. The proof
uses `r>=1` explicitly. It does not replace `K_source` by any Kummer chart
field: each `p_i` and `b` live in `A` inside `L`. No chart-field identity or
source finiteness is needed for this theorem.

## Proof audit

The ideal `b=I_Y(D)=intersection_i p_i` is a proper radical ideal when the
boundary is the stated union of distinct prime divisors. Its
nonprincipality proof is correct. If `b=(g)`, then `X=D_Y(g)` and
`Gamma(X,O_X)=A_g`; under the actual open immersion this is `S`. The
restriction of `g` is a unit of `C[x,y]`, hence a nonzero constant. The
embedding `A -> S` makes `g` that same constant in `A`, forcing `D_Y(g)=Y`,
contrary to `D!=empty`. This argument uses only the affine-plane open and
its units; it does **not** use the exact Jacobian. Likewise, the generators
of `b` have no common zero on `X`, so they generate the unit ideal in `S`
and admit the stated Bezout coefficients `h_alpha`.

The exact-J derivations and both Bezout derivatives check out:

```text
delta_P = (Q_y/kappa)*partial_x - (Q_x/kappa)*partial_y,
delta_Q = -(P_y/kappa)*partial_x + (P_x/kappa)*partial_y.
```

They send `(P,Q)` to `(1,0)` and `(0,1)`, preserve `R`, and commute: their
commutator vanishes on `K0`, then on the finite separable extension `L`.
On every `D_Y(g_alpha) subset X`, they are regular because they restrict
from polynomial derivations of `S`. The overlap logarithmic-derivative
formula has the stated sign, and commutation gives
`delta_P(ell_(alpha,Q))-delta_Q(ell_(alpha,P))=0`.
Differentiating `sum h_alpha*g_alpha=1` separately by either derivation
gives exactly

```text
sum_alpha (delta_epsilon(h_alpha)*g_alpha
           + h_alpha*delta_epsilon(g_alpha)) = 0,
epsilon=P,Q.
```

These are identities in `S`; they do not place `h_alpha` in `A` or show
preservation of `b`.

For each `g_alpha`, the monic minimal polynomial over `K0` has coefficients
in `R`: they are integral over `R` and lie in the normal field subring
`K0`. Its derivative at `g_alpha` is nonzero in characteristic zero.
Applying `delta_P` and `delta_Q` gives, with the displayed negative signs,

```text
F_alpha'(g_alpha)*delta_P(g_alpha)
  = -sum_(j<d) (partial_P r_(alpha,j))(P,Q)*g_alpha^j,
F_alpha'(g_alpha)*delta_Q(g_alpha)
  = -sum_(j<d) (partial_Q r_(alpha,j))(P,Q)*g_alpha^j.
```

Both right sides lie in `A`. Thus the nonzero product
`D_b=product_alpha F_alpha'(g_alpha)` is a common denominator for these
two derivations on the chosen finite generator list, and
`D_b*delta_epsilon(g_alpha) in A` for both epsilons. The valuation bound at
every actual `p_i` follows. This is the packet's genuine exact-J consequence:
an explicit simultaneous denominator identity tied to the same pair and
chosen boundary generators. It is valid, but it gives no bound on the
vanishing order of `D_b`, does not make it a unit, and does not imply
`delta_epsilon(g_alpha) in A` or `delta_epsilon(b) subset b`.

The affine control is internally sound. The relation
`XW=Z(1-Z)` holds under the embedding; the surface is smooth; the opens
`D(X)` and `D(1-Z)` glue to the source `Spec(C[x,y])`; and the complement
ideal `(X,1-Z)` is prime with quotient `C[W]`. For `P=x,Q=y`, the lifts
are `partial_x,partial_y`, and `partial_x(Z)=y` has a pole at the boundary;
also `partial_x(X)=1` leaves the boundary ideal. Its scope limitation is
essential: `R_*=C[x,y]=S_*` is not contained in `A_*`, so `A_*` is not the
normalization of that literal target ring. The control refutes an inference
from open-cover exact-J algebra alone, not a stronger inference using the
actual-normalization inclusion `R subset A`.

## First unsupported inference and disposition

In the earlier version recorded by the candidate freeze, the final consumer
sentence said the result could rule out every nonempty-boundary route that
assumes one global denominator in `A`. That implication was unsupported and
contradicted by the theorem's own construction of `D_b in A`. The live result
has corrected the claim to routes requiring `b` to be principal (one-generated),
which follows from the nonprincipality proof. No unsupported bridge remains
in the core theorem or in the corrected consumer sentence.

The routine nonprincipality lemma and the exact-J denominator identity remain
distinct: the former alone gives the two-generator minimum, while the latter
is a valid finite cancellation identity but no boundary obstruction. The
packet correctly identifies the missing implication from local derivations
to preservation of `A` or `b`; the affine control does not fill that
source-specific gap. The all-source chart selector and W16 remain open.

## Freeze audit

The candidate base commit `7e1db32b30944d129a72fed76bbfc66fb66c661d` exists
and is an ancestor of current `HEAD`/`main` (`0265b273f8eb239c1f08e6df1e0d32f402ffe4f2`). All 15 listed input hashes match
the frozen-base contents (14 at base and the finite-normalizer-map freeze at
its pinned live digest), and the immutable archive digest also matches. The
live corrected result has SHA-256
`9ad886583838061aadc7cbec9faf10a8571ac667d34c33301f0ebd6d62688391`
(10,583 bytes); its result-only patch digest is
`2228d4599bae1a33572190e8d8837db424112a12e202837eb1eb0fee66ce7ac1`
(11,135 bytes). The candidate `freeze.json` still records the prior result
hash `70418ff4ccb9a8ba268c69126d488d4eafdfe79bd43ea061dfa0f721b8238a24`
and prior patch hash, so it does not yet freeze the corrected live result.
The review freeze pins the live result digest and records this mismatch for
the author to refresh. At review time the shared worktree had later edits to
the proof graph and queue, so the task-start aggregate worktree snapshot is
not replayable from the current checkout. This does not affect the verified
base or individually pinned inputs. No graph, queue, PLAN, or authoritative
state was changed by this review.
