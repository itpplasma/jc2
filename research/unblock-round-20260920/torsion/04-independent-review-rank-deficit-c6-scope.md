# Independent review: C rank-deficit mechanism and filled-end scope

20 September 2026. **PASS-WITH-SCOPE for the rank identity; computation and C6 not promoted.**

Reviewed author material:

- `research/unblock-round-20260920/torsion/02-cover-homology-table.md`
- `research/unblock-round-20260920/torsion/03-coordinator-synthesis.md`

The 11,104-cover enumeration was **not independently replayed in this review**.
Sampled cells remain evidence only; exhaustive cells retain only their stated
finite scope.

## 1. Rank deficit equals intersection-form rank

Let (widetilde W) be a connected finite cover of the compact target
complement core and suppose it has the homotopy type of a finite 2-complex.
Write (I:H_2(widetilde W;mathbf Q)	o
H_2(widetilde W,partialwidetilde W;mathbf Q)) for the intersection map.

The pair sequence and Poincare--Lefschetz duality give

    b1(partial W~)=b1(W~)+b2(W~)-rank(I).

If the source-labelled C3 condition gives `b1(W~)=c`, then

    b2(W~)=chi(W~)-1+c
           =mu*chi(W)-1+c.

For an actual plane-source complement,
`chi(Sigma)=1-mu*chi(W)`. Therefore

    2c-chi(Sigma)
      =2c-1+mu*chi(W)
      =b1(W~)+b2(W~).

Hence

    2c-chi(Sigma)-b1(partial W~)=rank(I).                 (RD)

This is correct.  The observed boundary-rank deficit is precisely the rank of
the abstract cover's intersection form.  For an actual plane complement the
intersection map vanishes by the independently reviewed PB theorem, so any
positive deficit is a valid rejection at the exact source-labelled scope.

This also confirms the strategic correction: torsion is not the primary
mechanism once C3 and the maximal-rank identity are imposed.

## 2. Status of the cover table

The author packet reports 11,104 representations for four nodal families,
with finite cells marked exhaustive and larger cells sampled, and reports no
rank survivor.  Its internal controls are substantial: the unreduced plumbing
presentation, GAP subgroup abelianization and Smith-normal-form checks are
described.

However this review does not promote those numerical claims because the script
has not been independently executed here.  Keep them as

    EXACT-COMPUTATION-SCOPED / INDEPENDENT-REPLAY-PENDING.

Additional scope restrictions in the author note are load-bearing:

- sampled cells do not prove absence of survivors;
- for the r=3 rows the actual affine complement group is not yet identified,
  so enumerated representations form a superset of Keller-relevant ones;
- the displayed C5 prediction assumes the stated nodal model and the retained
  sheet bookkeeping, in particular the packet's assumption that fixed
  meridian sheets are retained and that no additional special-point correction
  changes chi(Sigma).

The theoretical implication "positive computed rank deficit => not a plane
source complement" is valid after those labels and Euler data are established.

## 3. Filled-end sphere condition

The strong statement

    Z_rho is S^3

is **not proved** by the coordinator synthesis.

The conditional consumer is valid:

> If the source-labelled filling is identified, relative to its boundary, with
> a standard compact core of C^2 whose exterior is
> S^3 x [0,infinity), then the filled boundary is S^3.

But the antecedent is exactly the missing theorem.  Contractibility or
acyclicity of a compact 4-manifold does not imply simply connected boundary,
and PB determines only homology, not the boundary fundamental group.

The two missing pieces named by the author are genuinely load-bearing:

1. identify the assembled source-labelled filled cover with a regular level of
   a proper source exhaustion, relative to the complete boundary;
2. prove the attachment bookkeeping through all special escaping/retained
   ends and the source infinity piece.

Until these are supplied, C6 is a **CONDITIONAL CONSUMER**, not a necessary
condition available for arbitrary Keller monodromy.

## 4. Repository repair

The graph entry for the existing filled-end consumer referenced
`boundary-torsion/11-luna-review-filled-end-sphere.md`, but that file is not
present on main.  The review field must remain `pending` (or point to this
scope review only as a negative/scope disposition), and no PASS promotion is
justified.

## 5. Live C target

The strongest reviewed universal C target remains:

    every admissible full marked braid factorization
      + every transitive mu>1 source-labelled rho
      => violate C2, C3P, C4 or PB.

The rank-deficit identity (RD) is now a useful invariant for this theorem.
The finite nodal table is evidence that the intersection-form route may be
uniformly positive, but the universal positivity theorem remains OPEN.

No C or JC2 closure follows from this review.
