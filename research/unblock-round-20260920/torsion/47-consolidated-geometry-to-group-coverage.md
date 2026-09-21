# Consolidated geometry-to-group coverage (notes 25-46): exact statements, hypotheses, review status, and the residual list for termination theorems A and B

Author: coordinator (Fable 5.1), 21 September 2026. Status: consolidation; each item carries its own status. Nothing here promotes anything. Consumer: Codex integration and Luna review scheduling; PLAN items 1-3.

## A. Tools (universal-space machinery)

| tool | statement | status |
|---|---|---|
| Lemma S (25 s.3) | for `Y = (affine space) x C_v minus D`, `D` monic in `v`: `pi_1` of a generic fibre, hence of any slice containing whole fibres, surjects onto `pi_1(Y)` | author; used by all certificates |
| presentations (26 s.2) | plane-curve ZvK and hypersurface ZvK give `F/N(Gamma_ell)` and `F/N(Gamma)` with the same braid action | author; C/73-type inputs |
| Lemma L (26 s.3; C/122 line lemma) | off the explicit locus `Sigma` (generic number of distinct singular fibres, no escape) the slice group equals `pi_1(Y)`; generic-direction form (28 s.2b); needs no whole line in `Bif` (coprime type, or non-birational locus of codim >= 2: C/121) | repaired form C/122-123 reviewed for ordinary cusp cells; fixed-degree fixed-infinity exact-profile scope C/243 for note 40 |
| member adapter (40) | a member with exactly the prescribed singularities plus nodes has the generic singular-fibre count in a generic direction; `H_1(Y) = Z` by irreducibility of the parametrized discriminant | author; C/243 scoped review |
| exact criterion (34, corrected by C/193-194) | a line-slice certificate over `u_0` exists iff (P) `L_0` separates all root pairs and (T) `ev(L)` has rank 3 on every root triple | reviewed repair |
| certificate => `Z` | (P)+(T) at some fibre + Hattori + Lemma S + `H_1 = Z` gives `pi_1(Y) = Z` | author |

## B. Universal-group theorems

| theorem | statement | status |
|---|---|---|
| `X^(r,d)` (27) | maximal-cusp stratum, all `d >= 2`: `Z` (roots-of-unity slice) | author; C/124-125 universal affine cusp groups reviewed |
| cusp cells (28 s.1) | every non-graph-dual cell `(r,s,c)`: `Z`; graph duals `B_(r+1)` | author, C/119 review |
| Theorem U (34 s.3) | single-point jet strata, `s >= r + K + 1`: `Z` | author |
| Theorem M (36) | any fixed-`p` configuration of jet weight `D`, `s >= r + D`: `Z` (interpolation) | C/200 passes interpolation; member adapter now note 40 |
| special-infinity levels (35) | nonprimitive types, every level except the deepest one or two: `Z` (roots-of-unity slice) | author; C/121 requires the non-birational codimension per stratum |
| deepest level (42 s.2, s.5) | normal form `q = Pol(Q(p^(1/r))) + c`; generic-fibre certificates for every tested indecomposable `p` => `Z` for that `p` | normal form C/277 PASS; certificates author, per `p` |
| unions (32 s.1-2) | universal space of a union = product of the components' universal spaces x `C^2`; marked product; generic members (maximal finite intersections) inherit it | author; peripheral s.8 corrected after C/144 |
| union escape levels (45) | levels `k <= s - r`: `Z^2` (interpolation); roots-of-unity witness to `k <= s - 3` | author |

## C. Structure theorems for the nonabelian sector

| theorem | statement | status |
|---|---|---|
| Theorem R (38) | maximally rigid shear-invariant stratum => jet weight `D >= s - 1` (equality: `h_C = A(p)`, ramified multiplicities) | C/227 passes the core bound with the two repairs applied |
| Theorem P (39 s.2) | (P) fails on all fibres => `L_0 subset C[g]`, `p = P(g)`; indecomposable `p` => maximally rigid (Higman) | author |
| Theorem T (39 s.3) | (T) fails on all fibres, 3-transitive monodromy => `L subset C[p] + C[p] m_1` (generator in the saturation, not necessarily in `L_0`: C/225-226) | author, generator claim repaired |
| two-case template (39 s.4) | indecomposable `p`, 3-transitive monodromy, nonabelian => (R1) rigid with `D >= s - 1`, or (R2) twisted filling `q = A(p) + B(p) m_1` | author; (R2) tests abelian (39 s.8); C/267-268 exclude nonconstant polynomial R2 twists at source scope and identify canonical rank two with R1 for `r >= 3` |
| monodromy (44) | Müller/Jones: 3-transitivity automatic except power/Chebyshev type, `A_4` quartics, `PSL(2,q)`/sporadic degrees | author, import to verify |
| decomposable `p` (46) | `p = g^m`: cyclic cover pulls the curve back to the rotated union; group a quotient of a `Z/m`-extension of the union group; general `P(g)`: union with the orbital curves of `P` | author |
| trigonal series (41) | rigid trigonal configurations: `floor((s-1)/3)` nodes, quotient of `A(2k_1+1, 2k_2+1)`; `(3,5)` cusp+`A_4` = Artin `H_3` | paper; the balanced and adjacent families are source-closed by C/214-233 |
| general `r` (43) | exponent-sum/delta identities and presentation shape; `r = 4` templates | paper + data |

## D. Enumeration data (evidence only)

Note 37 and logs: rigid vertical configurations for `r <= 4`, `s <= 7` and `r = 3`, `s <= 11`; nonabelian ones found: torus knots, graph duals, `(3,5)` cusp+`A_4` (H_3), `(3,7)` `A_4+A_4`, `(3,8)` cusp+`A_8` (B_4 fingerprint), `(4,7)` vertical tangent + `A_4/A_6 + A_6` (T(2,7) fingerprint; the computed member is a tacnode degeneration). All others `Z` by simplification, Knuth-Bendix, or undecided at index <= 6 with trivial Alexander polynomial. Enumeration is stopped; it only tests the structure theorems.

## E. Residual list (what the geometry lane has not closed)

1. (R1) rigid heavy configurations outside the source-closed families: `(3,8)` `A_2 + A_8` (quotient of `A(3,9)` by two commutations), the `(4,7)` vertical-tangent templates and their generic members, higher `r`. These are explicit marked templates for the source consumers (conductor bound `2 delta_bad >= s - 1`, generating-core Euler, unibranch saturation C/251-252, one-fibre C/267).
2. Decomposable `p`: reduced to rotated unions (46); the union's own degenerate levels remain.
3. Exceptional monodromy types (44): power type closed by C/251-267; Chebyshev, `A_4` quartic, `PSL(2,q)`/sporadic degrees: finite lists, triple-orbital analysis not done.
4. Deepest special infinity: certificates per `p` (42 s.5); a uniform witness for all indecomposable `p`, the closed exceptional set, decomposable `p`, and special affine sub-strata.
5. Union residuals: the last `r - 1` escape levels (vertical translates and nearest relaxations), non-generic mutual position, components from heavy strata in translate position; `m >= 3` components at low contact (C/188-190 cover high contact).
6. Reviews outstanding: Lemma S, presentations, Lemma L general form, Theorems P/T, M's member adapter (now 40), deepest-level certificates, union products and levels.

## F. What would finish termination theorems A and B at the geometry level

A: (i) review of Lemma S / presentations / Lemma L; (ii) Theorem T without 3-transitivity or a treatment of the finite exceptional monodromy list; (iii) the decomposable-`p` union residuals. B: (i) a uniform deepest-level witness or a proof that the certificate condition holds for all indecomposable `p`; (ii) the special affine sub-strata of the levels (same machinery, per stratum). Everything else in the geometry lane is source-side consumption.
