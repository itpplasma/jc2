# Full-array continuation on the saturated `D=0` collision stratum

**Disposition: precise block after the named discriminator; no exclusion.** The collision-motion calculation gives an exact necessary geometry for `D=0`, but I do not obtain an implication from the complete same-pair `R/J/H` and literal-membership arrays that removes this stratum. The strongest retained conclusion is conditional on a hypothetical full source pair and keeps singular and nonreduced points.

Let `δ=t1-t2`, and work on the diagonal-saturated open set `δ≠0` with divided differences `F=(P(s,t1)-P(s,t2))/δ` and `G=(Q(s,t1)-Q(s,t2))/δ`. Write `V_i=(P_t(s,t_i),Q_t(s,t_i))`, `U_i=(P_s(s,t_i),Q_s(s,t_i))`. At a collision, `det(U_i,V_i)=κ≠0`, so both `V_i` are nonzero. On `D=-det(V1,V2)/δ²=0`, there is a unique `ρ∈C*` with `V2=ρV1`; the two endpoint Jacobian equations imply

```text
det(U2-U1,V1)=κ(1/ρ-1).
```

The divided-difference conormal matrix has rank exactly one there. Its undivided motion equation is

```text
M (dt1,dt2)^T = -(F_s,G_s)^T ds.
```

At a smooth point of a one-dimensional collision component, the total conormal Jacobian must have rank two. Thus its left-kernel compatibility fails, and the tangent has `ds=0`: the projection to `s` is ramified. If the compatibility holds, the total rank is one and the point is singular. This is only local scheme geometry; it neither removes singular/nonreduced points nor proves that a complete coefficient array avoids them.

The requested full-array discriminator remains unresolved. In particular, the necessary endpoint identity does not force `ρ=1` or contradict `κ≠0`; and the power rows `H`, Jacobian rows `J`, and literal membership rows `R` have not been eliminated jointly after restricting their *same* finite coefficient arrays to the saturated `D=0` ideal. No division by `D`, independent choice of endpoint jets, or truncation to reduced geometric points is justified. A valid next step needs an exact ideal/module argument controlling all allowed coefficients and polynomial termination on every `D=0` component, with both endpoint Jacobians and every membership row retained. No such argument is supplied here.

The strongest available hostile same-source control is the exact `d=6,h=2,k=3` resonant prefix in `collision-full-support-control/result.md`: one pair satisfies the line collision, `κ=1`, literal membership, power rows through `s^5`, Jacobian rows through `s^4`, and both endpoint equalities, yet its collision has `D=7/4`, not zero. The next order-six repair is inconsistent for those fixed lower jets. This control falsifies any inference from those finite rows to a full pair, but it is not a `D=0` counterexample and therefore does not falsify a possible full-array exclusion of the `D=0` stratum. The tested tangent variants likewise retain that same nonzero `D`; they do not classify arbitrary collision jets.

Scope: residual-array geometry only. This yields no literal target-ring integrality, no `q=1`-to-`q>1` transfer, no source-wide exclusion, and no singleton/multiple-prime split. It is not a proof of the requested full-array implication; the exact block is the missing elimination on the saturated `D=0` scheme. No test or finite search was used.

## Frozen inputs

- Base: `35294bce6ab26ad06d13c49d14046853f68b70c9`.
- Existing motion calculation: `dzero-ramification-20260926.md` (SHA-256 recorded in the accompanying freeze).
- Existing same-source prefix/control: `collision-full-support-control/result.md` and `verify_repair.py` (hashes in freeze).
- Consumer routing and scope: `controller-paths.md`, `w16-assembly.md`, and `docs/agent/mathematical-contract.md` (hashes in freeze).
