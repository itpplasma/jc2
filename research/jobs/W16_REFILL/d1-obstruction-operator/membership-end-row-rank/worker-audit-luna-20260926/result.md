# Independent audit: membership/end-row rank reduction

26 September 2026. **Frozen scope passes; continuation remains precisely
blocked.** Consumer W16_INTEGRALITY. This review concerns the unchanged marked
source `I=C[s,t] intersect C[1/s,s+s^3*t]`, the admitted fixed-leading-data
arrays in the frozen result, and no chart admission or source/cover transfer.

## Independent reconstruction

Write `A=z^p P(s,1/z)`, `B=z^q Q(s,1/z)`, `N=h*A*B_z-k*B*A_z`, and
`D=p+q-2`. From `hq=kp`, `U_P(Q)=-t^D N(s,1/t)`. In `C(s)[[z]]`,
`(B^h/A^k)'/(B^h/A^k)=N/(AB)` and the quotient has constant term
`lambda`. Since `A,B` are units and the field has characteristic zero,
`ord N>=D-1` iff `B^h/A^k-lambda=O(z^D)`. Coefficientwise descent from
`C(s)` to `C[s]` gives the exact polynomial equivalence
`deg_t U<=1 iff deg_t(Q^h-lambda*P^k)<=w`. Its first coefficient gives
`B0^(h-1)*[t]U=-D*A0*[t^w]W`; thus `[t]U!=0` is exactly strictness. This
argument divides by no polynomial on an individual s-fiber.

With the constant leading ratio, `J(P,W)=h*Q^(h-1)*K`, where
`K=P_s Q_t-P_t Q_s`. The degree bound is `deg_t K<=1` (or `K=0` by the
domain property). Direct expansion gives its two coefficients as the stated
`C0,C1`; hence `K=kappa in C*` is equivalent to `C1=0,C0=kappa`, retaining
the actual low endpoint even when `b0=0`. No higher Jacobian row is omitted
once the complete power-support condition holds.

The proposed basis `E_(j,ell)=c^a s^b t^(j-a)`, `ell=3a+b`, `0<=b<=2`,
spans each `I_N`: the top literal membership row bounds the leading
coefficient by `3N`, these elements realize every allowed leading monomial,
and subtraction followed by induction leaves `I_0=C`. Distinct leading
coefficients give independence. For fixed `B0`, every allowed Q is exactly
the canonical lift plus `I_(q-1)`. If `F` has degree `j<q`, its leading
Wronskian term is `h*(j-q)*A0*f_j*t^(p+j-1)`, which survives projection to
degrees at least two because `p>=3`. Thus `T_P` is injective for every
permitted P, including repeated roots and proper powers.

After adjoining `tau,kappa`, the homogeneous system has zero kernel:
injectivity first kills Q's free coefficients, `S!=0` then kills tau, and
the retained `C0-kappa` row kills kappa. Therefore every specialization has
full column rank. On each maximal-minor patch the augmented minors test
consistency, and Cramer's numerators test `tau*kappa!=0`; the union over all
patches, intersected with every profile open, is exact. A single pivot,
generic rank, or rank of M alone cannot exclude a profile. No issue was found
in the frozen equivalence or its exact all-pivot criterion.

## Dispatched next test and precise block

The frozen criterion does not perform the continuation’s additional
discriminator. It does not parameterize a residual P-profile together with
the repeated-root Euler equations, append those constraints to the
compatibility ideal, or eliminate on all maximal-minor patches. I found no
identity forcing the unique `kappa` numerator to vanish and no full-array
point with `tau*kappa!=0`. The rank theorem cannot supply either conclusion.

The neighboring layer-two local-to-global result concerns R2/J2 and the next
membership row; it does not substitute for the full-array solve with all
membership rows and both endpoints. Its repeated-root regularity conditions
cannot be treated as already eliminating the present full system. A complete
continuation needs the exact residual profile parameterization and the
specified repeated-root equations as polynomial conditions, followed by
the all-patch open-locus elimination (or a universal numerator identity).
Until that calculation is supplied, this is a precise block rather than a
profile exclusion or surviving array.

## Verification and scope limits

Ran the frozen `verify.py`: **PASS**. It checks finite exact controls,
membership substitutions, rank examples, and mutation/endpoint oracles. These
checks corroborate signs and detect bounded failure modes; the uniform claims
above follow from the algebraic arguments, not extrapolation from those
controls. No separate verifier for the repeated-root all-patch elimination
exists or was run. No files in the frozen candidate were changed. No
promotion is claimed.
