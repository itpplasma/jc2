# Independent review: complete-pencil conductor / RH dependency

Review status: **PASS WITH SCOPE**. The scalar aggregation mechanism audited
here closes exactly as claimed. No theorem is promoted and no broader U2
obligation is discharged.

## Frozen inputs

- Exact base commit: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`
- Tracked worktree patch SHA256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- Reviewed `result.md` SHA256: `45a7980a67f052e9c289a8eb7f2cd7d80baf91674cf8cec53e08dc076036115b`
- Reviewed inputs: the frozen author result and
  `research/coord-20260926/proof-paths/w16-assembly.md`.

## Audited claim and scope

For one unchanged actual pair `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`,
let `S=C[x,y]`, literal `R=C[P,Q]`, `L=Frac(S)`, `K=Frac(R)`,
`mu=[L:K]`, and let `A` be the finite normalization of `R` in `L`.
The audit retains every actual missing codimension-one prime of this source
and chooses one generic pencil in the same source frame. A generic member
`C={g(P,Q)=a}` is smooth; its complete normalization has `b` components
and total genus `G`. Its degree-`mu` maps to `P1` are the actual restrictions
of `tau(P,Q)` on this pencil, not maps on a Kummer or other cover.

Every omitted point of the normalized pencil is retained. At finite `tau`
values it contributes `e_p-1` to `B`; every pole is in `W`, with its actual
order `E_p` and its own `m_p`. Thus `sum_W E_p=mu`; no pole is discarded,
and no cover lift is counted as a new source point. For a generic line, the
usual prime grouping has `f_i deg(Gamma_i)` geometric points above each
actual missing prime, with its generic ramification index; pointwise `B`
also includes all zero contributions from unramified missing points. The
argument allows arbitrary `b,G`, all residue and ramification distinctions,
and singular image branches.

## Audit of the bridges

The local formula (4) is valid for the whole reduced local plane-curve
algebra at each infinity point. With `T=C[[v]]`, its trace dual is
`Phi_z^(-1)O`; the normalization trace dual on branch `p` is
`(dv/ds_p)^(-1)C[[s_p]]`. Dualizing the conductor inclusion gives the
least conductor order
`c_p=ord_p(Phi_z)-ord_p(dv/ds_p)=ord_p(Phi_z)-(m_p-1)`.
Because `Phi` is the equation of the whole local curve, cross-contact with
every other branch at that point remains in `c_p`; branch-factor replacement
would be invalid and is not used.

The differential calculation is in the source frame:
`d tau = kappa0*v^(D-3)*dv/Phi_z`. It is an identity of rational
differentials, so zeros of `g_y` create no excluded cases. It yields (5),
and then (6) separately at each finite-value end and each pole. Summing
keeps all of `W` and gives (9), using `sum m_p=D` and `sum_W E_p=mu`.

The conductor--delta count applies to the reduced projective closure,
including reducible and singular points: `sum c_p=2 delta`. The normalization
exact sequence and plane arithmetic genus give
`2 delta=D(D-3)+2b-2G`, hence (8). This uses the whole projective curve and
does not replace its actual conductor by branchwise unibranch conductors.

Riemann--Hurwitz for these same complete component maps gives
`B+sum_W(E_p-1)=2G-2b+2mu`, which rearranges to (10). Finally, direct
expansion of the four defined residuals verifies the exact polynomial
identity (11):

```
E_adj + (D-3) E_degree + E_RH
= H-(D-3)m+B-mu-w
= E_local.
```

Thus there is no first invalid bridge in the audited scalar argument. After
the degree and local identities are imposed, adjunction and RH are opposite
expressions for the same residual. Reindexing genera, ramification, contacts,
or boundary cardinalities cannot create a second scalar equation.

## Scope remaining open

This PASS closes only the proposed aggregation of complete-pencil local
conductor/Jacobian totals with plane adjunction as a source of a new scalar
exact-J defect. It does not show that arbitrary numerical ledgers are
realizable by a plane curve or by a Keller source.

Surviving U2 information may come from an independently established
source-specific constraint on the complete contact/characteristic data, the
actual realization and mutual contacts of all W-branches, special fibres,
or a source-degree/image-degree inequality proved for the unchanged source.
Such input must add content not already encoded in (1)--(11), and retain the
same source, literal `R`, all actual missing primes, and every infinity place.
The result does not exhaust U2, does not establish or refute the proposed
degree bound under full Keller hypotheses, and makes no claim about U1 or U3.
