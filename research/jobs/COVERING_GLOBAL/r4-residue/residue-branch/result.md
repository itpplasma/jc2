# Complete ramification ledger for the index-three, residue-two branch

**Disposition: covered by the sibling e3-f2-source packet; no separate extension.**
Conditional on C3 and its banked inputs, every actual omitted component with
`(e,f)=(3,2)` has the same residue-cover ramification profile recorded below.
The packet does not construct a Keller source or fill the other components of
its carrier.

## Finite and infinite branches

The existing same-source reconstruction fixes the normalization map, after
affine coordinates, as `psi(t)=t^2`. Its completed map is
`[T:S] -> [T^2:S^2]` on `P1`. Thus the complete branch set consists of:

| target value | normalization points | local degree | status |
|---|---:|---:|---|
| `q0=0` | one, `t=0` | 2 | one simple finite branch point |
| `q != q0`, finite | two, `t=±sqrt(q)` | 1 each | unramified |
| `infinity` | one | 2 | one simple branch point at infinity |

At `q0`, the selected plane branch has pair `(m0,2m0-1)` and
`(k,ell,b)=(2,4m0,4m0-6)`. At each other finite normalization point the
mark is `(k,ell,b)=(1,3+beta(q),beta(q))`; both points over the same `q`
select the same intrinsic branch and hence the same `beta(q)`. Only finitely
many `beta(q)` are nonzero. The infinity ramification belongs to the
compactified residue cover; it is not a finite term in the boundary budget
and determines no plane-infinity germ.

The component contributes
`6 + (4m0-6) + 2*sum_{q!=q0} beta(q) >= 8` to
`mu=1+sum_j e_j f_j+sum_j sum_t b_j(t)`. The cited C3 argument separately
gives `mu>=11`; neither is a degree cutoff or a source realization.

## Provenance and boundary

These statements are already proved conditionally in
`../e3-f2-source/result.md`, whose independent Luna Low review passes the
map, finite marks, infinity ramification, and budget transfer assuming C3.
That review identifies C3 and its banked QS/QSE/ZC/budget inputs as the first
unproved theorem-level dependency. This capsule adds no new argument. It does
not extend `f<=2` beyond index three, classify the other missing primes, or
close `COVERING_R4_RESIDUAL`.

**Consumer state:** this finite/infinite ramification subtask is covered by
the sibling packet, conditional on C3; the source-level R4 residual remains
open. No parent status is changed.
