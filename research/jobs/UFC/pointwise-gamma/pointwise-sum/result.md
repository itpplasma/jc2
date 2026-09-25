# Pointwise sums: linear elimination leaves the known aggregate

**Disposition: SCOPED NO-GO** for obtaining a new source-uniform sign or bound by linearly weighting the reviewed component equations and eliminating all vertical coefficients. Branchwise identities remain exact but leave the full residual uncontrolled.

## Frozen scope

Base: `89c38626386f21f571971dd9279c9006487d414e` (`HEAD`). Use one actual source, one resolved complete boundary ledger, and the fixed-selector conventions in the reviewed branchwise adapter.

## Exact identities retained

For a normalized branch `b` of `D0` and a fixed affine component `A`, the reviewed formula is

`sum_{z in Z_A(b)} rho_A(z) = k_D0 iota_b(A) + sum_{z in Z_A(b)} Gamma_A(z)`,

where `iota_b(A)=e_b-sum_{A'!=A}iota_b(A')-sum_V m_V iota_b(V)`. This keeps branch labels and vertical-only contact. It does not bound the residual on the right.

For the complete fibre, multiplicity-weighted summation cancels the vertical coefficients and recovers the generic Riemann-Hurwitz identity. The reviewed left-kernel calculation gives all rational linear combinations of the component equations that cancel the vertical vector: they are projections of the form

`sum_D k_D hbar(D) - sum_E(q_E+1) hbar(E) = shbar`.

Substituting componentwise RH-p rewrites `shbar`; it does not bound the remaining horizontal terms or the projected contact vector. A zero-sum projection can retain a difference of labelled contacts, but that difference still contains uncontrolled complete residual terms. If the projection is constant across affine components, it reduces to the fibre-weighted identity.

## Narrowing and missing input

The exhausted class is: rational linear combinations of the reviewed complete relative-canonical component equations, with the vertical coefficients eliminated, plus the already available RH-p/contact identities. Any useful weighted sum must add a source-carried invariant across critical values or a nonlinear relation absent from these equations. The existing equations alone give no sign for an individual `Gamma_A(z)`, no new uniform bound, and no UFC_SIGN conclusion.

## Provenance

The fixed-selector branchwise identities are independently reviewed in `research/coord-20260924/queue/ufc/source-contact-ramification/`. The full left-kernel no-go is recorded in `research/coord-20260924/queue/ufc/vertical-left-kernel/result.md` and its review. This capsule records the resulting scope; it does not claim a new independent proof.
