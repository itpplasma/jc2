# Independent Luna Max review: separate m=9 pencil controls

25 September 2026. **PASS-WITH-SCOPE for each control separately.** I reconstructed the two controls independently before reading the frozen Luna Low review. They remain separate throughout this review.

## Verdict and reviewed scope

The Kummer construction supplies an abstract finite normalizer with a complete prime inventory over the three named target curves, prescribed marked contacts, and unbounded residue degree and pole support. Its Γ₃-prime normalization has genus `5n + 1`, so it cannot be an actual missing source-boundary prime under the pinned source-boundary theorem.

The rational Hurwitz construction supplies rational maps with the stated scalar root and Riemann–Hurwitz ledgers and unbounded degree and pole support. It supplies no finite surface normalizer or component-resolved contact data.

Neither construction gives an open source plane, polynomial outputs with Jacobian one, actual retained/missing status, or a source-valid bound. No cross-combination of their data is valid.

**First bad bridge:** none in either construction's stated scope. One presentation detail should be explicit: the affine equation `W^3 = ψ(z)` has a cusp over `z = 0`. Thus `C_0` in the cover and genus calculations must mean the smooth normalization of that Kummer model (equivalently, the smooth curve of its function field), not the singular affine hypersurface itself. The candidate's local orders `z ~ s^3`, `W ~ s^2` give that normalization and the stated later arguments.

## Kummer finite-normalizer control

### Base extension, normality, and divisors

For Γ₀, the equation (Q^2=P(P-3/4)^2) has a nonsquare right side in ℂ(P), with odd valuation at (P=0). For Γ₁, the right side is ((P-1/4)^2(P-1)), with odd valuation at (P=1). Both curves are irreducible. The radicand (H(H+κ)) has valuation one along Γ₀, so (W^3=H(H+κ)) defines a degree-three field extension of ℂ(P,Q).

The displayed ring (A_0) is finite free of rank three over ℂ[P,Q]. Its hypersurface is Cohen–Macaulay. A singular point must have (W=0) and ∇H=0 on (H=0) or (H=-κ); the only such points are ((3/4,0)) and ((1/4,0)). The singular locus is finite, so (A_0) satisfies (R_1) and (S_2), hence is normal and is the integral closure in (L_0).

The parametrization ν₃ gives `φ = (7/16)z^2(8z^2 + 1)`. The four roots of `φ + κ` are simple (discriminant `-175` in `z^2`) and disjoint from the roots of φ. Consequently `ψ = φ(φ + κ)` has seven distinct finite zeros of orders `(2,1,1,1,1,1,1)`, and order `-8` at infinity. None is divisible by three. The degree-three Kummer function-field cover is connected and totally ramified at those seven finite values and infinity. Riemann–Hurwitz gives `2g(C_0) - 2 = -6 + 8 * 2 = 10`, hence `g(C_0) = 6`, and `q_0^*[∞] = 3[p_∞]`.

Over Γ₃, the one prime (B) has ((e,f)=(1,3)); over each Γᵢ, (M_i) is the one prime with ((e,f)=(3,1)), since (H) (respectively (H+κ)) is a uniformizer cubed times a unit at its generic point. The radicand is nonzero at the target node ((-1,0)), so the base cover is étale there and gives the three nodal points of (B). The singular points of (A_0) are off Γ₃.

The ideals are `I_B=(F_3)`, `I_M0=(H,W)`, and `I_M1=(H+κ,W)`. Their sums give `I_M0+I_M1=A_0` and `I_B+I_Mi=(F_3,H+iκ,W)` for `i=0,1` (with the candidate's indexing convention); thus the two M-curves are disjoint. On B, φ has one double root and two simple roots, while φ+κ has four simple roots. Therefore B∩M0 has one length-two cusp intersection and two length-one simple intersections; B∩M1 has four length-one simple intersections. These are exactly the seven marked finite root values.

### Riemann–Roch gluing and finite normalization

A connected unramified cover `C_n -> C_0` of every degree `n` exists because the genus-six surface group surjects onto `Z/n`. After removing the points over `p_∞`, a divisor `D_N` supported only there has arbitrarily large degree. For the finite jet subscheme `E` used in the construction, `H^1(C_n, O(D_N - E)) = 0` for large `N`; the restriction map is therefore onto. This imposes the stated root and node jets without other poles. Pairwise distinct values on a single fiber force the function `θ` to generate the degree-`n` function-field extension: a proper intermediate field would be constant on fibers of a nontrivial intermediate unramified cover and would repeat a value there.

At a node, equal values on the paired normalization branches make all symmetric coefficients descend to the nodal curve. At the cusp, the local ring is `C[[s^2,s^3]]`; no `s^1` coefficient gives descent, and also omitting `s^3` makes the coefficient constant modulo the intersection ideal `(s^2)`. The quotient has basis `1, s^3`, equivalently is `C[[v]]/(v^2)`. At simple roots and at the cusp, the root values `c_j` give `prod_j(T - c_j)`; the node values are likewise pairwise distinct. These restrictions are compatible on `B union M_0 union M_1`, including the nonreduced length-two cusp intersection. Affineness of `S_0` lifts the coefficient functions to a monic `f(T) in A_0[T]`.

The reduction of (f) at (B) is irreducible and separable, so (f) is irreducible over (L_0): a monic factorization over the fraction field would descend to monic factors over normal (A_0) and survive reduction. Thus (L_n) is a field. Excellence makes its integral closure (A_n) finite over (A_0); transitivity of integrality identifies it with the integral closure of ℂ[P,Q] in (L_n). This is an exact finite normalizer, without a claimed generator list for (A_n).

At the generic point of (B), irreducible separable reduction gives one relative unramified prime of degree (n). At each (M_i), split squarefree reduction gives (n) relative unramified degree-one primes. Hence the complete inventories over the three named target curves are

- over Γ₃: one prime ((e,f)=(1,3n)), DVR sum (3n);
- over each Γᵢ: (n) primes ((e,f)=(3,1)), DVR sum (3n).

At marked root crossings and all three nodes, the reductions have distinct roots, so the discriminant is a unit. The monogenic algebra is étale there; the base surface is smooth at those points, hence the normalizer agrees locally with that algebra. This validates the local inventory rather than inferring contact solely from generic DVR data. The pulled-back two-form has divisorial order `0` on the Γ₃-prime and `2` on each Γᵢ-prime. At simple roots the model `B=(v=0), M_{i,j}=(t=0)` has intersection multiplicity one and residue index three. At the double root the cusp intersection has length two, giving contact `2 * 3 = 6`.

### Root, pole, genus, and RH ledgers

The normalization of the final `B_n` is the unramified degree-`n` cover `C_n -> C_0`. Thus `q_B: C_n -> P^1_z` has degree `3n` and `g(C_n) = n(6 - 1) + 1 = 5n + 1`. Over each of the seven finite root values and infinity there are `n` points of index three. The double root of φ contributes order six per point; all simple roots contribute order three. Each output's complete zero divisor has degree `4 * 3n = 12n`.

The fiber over infinity has `n` points, each of index three. Since φ has pole order four, the pole divisor is `12 * sum_{j=1}^n [p_j]`, of degree `12n` and support size `n`. The total ramification is `8n * 2 = 16n`, matching `2g(C_n) - 2 + 2deg(q_B) = 10n + 6n = 16n`. Thus the unbounded abstract degree and support claims follow. The genus prevents this curve from being an actual missing prime under the pinned source-boundary result; the construction assigns no actual status. A retained-side source adaptation would still require the actual source plane and its full divisor data.

## Separate rational Hurwitz control

For `d >= 3`, the branch cycles `(1 2 3)`, `(1 3 2)`, and two copies of each `(1 k)` have product identity in the displayed order. They generate a transitive group: the 3-cycle connects sheets 1, 2, 3, and each `(1 k)` joins another sheet. The total defect is `2 + 2 + 2(d - 3) = 2d - 2`. Riemann existence gives a connected degree-`d` cover, and Riemann–Hurwitz makes its source genus zero, so the map is rational.

At the two selected simple roots the fiber partition is `(3,1^(d-3))`; other roots and infinity are unramified. For each output, the complete scalar root sum is `d * sum_alpha m_i(alpha) = 4d`. The two root fibers use four RH units; the `2(d - 3)` remaining units are at the auxiliary nonroot branch values. The `d` distinct points over infinity each give a pole of order four after composition with φ, so pole degree and support are `4d` and `d`. Moving one 3-cycle branch value away from the root set gives the stated one-mark variant with two root RH units.

This verifies only a rational-map root/RH profile. It has no surface normalizer, generic ε coefficient, complete prime inventory, component-resolved contacts, or Keller source. It cannot by itself establish a source-valid bound or no-go.

## Frozen-content verification

I independently recomputed the candidate result digest, the two exact section digests using the frozen delimiters, and all 32 `input_sha256` entries; all match `freeze.json`. The requested historical graph check also matches:

```text
git show 5c9c0c366e59439176a9131c6fcb939174ffd7f8:docs/proof-graph.yaml | sha256sum
93eb4cf1fda78d9e043e5766bacb8d18e13803e000379b9cad06cfad5c46944c  -
```

The later Luna Low review was read only after this derivation and does not change the verdict.

## Reopening condition

Any source-level conclusion requires a same-source adapter: the original open plane, polynomial outputs with (J(P,Q)=1), the actual finite normalizer, complete retained/missing/exceptional divisor data, and the actual marked contacts. The two controls cannot supply pieces for one another.
