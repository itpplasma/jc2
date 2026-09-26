# Moving-fiber (D=0) elimination: precise remaining block

**Disposition: scoped block after formulating the moving-fiber elimination target.** The fixed (s=0) unit-ideal calculation does not extend to (s)-moving collisions by specialization. I do not obtain an elimination of the (D=0) stratum after imposing the complete same-pair power, Jacobian, and membership arrays. The diagonal-saturated scheme, including singular and nonreduced structure, remains the object to eliminate.

## Exact target

For one actual polynomial pair (P,Q), set

```text
δ=t1-t2,
F=(P(s,t1)-P(s,t2))/δ,
G=(Q(s,t1)-Q(s,t2))/δ,
Icoll=(F,G):δ^∞,
D=F_1 G_2-F_2 G_1.
```

On the off-diagonal open set, the requested empty-stratum assertion is

```text
((Icoll+(D)):δ^∞) = (1).
```

For a universal conclusion on this capsule, this has to be proved for every same pair (P,Q) satisfying all the prescribed chart membership rows, every power-support row, both endpoint Jacobian rows (J(P,Q)=κ\ne0), and the terminal profile. It is not enough to eliminate (D) after fixing only (P(0,t),Q(0,t)), or after choosing independent endpoint jets. In particular, the full incidence ideal must retain all coefficient relations defining that *same* pair and must not be replaced by its radical or by only its smooth points.

## Why the fixed section does not decide it

The exact calculation recorded in `fixed-line-dzero-narrowing-20260926.md` proves that the (s=0) fiber of the selected fixed line pair has no (D=0) collision. This is a statement about the specialized ideal in ℚ[t1,t2]. Even an ideal whose specialization at (s=0) is the unit ideal can have points over another fiber: the elementary ideal ⟨s-1⟩ specializes to ⟨-1⟩ at zero but has a nonempty fiber at (s=1). Thus the specialized Groebner basis supplies no certificate that the moving ideal `((Icoll+(D)):δ^∞)` is the unit ideal over ℂ[s,t1,t2]. This is the precise logical gap; no moving-fiber Groebner elimination is claimed here.

The already-derived endpoint identity on (D=0), with (V_2=ρV_1), is

```text
det(U2-U1,V1)=κ(1/ρ-1),    ρ≠0.
```

It controls the undivided conormal equations but has no consequence shown here for the remaining coefficient rows. The full power identity (H=Q^2-P^3) is a polynomial in the same endpoint values, so equality of (P,Q) at the two endpoints already gives equality of (H) there; that fact alone supplies no new rank condition on (D). The higher support rows and literal membership are coefficient constraints and have not been eliminated jointly with (I_{coll}+(D)). At (ρ=1), the conormal compatibility gives a singular point; at (ρ\ne1), any smooth one-dimensional point is ramified over (s). Neither case may be discarded from the saturated ideal.

## Missing certificate and scope

The next valid proof would provide either (i) an exact identity placing (1) in the moving saturated collision ideal modulo the complete same-pair array and membership equations, or (ii) a uniform geometric argument showing its (D=0) incidence has empty projection for every admissible actual pair. A finite prefix, a cutoff without a source-derived bound, or a computation on the reduced smooth locus would not prove either statement. The current packet does not supply the required uniform coefficient elimination or geometric implication, so the full-array discriminator is blocked at that bridge.

This block concerns only the selected resonant-line chart branch. It gives no (d=1) transfer, source admission, literal-ring integrality, (q>1) transfer, or W16 closure.
