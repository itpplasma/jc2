# Contact multiplicity with the complete local different

**Disposition: SATISFIED BY EXISTING REVIEWED ADAPTER.** The source-valid branchwise identity is already proved with every `A intersection V` term retained; this capsule introduces no stronger sign or bound.

## Exact identity

For a fixed actual polynomial Keller source, a fixed resolved finite fibre, a fixed multiplicity-one affine component `A`, and a normalized branch `b` of `D0` over `p`, the complete fibre equation gives

`e_b = sum_{A'} iota_b(A') + sum_V m_V iota_b(V)`.

Consequently the contact assigned to `A` is

`iota_b(A)=e_b-sum_{A'!=A}iota_b(A')-sum_V m_V iota_b(V)`.

Let `rho_A(z)=ord_z(d(Q|A))`. The complete relative-canonical divisor and adjunction give

`rho_A(z) = sum_D k_D I_z(D,A) - sum_E(q_E+1)I_z(E,A) + sum_V c_V I_z(V,A) - sum_{C!=A}m_C I_z(C,A)`.

At every `z in A intersection V`, the vertical and complete-fibre terms combine as `(c_V-m_V) I_z(V,A)`; the other affine-component terms remain. Summing over the incidences of `b` with the fixed `A` yields

`sum_{z in Z_A(b), q_A(z) finite}(e_z^Q-1) = k_D0 iota_b(A) + sum_{z in Z_A(b)} Gamma_A(z) + sum_{z in Z_A(b), q_A(z)=infinity}(n_z+1)`.

A vertical-only branch has `iota_b(A)=0`; its contact remains in the vertical component equation rather than being assigned to affine ramification.

## Scope

This proves the requested multiplicity/different relation and preserves the `A intersection V` correction. The independent review found no invalid bridge under the complete relative-canonical identity, resolved branch conventions, and fixed selector. It also confirms that `Gamma_A`, other affine components, vertical-only contacts, and the coefficients `c_V` remain uncontrolled. No pointwise sign or UFC_SIGN exclusion follows.

## Provenance

Existing result: `research/coord-20260924/queue/ufc/source-contact-ramification/result.md`.

Independent review: `research/coord-20260924/queue/ufc/source-contact-ramification/review-luna-low/review.md` (PASS WITH SCOPE). The result's own freeze records its exact source hashes and prior base. This capsule packages that reviewed result; it does not represent a fresh review of it.
