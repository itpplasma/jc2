# Two-point cycle: exact target and first unsupported bridge

21 September 2026. Worker: Fable/Claude (reducible overlap/cycle lane).
Live main at start: `98a8b9aee4ba111ef9db91611924581aa077020b`; refreshed
during work to `71ed7a0a2fc2e4b738b86a176fdb7da29e6af01a`. Frozen
dependencies (blob ids) are listed in `README.md`. Scratch evidence only;
no authoritative status is edited.

## EXACT TARGET

Let `F: A2 -> A2` be a polynomial Keller map of generic degree `mu > 1`
whose COMPLETE reduced nonproper divisor is `D = C_1 u C_2`, with each
`C_i` irreducible and `A1`-normalized (finite birational polynomial
parametrization, C/287 notation `d_i, e_i = mu - d_i`). Assume `C_1` and
`C_2` meet in exactly two finite points `y_1, y_2`, both transverse
ordinary mutual nodes at smooth points of both components; every other
finite singularity of `D` is an intrinsic ordinary node of one component
or a unibranch point of one component. Select `T = {y_1, y_2}`; let `S`
be the finite special set of C/31/C/287 (all singularities and all points
with `n_y < d_i`), and `r := sum_{z in S \ T} Delta_z >= 0` the unselected
defect reserve.

Frames. Fix the C/300 section-3 objects: balls `B_{y_j}`, basepoints
`b_{y_j}`, normal tubes `P_i` over `C_i^o = C_i \ S`, and the two tube
connectors

    tau'  : b_{y_1} -> b_{y_2}   through the C_1 tube (an arc of C_1^o
                                  from y_1 to y_2, lifted to P_1),
    tau'' : b_{y_1} -> b_{y_2}   through the C_2 tube (an arc of C_2^o).

Let `h := tau'' * (tau')^{-1}` (a loop at `b_{y_1}` in `A2 \ D`, the
"cycle holonomy"), `T_1 := rho(tau')`, `T_2 := rho(tau'')` the sheet
transports, `R_i, E_i = Omega \ R_i` the branch retained/missing sets at
`y_1`, `A_{y_1}` the source sheet set at `y_1` and `A'_{y_2} :=
T_1^{-1}(A_{y_2})` the source sheet set at `y_2` pulled back through the
C_1 tube (this is the frame in which the C/300 argument would put both
selected local groups: `K_{y_1}` and `K'_{y_2} = tau' K_{y_2} tau'^{-1}`).

Claim to attack (the two-point-cycle extension of C/300 (F)):

    (CYC)  rho(h) R_2 = R_2 as a set, equivalently
           T_1^{-1}(R_2(y_2)) = R_2(y_1);  consequently
           |A_{y_1} n A'_{y_2}| >= 1 + r.

Quantifiers: for EVERY such Keller source, EVERY choice of arcs in
`C_1^o, C_2^o` and of the section-3 whiskers. The claim concerns the
complete divisor, with both nodes selected and both tubes actual.

Consumer. If (CYC) held, C/300's shared-sheet theorem would extend from
forest incidence to the two-point cycle with no repeated-component cost,
and C/287 (3)'s extra charge `e_2` for the second occurrence of `C_2`
would become unnecessary for this cycle. The downstream composition is
unchanged: shared fixed sheet + based joint generation (P3 of the union
review section 4) -> contradiction with transitivity -> `D` excluded.

Statement that becomes unnecessary if the target succeeds: C/287 (3)'s
`(c_2 - 1) e_2 = e_2` cost for the two-point cycle, and the forest
hypothesis of C/300 for `h = 2`.

## FIRST UNSUPPORTED BRIDGE

The C/284 tube lemma (reviewed inside C/300's scope) gives only

    T_1 R_1(y_1) = R_1(y_2),      T_2 R_2(y_1) = R_2(y_2)       (TUBE)

as sets. Nothing reviewed relates `T_1` to `R_2` or `T_2` to `R_1`. The
first unsupported arrow is therefore

    (TUBE) + C/126 branch separation at y_1, y_2 + ledger (B)
        ==>  T_1^{-1}(R_2(y_2)) = R_2(y_1).                        (*)

In source terms: a sheet that is C_2-missing at `y_1` lies on a branch of
the closure `Gamma_1` of the C_1-retained cover through a point of the
missing curve `Z_2` over `y_1`. Following `Gamma_1` along the arc to
`y_2`, that branch closes at some point of `Gamma_1` over `y_2`, which may
be a source point (in `A_{y_2}`), a `V_{y_2}` sheet, or again a `Z_2`
point. (*) asserts the third alternative always, up to defect reserve.
No reviewed statement constrains this closing-up.

## Exact identity replacing the bound (proved in `02-result.md`)

With the frames above and `V_{y_j}` the C/300 defect sheets,

    |A_{y_1} n A'_{y_2}| = 1 + r + Delta_{y_2}
                           - |A_{y_1} n (E'_2 u V'_2)|,

where `E'_2 = T_1^{-1}E_2(y_2)`, `V'_2 = T_1^{-1}V_{y_2}`. The
"cycle excess" `eps := |A_{y_1} n (E'_2 u V'_2)| - Delta_{y_2}` satisfies
`-Delta_{y_2} <= eps <= e_2`, and the C/300 bound holds iff `eps <= r`.
(CYC) is the special case `eps <= 0` for every arc choice.

## Falsification plan

(a) Permutation controls satisfying every reviewed local hypothesis (C/31
local counts, C/126 orbitwise (L), tube-group conjugation of meridians,
node commutation, C/284 set preservation, connected transitive image,
ledger (B)) with `eps > r`: `check_two_point_cycle.py`.
(b) Actual polynomial control of the target's type with nonabelian
complement group: `C_1: y^2 = x^3`, `C_2: y^2 = (x+3)(x-3/2)^2`, both
Chau type `(2,3)`, exactly two transverse finite intersections `(1, +-1)`
(Bezout: 9 - 7 at infinity), computed by numerical braid monodromy with
explicit tube paths: `zvk_two_cubics.py`, transitive actions by GAP.
(c) Wrong-frame control (non-tube connector): inside (a).
