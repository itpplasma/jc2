# Independent Luna review — R7 equal-slope generation and satellite product

Date: 2026-09-23.

## Frozen input

- Proof SHA-256: `951780b38c25f1bb4e04e1422e818d35dc304d4a20f39b8962e7b386aa70e0eb`.
- Review base: `2ff9328c691a6b73a05393008ab8a7038bb29a7b`; the proof is unchanged in the inspected descendant checkout.
- Read the existing Opus review, Claim R_k and Theorem 2 proofs/reviews, the equal-slope Lemma E review, T* and its review, and the 23 September based tube-longitude control.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE** for (TL), (Gen), and S= at every (N)-position covered by the theorem, with one explicit genericity clarification below. The target-topology argument does not infer that an arbitrary based connector is acquired merely from tube membership or a retained sheet. No general R7 or unrestricted JC2 result follows.

The scope is equal slope, distinct leading coefficients `kappa_C != kappa_D`, one component of coprime type `(r0,s0)` and the other A1-normalized of type `g(r0,s0)`, `g>=1`, with the mutual points in the nodal `(N)` stratum. It consumes Claim R_k, the reviewed Lemma E/T*.2 equisingular translation input, and the stated equisingular triviality theorem. The actual Keller exclusion remains only at T*'s source hypotheses (including its S1/S3 and fixed-sheet inputs).

## Reconstructed decisive arguments

For (TL), the map `Phi(p,s)=p-nu(s)` on `(C^2\C) x E~` is a submersion. Away from the codimension-two translations for which `E+y` is contained in `C`, its fibres are the connected normalization of `E` minus finitely many points. Over a generic-triviality open set, the homotopy sequence makes the fibre group map onto the total-space group modulo lifts of base meridians. Each divisorial base meridian has a nullhomotopic lift: choose a general point on that divisor and lift a small transverse disk by the submersion's local section. Removing the inverse image of the excluded divisor does not change surjectivity on pi1. Since the total space is a product, projection gives `pi1((E+y)~ minus C) ->> pi1(C^2 minus C)`. This proves generation only; the separate same-type R_k theorem supplies commutation.

For (Gen), distinct `kappa` keeps the degree and leading coefficient of `F_C(y+gamma(s))` fixed at `r0*s0`. A generic weighted-translation arc avoids the discriminant, so its intersections are distinct and transverse. In using `r0=1`, also exclude the finite set where the cone vertex lies on the limiting `C` curve: a simple root at `s=0` is possible in that case, so the proof's parenthetical claim that every such root is multiple is only valid for `r0>1`. This extra exclusion is available by generic choice and is also required for the later vertex ball to miss `C`; it does not shrink the asserted existence of a satellite position. With that clarification, Claim R_k applies to `C_V union K'` and identifies its complement group with `G_C x L`.

The sectioned tube boundary contains the lasso lifts around the `r0*s0` intersection points. Their `G_C` projections generate `G_C` by (TL), while their `L` projections vanish because the corresponding section disks miss `K'`. The vertex sphere, disjoint from `C_V`, supplies `1 x L`. Hence the image of `pi1(dN minus C_V)` is all of `G_C x L`, including the based lasso generators needed later. This is a genuine generation calculation in the target complement, not an inference from a retained sheet.

For S=, the large weighted scaling places the A1-normalized `D` in a fixed tube around the translated cone, with its singular and double-point parameters converging into the vertex ball. Away from the ball it is an unbranched `g`-cable. The horizontal part `C_V intersect N` consists of the transverse intersection disks. Over each such disk the cable is an unbranched set of `g` sections, so its punctured-fibre group has trivial monodromy around the corresponding lasso. Thus the image `C^` of `G_C x 1` commutes with both `L^` and the cable fibre group. The tube and vertex-ball pieces generate the whole union complement; the full boundary generation just proved brings all base-path conjugates of fibre groups into `C^ L^`. If `p_C,p_D` are the filling maps to the individual curve complements, then `C^=ker(p_D)`, `p_C` is injective on `C^`, and `p_C(L^,F_g)=1`. These facts give the direct product `G_C x G_D`, with each component meridian in its own factor.

The distinct-kappa condition also keeps the degree and leading coefficient constant throughout the translation family. The nodal `(N)` locus is a nonempty Zariski-open subset of the translation plane, hence connected. The reviewed Lemma E/T*.2 equisingular-triviality input transports the product from the satellite position to each `(N)`-position. No numerical braid calculation is needed for this universal step.

## Hostile controls and scope boundary

The parallel-parabola control has equal `kappa`; its translates can lose degree at infinity, Claim R_k does not apply, and the complement group is `F_2`. It therefore blocks promotion across equal `kappa`, including equal-kappa pairs that may separately satisfy the numerical inequality in Lemma E. The reviewed equal-slope examples show some equal-kappa pairs can still have a product, but they do not establish a universal theorem. Cases where both components are non-coprime, the `mu=6` datum, and equal-kappa pairs remain outside this proof.

The based tube-longitude control is compatible with this result. That control refutes the weaker inference “a tube loop plus a retained sheet lies in the acquired meridian subgroup.” Here (Gen) proves surjectivity of the entire based tube-boundary group in the actual target complement, and the S= argument uses that full group structure and explicit sectioned disks. It does not claim actual-source acquisition of arbitrary connector loops. The remaining source adapter for general R7 is therefore still open.

The dimensional content is the plane-curve complement, punctured-curve fibres of `Phi`, the plane R_k theorem, and the three-dimensional tube boundaries. The 3D control has no pair of plane-curve components to which these statements apply. No dimension-free Keller conclusion is asserted.

## First gap and conditional consumer

There is no fatal bridge inside (TL), (Gen), or S= at the scope above. The only local text repair is to state explicitly in the `(N)`/satellite generic choice that the cone vertex is off the limiting `C` curve (especially when `r0=1`). To use S= against an actual Keller pair still requires T*'s source hypotheses and the reviewed translation quotient; this does not resolve equal-kappa or general R7 supports. If either component lacks the stated coprime-type relationship, this proof supplies no conclusion.
