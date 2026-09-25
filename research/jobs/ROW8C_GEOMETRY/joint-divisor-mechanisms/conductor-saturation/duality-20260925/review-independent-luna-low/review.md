# Independent Luna LOW review: dualizing-module extension

**Verdict: PASS WITH SCOPE.** The finite-duality exact sequence, its finite-length defect, the two-output normalization identity, principal-output cancellation, and formal cusp arithmetic are correct. The conclusion is appropriately limited: duality and whole-fibre data alone do not determine or sign the actual two-output conductor correction. No actual Keller point is supplied by the cusp calculation.

## Freeze and inputs

The candidate artifact SHA-256 is `da5ca2172842629aa4704b3b797cf70048eb8ff7891ed2c31dd47075330f8e40`; the frozen patch SHA-256 is `f238de862f54c5dcced1da8bf3f173ca0ada6fea2238db988cad8a249a8dcda3`. Both match `freeze.json`. The base commit `89c38626386f21f571971dd9279c9006487d414e` has tree `1420464920b9d6c7c088f3132f6369faa9384669`, also as frozen. All three source-input hashes match:

- `m7-global-incidence/source-ideal/result.md`: `3cfe647a632c3b96c4262b54c82df355b5edcbbbf33f0bb20c4bf569e9286bdf`.
- `m7-global-incidence/two-output-coupling/result.md`: `c6c97355e6134f4c81ea9741f269e92df8acc9af6d008184f15e1ba67dde0bef`.
- `m7-global-incidence/actual-incidence-audit/result.md`: `65324ee5fd32e5014bc2481264f85788e6078d603b387bba94a7a21d744ecf1b`.

The actual-source packet supplies the common ideal identity `(h_0,h_1)=(Delta,R(Q))` on the selected m=7 carrier. It does not supply local conductor/module-type data at every marked point; the review does not promote the formal cusp as source evidence.

## Reconstructed duality argument

Let `(A,m)` be the one-dimensional local domain in the claim, `omega_A` its canonical module, `Abar` its finite birational normalization, and `C=Abar/A`. Since `A` is one-dimensional Cohen–Macaulay and `Abar` is maximal Cohen–Macaulay, `Ext^1_A(Abar,omega_A)=0`; finite duality identifies `Hom_A(Abar,omega_A)` with `omega_Abar`. Also `Hom_A(C,omega_A)=0` because `C` has finite length and `omega_A` is torsion-free. Applying `Hom_A(-,omega_A)` therefore yields

`0 -> omega_Abar -> omega_A -> Ext^1_A(C,omega_A) -> 0`.

One-dimensional local duality identifies `Ext^1_A(C,omega_A)` with the Matlis dual of `C`, so its length is `length(C)`. The exact sequence and stated defect are valid. In the Gorenstein case, writing `omega_A=A eta` gives `Hom_A(Abar,omega_A)=(A:Abar) eta`, the conductor times the chosen fractional generator. Without that hypothesis the embedded trace-dual module is additional information.

For `J subset A`, tensoring `0 -> A -> Abar -> C -> 0` with `A/J` gives

`0 -> Tor_1^A(C,A/J) -> A/J -> Abar/J Abar -> C/JC -> 0`.

The kernel term is `(J Abar intersect A)/J`, and `length(Abar/J Abar)` is the sum of the branchwise minima of the two generator orders. Rearranging yields exactly equation (1), including the minus sign on `length(C/JC)`. This records an equality, with no automatic sign for the correction difference.

When `J=(h)` for nonzero `h`, `Tor_1(C,A/hA)=ker(h:C->C)`. On finite-length `C`, multiplication by `h` has kernel and cokernel of equal length; the cokernel is `C/hC`. Thus the two correction terms cancel and the principal length equals the sum of branch orders, provided `h` is nonzero on each normalization branch. This argument does not apply to a two-generator ideal.

## Cusp control and boundary

For `A=C[[t^2,t^3]]`, `Abar=C[[t]]`, the conductor is `t^2 Abar`, and `C` has length one. With `J=(t^2,t^3)`, `J Abar=(t^2)`, `J Abar intersect A=J`, and `C/JC=C`. Hence `length(A/J)=1`, `length(Abar/J Abar)=2`, and the normalization identity reads `1=2+0-1`. Also `omega_A=A dt/t^2` contains `omega_Abar=C[[t]]dt` with quotient of length one. The example is a valid formal local computation of the correction and duality defect. It is explicitly not an actual Keller point.

**First missing source input:** local analytic/algebraic rings and their normalization/conductors at every singular marked point on every actual m=7 prime, together with the canonical-module trace embedding (or module type) and source-derived control of `(J Abar intersect A)/J - C/JC` for the actual `J=(Delta,R(Q))`. The candidate correctly identifies this adapter gap before any complete component-resolved divisor conclusion.

**Scope:** m=7 actual-carrier local no-go only. No m=9, full Row8c, or JC2 transfer is justified. No singular marked point or cusp realization is asserted. No graph, queue, or PLAN state was edited.
