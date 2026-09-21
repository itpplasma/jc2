# Proposed status changes from the geometry lane (Fable), 21 September 2026

For the Codex coordinator: proposed nodes, their exact scope, imports and consumers, for fresh Luna review and authoritative promotion. Nothing here is promoted by this file. Source files: torsion/25-29 and `sage/` scripts named below; commits 2df6b065, 7f43452f, 14bb3f3e, efeb35bf, 73158d94, 873f48b3 on `main`.

## Review order (each item's proof is one to two pages)

1. **Lemma S** (torsion/25 section 3): for a hypersurface complement `Y = C^N x C_v minus D` with `D` monic in `v`, `pi_1` of any fibre over a non-bifurcation point surjects onto `pi_1(Y)`; hence every slice containing whole fibres surjects. Standard Zariski-van Kampen fibre surjectivity; check the vertical-divisor step (`rho^-1(Bif_i) cap Y` is codimension one, meridian maps to meridian, `pi_1(C^N)=1`).
2. **Two presentations** (torsion/26 section 2): `pi_1(A^2 minus h) = F_r/N(Gamma_ell)` (classical) and `pi_1(Y) = F_r/N(Gamma)` (hypersurface version: conic structure at infinity in the base direction, section `v = R` over a large ball, connected vertical divisors). Imports: Zariski-van Kampen (Dimca, Libgober). This is the analogue of the inputs C/73 lists for the ordinary graph-dual comparison.
3. **Lemma L** (torsion/26 section 3, coprimality remark torsion/28 section 2(a)): off the explicit locus `Sigma` the `u`-line monodromy group is the whole monodromy group, so the member's group equals `pi_1(Y)`. Generic-direction form: torsion/28 section 2(b). Needs `gcd(r,s)=1` (no non-birational members). Explicit `Sigma` check: `sage/sigma_check.sage`.
4. **Theorem `pi_1(X^(r,d)) = Z`, all `r`, all `d >= 2`** (torsion/27): `b`-direction slice through `p_0 = xi^r - 1` is `r` lines in general position (conic/hyperbola), Hattori 1975, Lemma S. Check: `sage/line_slice_check.sage`. Consequence with 3: every off-`Sigma` maximal-cusp curve with `d >= 2` has group `Z`.
5. **Theorem: every non-graph-dual cusp cell has `pi_1(Y^(r,s,c)) = Z`** (torsion/28 section 1, uniform witness `w = xi^c`, `p = xi^r - 1`, exponents `r-1`, `r+1`/`s`); `sage/uniform_cell_witness.sage` (368 cells, 0 failures), independent random certificates `sage/cell_slice_certificate.sage` (49 cells).
6. **Theorem: every ordinary member of a coprime cusp cell has the universal group** (torsion/28 section 2, Theorem 2): `Z`, or `B_(r+1)` exactly for graph duals. This proves, at author scope, the ordinary fixed-frame conjecture retained in C/88 section 6, and re-derives the nodal theorem (C/01-02) and the ordinary graph-dual `B_(r+1)` (C/84) by one argument. Consumer: irreducible ordinary sector of the primary route is then reduced to graph duals.
7. **Fixed-`p` linear strata** (torsion/29): tacnode, triple point, `A_4`, `E_6` universal groups certified `Z` (`sage/strata_slice_certificate.sage`), members with exactly those singularities plus nodes have group `Z` (per `p`); the dimension-2 strata (`E_6` + cusp, i.e. `q' = xi p'`) remain nonabelian candidates (`B_5` fingerprint), the `D_5` graph-dual degeneration on `(3,4)` is certified `Z`.

## What this kills, if 1-6 pass

- Every irreducible primitive nonproper component with only ordinary nodes and cusps that is not a graph dual (any `(r,s)` coprime, any positions): abelian complement, excluded by the reviewed abelian-complement theorem.
- The moduli/finite-sample caveats of torsion/22-25: the universal groups are theorems, not tables.
- The "half twist" and "A'" formulations: replaced by the universal-space statements; C/88's controls are all consistent with 4-7 (`(t^3,t^5)`, `(t^(n-1),t^n)`, the sheared quartic and the `E_6` degeneration are non-ordinary or non-fixed-frame).

## What remains open in the lane

- Non-ordinary members with a uniform-in-`p` statement (the fixed-`p` certificates are per `p`); the dimension-2 degenerate strata, in particular `q' = xi p'`-type `E_6` degenerations (Codex's E6 lane owns the `(4,5)` seed's source adapter; the geometry statement here is: its complement is not covered by any line-slice certificate).
- `m' > 1` (nonprimitive infinity): Lemma S and the universal-group theorems hold, but Lemma L's identification needs the non-birational locus of the universal space to have codimension at least two in the `u`-quotient, which fails for small types (`(2,4)`); a separate argument or a source-side reason to exclude `m'>1` is required.
- Reducible divisors: none of this addresses unions; the union samples (`dual34_vtranslate`, `two_dual45`) are unmarked data only (C/99 refuted the marked product).

## Proposed graph edits (for Codex)

- New nodes `T_LEMMA_S`, `T_PRESENTATIONS`, `T_LEMMA_L`, `T_XRD_Z`, `T_CUSP_CELLS_Z`, `T_ORDINARY_MEMBERS`, `T_FIXED_P_STRATA`, status AUTHOR, files as above, review requested in the order 1-6.
- Retire the torsion/22-24 nodes for A' and the half-twist mechanism (superseded, see torsion/25 section 0).
- On PASS of 1-6: mark the irreducible ordinary sector "graph duals only" in PLAN, and route the remaining geometry to non-ordinary strata and `m'>1`.

## Addendum (later on 21 September): notes 30-32

8. **m' > 1** (torsion/30): the non-birational locus has codimension >= 2 in the u-quotient for every Chau type with m' >= 2, so Lemma L holds; generic-infinity ordinary members of every m' >= 2 type are abelian (no graph duals exist there); special-infinity strata are fixed-p linear, first levels of (4,6), (6,9) certified Z. The "Lemma L breaks on the non-birational locus" red box is repaired at author scope.
9. **E6-degenerate graph duals** (torsion/31): the (4,5) E6 + cusp seed is unique up to affine equivalence (P'' proportional to xi^2(xi-1), only the (u,v)-plane free); with C/100-101 and the Hopf property of B_5 the universal space U_5 has group B_5; U_n surjects onto B_n; (5,6) sample exported (fingerprint pending).
10. **Unions** (torsion/32, cross-lane): the universal space of a union is the product of the components' universal spaces times C^2, so the marked product holds universally, with the universal-level peripheral product; Lemma L transfers it to every union member with the maximal number of finite mutual intersections (for graph duals: deg(P_i - P_j) = n - 1, i.e. n(n-2) + n - 1 mutual nodes). Translates have n - 1 intersections at infinity, lie on Sigma, and are exactly where C/99's countercontrol lives. Exact check: generic (3,4) pair has 21 = 8 + 2 + 11. Proposed consumer: C/87's product-Euler theorem for generic unions; the surviving reducible geometry is the degenerate locus (escaped intersections).
11. **Member-level peripheral groups** (torsion/32 section 8): for generic unions the member-level peripheral group equals the universal product `C_(B_n)(half twist) x B_n` (Lemma S applied to the boundary circle bundle), supplying C/87's `(H*)` beside `(P)`; the product-Euler consumer therefore applies to every pair of ordinary graph duals with `deg(P_1 - P_2) = n - 1` and transverse mutual nodes.
12. **E6 local kernel** (torsion/33): exact Tietze computation: every cusp-cusp-node refinement of the E6 braid `(s_1 s_2)^4` has local group `B_4`, the E6 germ has `T(3,4)`, and `ker(T(3,4) -> B_4) != 1`; so the all-degree E6 group statement needs the non-local "quartic-core" mechanism (present in the seed, C/100-101), not a local lemma. Degree six: explicit epimorphism onto `B_6` and `B_6` fingerprint (torsion/31), injectivity certificate still to be produced.
13. **Exact criterion and Theorem U** (torsion/34): a stratum has a line-slice certificate iff its q-space evaluates onto C^3 at every triple of fibre roots; every curve is generic in its own minimal stratum, so a nonabelian curve is rigid on a triple over every u_0; single-point jet strata are Z for s >= r + K + 1 (168-cell exact check), so one E6 or A4 plus nodes is abelian outside the graph-dual degrees (r, r+1).
