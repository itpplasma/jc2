# Luna review: complete bounded representatives of source cohomology

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPED-REPAIR.**

The review audits `11-bounded-representatives-of-source-cohomology.md` under
its stated smooth, geometrically integral generic-curve hypotheses. The local
finite-pole complex, Riemann--Roch dimensions, jet calculation, moment
functional, and source/value trace distinction are consistent. The result is
not a source-global Keller cancellation theorem.

## Passed statement

For a smooth projective genus-≥2 curve over `k=C(t)`, with complete reduced
boundary split into finite omissions `S_f` and q-poles `T`, and with all
finite q-ramification retained, the map

    f -> [f dq],   f in Fcal = L(Kq + Z - E)

has image

    ker(ell_q : H^1_dR(W) -> k),

where `W` fills the q-poles and `ell_q` is the value-weighted finite-residue
moment. The displayed dimensions and kernel

    dim image = 2g + s_f - 2,
    dim ker = g + s_i - 1

follow with the one-dimensional constant kernel of `d` included. The local
omitted Laurent quotient is acyclic in characteristic zero, so the coefficient
complex computes the stated de Rham group. Constant independent jets at the
infinity points satisfy the single residue relation, giving the claimed jet
surjectivity. The trace-field/value-field quotient and the `H_zero` subspace
are correctly kept distinct.

The projectable connection `D_c` is valid on the finite-pole complex. The
connection-independence paragraph needs one algebraic repair: for
`c' = c + Delta*b`,

    D_{c'}(f)-D_c(f) = D_q(Delta*b*f),

not merely `Delta*b*D_q(f)`. Since `Delta*b*f` lies in `J` for `f in M`, the
quotient-level connection is nevertheless unchanged; the chain-homotopy
identity must be written with the full product rule. The statement does not
claim that `D_c` preserves the sharper complete bounded subspace `Fcal`.

## Exact scope and first gap

For an actual Keller source `B=C[x,y]`, clearing finitely many `P`-denominators
does place a finite basis of representatives in the original source
localization, after scalar multiplication. It does not produce an unscaled,
connection-preserving polynomial lift, nor does it annihilate the moving
moment hyperplane or the nonzero quotient

    H_bnd / H_zero ~= {r : tau(r)=tau(T r)=0}.

**First unsupported implication:** bounded representatives for generic source
cohomology force the actual whole-plane Keller equations to make the moving
moment functional horizontal/zero (or otherwise supply a bounded repair on the
nonzero trace quotient).

## Nonclaims and finite follow-up

This node does not prove A0, C0, E, a global filtered exactness theorem, or JC2.
Finite checks remain: replay the omitted-Laurent acyclicity, multiple infinity
jets, equal-value source branches, and the stated `y^2=q^5+t` dimensions.
