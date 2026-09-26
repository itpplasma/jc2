# Independent review: low ordinary-t endpoint jets

25 September 2026. **PASS, endpoint-local scope.** The Bezout classification,
membership-level first-jet lift, same-pair bottom identities, and stated
degree/support mismatch are correct. This packet supplies neither a source-
profile array nor a full nonzero-Jacobian pair or obstruction.

## Freeze and artifacts

The frozen base `b16ccaa51b28fce3bd21aa82c21215c774082b1b` exists. All 15
listed input hashes and the result, verifier, and patch hashes in `freeze.json`
match. The patch SHA-256 is
`c93d8e5f87be478e05a0e150df7f489d0de1ff980cdd0e8513b4cb54a1b7772b`, equal
to the frozen source-worktree-patch digest. Parsing the patch confirms it adds
exactly `result.md` and `verify_low_endpoint.py`, byte-for-byte matching the
working files. The checkout had advanced to `5ed8a7a4833eb1dbbf535b8dfe984fedaf14e996`
by the time of this audit; the frozen base still exists and every listed input
remains hash-identical.

The requested verifier exits 0. Independently, for the displayed witness the
bounded rows are

```text
H^P_0..H^P_6 = (0, 1, U, -U^2, 0, 0, 0),
H^Q_0..H^Q_9 = (-kappa*U^2, kappa*U^3, 0, ..., 0),
```

so each is a polynomial as required by the selected-ring membership criterion.

## Endpoint and first-jet argument

Put `A=f'` and `B=g'`. The equation `A*v-u*B=kappa` has a polynomial
solution for fixed nonzero `kappa` exactly when `(A,B)=C[s]`: a solution puts
the unit `kappa` in this ideal; conversely, if `a*A+b*B=1`, take
`v0=kappa*a`, `u0=-kappa*b`. If `(u0,v0)` is one solution, a difference
`(du,dv)` satisfies `A*dv=B*du`. Coprimality implies `du=A*r`, `dv=B*r`
for one `r in C[s]`, including cases where one derivative is zero. This
proves the stated full solution family. Any additional coefficient-degree cap
can restrict that family; the criterion here is for unrestricted polynomial
jets.

For arbitrary `f,u in C[s]`,
`P_f,u=f(c)+t*(u(c)-c^3*f'(c))` is in `I`: every term is a polynomial in
the generators `c,t`. At `t=0`, `c=s` and `c_t=s^3`, so its value is `f(s)`
and its t-derivative is `s^3*f'(s)+u(s)-s^3*f'(s)=u(s)`. The same proof
applies to `Q`. Thus membership itself adds no first-jet relation; any
separate degree cap remains in force.

For `P*=c-(st)c^2=s-2s^5t^2-s^7t^3` and `Q*=kappa*t`, both are visibly in
`I`. Their jets are `(f,u,g,v)=(s,0,0,kappa)`, hence
`f'v-u*g'=kappa`. For `W=Q^h-lambda*P^k`, direct coefficient extraction gives
`W0=-lambda*s^k`, `W1=0`, and

```text
f'*W1-u*W0' = h*g^(h-1)*(f'*v-u*g') = h*kappa*g^(h-1)=0  (h>=2).
```

This is exactly the t^0 chain row of `J(P,W)=h*Q^(h-1)*J(P,Q)` for the same
pair. It establishes bottom-row compatibility only; it does not assert that
the witness meets the full power-support or later-row constraints.

## Carrier failure and hostile controls

For the stated source range, `p=dh>=6` and `q=dk>=6`, whereas the witness has
`deg_t(P*)=3`, `deg_t(Q*)=1`. At `(d,h,k)=(3,2,3)`, `w=5`, but
`Q*^2-lambda*P*^3` has degree 9 and leading coefficient `lambda*s^21`.
Thus the witness fails the target degree and power support; its low-row success
cannot be promoted to a same-profile array. For the constant profile the
zero-padded coefficients at t-degrees `p,q` are zero. The result's phrase that
the actual top coefficients `-s^7,kappa` are not the required nonzero
constants is imprecise if read as saying both are nonconstant: `kappa` is a
nonzero constant, but it occurs at t-degree 1 rather than the required t-degree
`q`. The degree mismatch already proves the claimed carrier failure.

The reviewed exact-power/membership family in the strict delta-one certificate
has `kappa=0` and a source-filtered degree profile; its first-order tangent
obstruction concerns perturbations of that family only. It excludes neither
higher-order deformations nor unrelated nonzero-kappa pairs. The arbitrary-jet
control has nonconstant full determinant, despite passing bounded boundary
tests, so it is not a full Keller control. Neither hostile control changes the
endpoint-local verdict or justifies a full-array conclusion.

## Audit verdict

VERDICT: PASS
REVIEWED SCOPE: Unrestricted polynomial low ordinary-t jets, their realization
in `I`, the displayed witness's bottom power/chain rows, and its explicit
failure of source degree and full power support.
FIRST BAD BRIDGE: None within this scope. Extending the local argument to a
source-profile array remains unsupported and is explicitly left open.
EVIDENCE: Bezout ideal argument and kernel parameterization above; direct
generator and derivative calculation for the lift; exact coefficient and
degree calculations; frozen hashes and verifier output.
REPLACEMENT ARGUMENT: None needed.
CONDITIONAL SUFFIX THAT SURVIVES: Any full-array continuation must couple the
low row to the retained leading profiles, complete R support, later Jacobian
rows, and all membership rows on one pair. The separately reviewed endpoint
chain result still makes the high endpoint dependent on the low row under the
full power identity.
UNNECESSARY DEPENDENCIES: No ODE classification or high-row computation is
needed for the local Bezout result.
NON-CLAIMS: No profile survivor or exclusion, full-array nonzero-kappa control,
source admission, W16 result, or JC2 conclusion.
REOPENING CONDITION: Supply a same-pair argument coupling the Bezout parameter
to the required leading profile, complete power support, and remaining R/J/H
rows, or prove a degree-capped endpoint obstruction.
