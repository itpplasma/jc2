# The final `I_1` rational-primitive equation is not a separator by itself

2026-09-16. **NEGATIVE CONTROL / exact scope theorem.**

This closes Chunk 8. It does not prove H10. It isolates exactly where the
remaining source information lives and prevents a false residue argument.

## 1. Exact one-root residue calculation

Consume the R10-09 all-m moment theorem at its stated scope. After the
reviewed one-root reduction, translate the unique root of `M` to `v=0` and
write

    M=mu*v^b,        mu != 0, b>=1.                       (1)

The final sourced equation is

    I_1'=-kappa*C_0,
    C_0=w/M-T_0/M^2.                                     (2)

Near `v=0`, write

    w=sum_(r>=r0) w_r v^r,
    T_0=sum_r tau_r v^r.                                 (3)

Then

    C_0
      =mu^-1 sum_r w_r v^(r-b)
       -mu^-2 sum_r tau_r v^(r-2b).                      (4)

Hence the local rational-primitive condition is exactly

    Res_(v=0)(C_0 dv)
      =mu^-1 w_(b-1)-mu^-2 tau_(2b-1)=0,                 (5)

or equivalently

    tau_(2b-1)=mu*w_(b-1).                               (6)

At every other finite point `M` is a unit, so there is no finite pole from
(2). The residue at infinity is then automatically the negative of (5).
Thus, after the one-root reduction, **ordinary rational integrability of the
last source equation is one scalar coefficient condition**.

This calculation is independent of whether the adapted coordinate happens to
be normalized further to `w=v` or `w=v+w_0`; those are special cases of (5).

## 2. Why (6) cannot be declared impossible from the collapsed system

R10-09 explicitly retains `T_0` as an exact recovered tail coefficient and
states that for arbitrary rational `T_0` the residues in (2) can vanish. The
unit-triangular moment transform proves equivalence to the residual rows, but
it does not add an equation fixing `tau_(2b-1)`.

The upstream equality-order analysis says the same thing in intrinsic terms:

- R9-05/22 identifies every surviving local equality branch with a near
  Davenport--Zannier pair; such local pairs exist and the sourced low-degree
  Wronskian window has genuine parameters.
- R9-05/24 solves the source-free local deformation complex. After quotienting
  Hamiltonian/target/source gauges, the remaining historical `Res_j`
  conditions are **global polynomial descent plus the opposite endpoint**.
  They are not consequences of the local principal pair.
- R9-05/07's protected first-source jet becomes a polynomial marked
  obstruction only under its explicit PN hypothesis; without a same-global-
  polynomial normalization one may not transfer that jet to the opposite
  endpoint.

Therefore the coefficient `tau_(2b-1)` in (6) is precisely in the surviving
global-mark quotient. Calling it free is too strong globally; calling it
already fixed by the moment equations is false.

## 3. R12-03 confirms the literal all-strata location of the missing equation

The latest R12-03 branch (`76d028e...`) proves the all-strata equivalence

    H10 on kappa!=0
      <=> a literal homogeneous source-nilpotence certificate
          kappa^a h0^D in J_h                            (7)

for the COMPLETE marked forcing algebra. It also proves that nonresonant
Newton sectors split, common-power blocks are the only pure-grade survivors,
and the bounded raw U1 rectangle is not itself a stable lattice.

Its final status remains OPEN because the actual post-H9 cap-preserving system
has not yet supplied (7). The remaining finite variables are exactly the
constant/common-power resonant modes, high quotient/cap modes and transported
inverse-image/endpoint marks.

Consequently, an argument that derives a contradiction from (5) without using
those modes/marks would prove more than the literal algebra permits and would
repeat the already falsified 'bottom moment alone' shortcut.

## 4. Sharp falsifier for the scalar route

For any `mu!=0`, integer `b>=1`, and chosen Laurent/polynomial germ `w`, choose
`T_0` so that

    tau_(2b-1)=mu*w_(b-1).                               (8)

All other coefficients of `T_0` may be arbitrary subject to the ambient
finite support. Then `C_0 dv` has zero residue at its only finite pole and
therefore has a rational primitive. This does **not** construct a complete
H10 solution because the original source marks may reject this `T_0`; it does
prove that the scalar primitive equation alone cannot reject it.

Thus the target of Chunk 8 is rigorously falsified in its mark-free form:

> the last `I_1` equation becomes terminal only after the exact transported
> global marks are evaluated on the coefficient (6), or equivalently after
> one proves the literal source-nilpotence certificate (7).

## 5. Route decision

**PIVOT.** Do not continue taking residues of (2) without a new theorem that
computes `tau_(2b-1)` from the original polynomial pair. The next attack will
return to finite algebraization of the H9 terminal eigenfunction and use its
minimal polynomial coefficients, which are already rational functions in the
ORIGINAL source field and therefore avoid the unconstructed H10 sheet
projector. The first question is whether a nonzero minimal-polynomial
coefficient necessarily has the terminal radial leading datum forbidden by
the independently reviewed R12-05 rational-eigenfunction theorem.
