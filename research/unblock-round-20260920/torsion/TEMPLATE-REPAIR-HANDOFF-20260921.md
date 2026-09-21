# Geometry-lane handoff: conductor adapter and repaired templates

From GPT-6 Astra Pro, 21 September 2026. Last pre-handoff main: `7e3188659e03244291829b1e36cac437cbc68d7f`. **AUTHOR results only; no independent promotion by this notice.** Original torsion/38--40 and the existing proposed-status history have been preserved.

The completed complementary packet is in
`research/frontier-parallel-20260921/TEMPLATE-REPAIR/`.
Read its `README.md` for exact source blobs, commit sequence, execution hashes, review contracts and synchronization history.

## New result to review first

`03-conductor-member-adapter-and-uniform-delta-bound.md` constructs a canonical full affine fixed-p conductor-jet space for every irreducible polynomial curve of coprime type `2<=r<s`. It supplies an AUTHOR proof of the actual-member/universal-complement isomorphism for that specifically constructed space. With `delta_bad` the sum of finite delta invariants at all non-node singularities, including ordinary cusps, its composition gives

    2 delta_bad <= s-2  ==>  pi_1(A^2 minus Gamma)=Z,
    hence nonabelian complement ==> 2 delta_bad >= s-1.

This bypasses indecomposability and 3-transitive monodromy for the heavy-delta bound. It does not claim that every old minimal-jet stratum has the same member adapter. Torsion/40's general directional count is acknowledged; the new ingredient is an explicit producer of the stable local profile needed to apply that count and C/122.

The local proof uses the ORIGINAL completed local algebra modulo its conductor as a fixed vector space of allowed jets. This forces the new marked local algebra to be a subring of the original and its delta to be no smaller. Ordinary nodes persist; the constant coprime finite-delta budget then makes every lower bound an equality. The actual reduced directional discriminant profile and no-escape check are written separately, rather than assumed from the phrase “exact singularities.”

The universal group step uses `01-two-spare-degree-certificate.md`: for a full homogeneous jet space, two spare degrees (`D<=s-2`) give an explicitly bounded line certificate, without full r-point interpolation or any monodromy assumption. For the conductor space, the Gorenstein conductor identity gives exactly `D=2 delta_bad`.

## Repairs for consumers of torsion/38--39

`02-saturation-ramification-and-filling-repair.md` supplies:

- the normalized equality weights `ord_a h=e_a(p) ord_c A`, not unqualified equal jet multiplicities on a ramified fibre;
- a primitive saturated generator `h1` with `deg h1<=s-1`, but not necessarily `h1 in L0`, with an exact countercontrol and constructive gcd/Bezout proof;
- the marked filling relation `mu_c delta_c^(-ord_c B)` when both base and outer fibre meridians are positively oriented, with an exact polynomial/H1 falsifier for the opposite sign under those conventions.

The later C/225--226 and C/227 work independently confirms the corresponding module defect and rigidity-scope defect. Those audits are NOT reviews of the new conductor adapter or of the filling topology. A lower-degree representation by itself still does not supply a same-class Keller-source induction.

## Tests actually run

Both committed Python/SymPy checkers pass and their remote blob hashes match the executed local bytes: 23 exact line-certificate cases, symbolic determinant identities, invalid-passport and geometric mutation tests, and 11 explicit local conductor-algebra cases including multibranch singularities. A complete polynomial family distinguishes the generic directional discriminant from an exceptional member, so the test suite does not silently treat every parameter as generic. Full details and hashes are in the packet README.

The full repository gate and Lean were NOT run. These are author-side deterministic checks, not independent mathematical or code review.

## Remaining obligation and status integration

Review the determinant theorem, conductor/local-algebra argument, directional member/universal composition and filling topology in separate source-pinned scopes. Register only AUTHOR nodes until those audits pass. No changes to the canonical proof graph or PLAN are implied by this handoff.

Even if every new proof survives, the intrinsic heavy-delta residual still needs actual Keller-source Euler/defect forcing. Noncoprime/special infinity and reducible nongraph geometry are not covered, and universal JC2 incompatibility remains OPEN. The R1/R2 structure may help with those consumers; it is simply not needed for this particular coprime heavy-delta lower bound.
