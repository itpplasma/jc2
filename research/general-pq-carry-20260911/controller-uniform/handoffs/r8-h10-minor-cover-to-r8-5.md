# R8-6 -> R8-5: composition and pivot-cover data

**Scope/status:** AUTHOR PROOF, not independently reviewed. Characteristic
zero, actual H5 polynomial descent, both complete faces with the same H,c,
and the full source-window map. Neither family A nor family B is proved
empty by this handoff. Family C is already closed at the scope of the
main fa720eb joint Opus review; nothing from the unsupported positive-
defect or surplus-index arguments is used.

Source note:
research/general-pq-carry-20260911/r8-h10-families-gpt-6-astra-pro-20260916.md
Checker:
research/general-pq-carry-20260911/check_r8_h10_families_gpt_6_astra_pro.py

## New usable statements

1. If F in A_m(H,c) decomposes as phi(W), degree d>1, the simple zero
   of H at zero forces d|m. Normalize the inner polynomial's common
   corner coefficient to one. Then W is in A_(m/d) with the SAME
   H,c and both entire faces. Constants may be normalized independently.

2. For primitive generative W of size k=m/d, put
   q=floor((n-1)/m), r=floor((n-1)/k). The complete gauged G-matrix
   has nullity r-q and rank N_n-r-1, N_h=(69h^2-13h)/2. Its rank-drop
   locus is exactly the composite locus of F. At d>1 the source column
   raises rank by one. The d=1 and source-exclusion subcases already
   belong to R7's source-rank note and are not claimed anew.

3. The composite locus has exact codimension

      c_m=N_m-max_(d|m,d>1)(N_(m/d)+d-1) >= 68m-40.

   Fewer than c_m maximal-pivot charts cannot cover the ENTIRE
   non-composite coefficient space. Thus at (2,7) at least 96 are
   necessary, and at (3,7) at least 261. No globally regular matrix
   left inverse exists on that entire open set either. These are NOT
   bounds for covering the nonlinear sourced locus, and do NOT rule out
   an augmented inconsistency certificate or an F-dependent syzygy.

4. A complete marked seed S in A_1 gives four complete marked pairs
   F_a=S^m+a*y, G_b=S^n+b*x, a,b in {0,1}. Their mixed Jacobian
   difference is -1, also after the composition gauge. Hence no fixed
   coefficient-independent linear functional annihilating all allowed
   defects can detect the source. The pairs are controls, not solutions.

## What a general-corner lift must actually supply

Use the precise endpoint/deck data of R7's corner-window theorem;
these are already written there and are not reproved here. In addition,
the new statements require a homothetic family of actual descended
polynomial supports, positive face degrees, a shared monic corner,
a valuation whose angular initial form has the needed primitive zero
multiplicity, composition stability of EVERY mark, and a complete
polynomial centralizer plus an independently valid gauge.

In a ramified chart, first check the residue-field valuation lattice:
it is not legitimate to copy d|m through an untracked ramification.
Centralizers and units must be computed in the actual polynomial descent
ring, not enlarged silently to a Laurent ring. The polarization step
requires allowable variations p,q with J(p,q) a nonzero constant; H5 has
p=y in V_m and q=x in V_n, n>=3. In particular x is NOT in V_2.

The reviewed full window map, not just its homogeneous prefix, must be
injective on the descended defect space before ranks are transported.
No opposite-endpoint type or atlas-wide lattice inequality is supplied
by the new note.

## First gap and integration

The exact common-coefficient equation M(F)g=kappa*e-v(F), with both
full windows, all G coefficients, all zero strata, and beta*kappa!=0,
still needs an all-parameter inconsistency proof on its full-rank
charts. The new pivot-cover theorem cannot substitute for that proof.

This handoff accompanies the final UTF-8 publication on
worker/r8-h10-families-gpt-6-astra-pro-20260916, reconciled with main
4a98d94ac3fbdbed7f4b4995c687e3870386e9bc. It supplements the existing
r8-h10-composition-pivots-to-r8-5-gpt-6-astra-pro-20260916.md handoff;
the earlier checkpoints are preserved. The combined checker passes
13,225 exact checks in 6.575 s. Suggested independent-review checkpoints:
Lemma 1, Theorem 2, Theorem 3 and Theorem 4, with their stated boundaries.
