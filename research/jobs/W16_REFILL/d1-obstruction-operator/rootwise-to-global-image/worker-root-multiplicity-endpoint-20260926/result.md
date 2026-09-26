# Root-multiplicity obstruction from the same-array endpoint

26 September 2026. Consumer `W16_INTEGRALITY`. This proves emptiness of the
fixed `d=1,p=2,q=3,deg(r)=3` same-array fiber over `C` under the retained
nonzero low endpoint. It uses one unchanged polynomial pair, the complete
arrays, exact R rows, literal memberships, and `kappa != 0`. It does not infer
a global polynomial from separate local solutions. The corrected membership
rows and the current independent Luna review are in
`worker-global-image-correction-20260926/`; the superseded `u^4*B1` row is not
used.

## Exact common-array argument

Use the notation from `full-array-cut.md`:

```text
A0=alpha*r^2, B0=beta*r^3,
P=X+A1*t+A0*t^2, Q=B3+Y*t+B1*t^2+B0*t^3,
alpha,beta != 0, deg(r)=3.
```
The exact same-array rows retained in the corrected system include

```text
R0: B0^2=lambda*A0^3,
R1: 2*A0*B1=3*B0*A1,
R2: B1^2+2*B0*Y=lambda*(3*A0^2*X+3*A0*A1^2),
E0: X'*Y-A1*B3'=kappa,  kappa != 0.
```

Since `r` is nonzero and `alpha,beta` are nonzero, R0 gives
`lambda=beta^2/alpha^3`. R1 is an identity in the domain `C[s]`; cancelling
only the displayed common nonzero polynomial factors gives

```text
B1=(3*beta/(2*alpha))*r*A1.
```
Substitute these identities into R2 and collect terms. The resulting
cross-multiplied polynomial identity is

```text
r*Y = (3*beta/(2*alpha))*r^2*X
       + (3*beta/(8*alpha^2))*A1^2.                (R2')
```
In particular `r` divides `A1^2` in `C[s]`: subtract the first term on the
right, which is divisible by `r`, and use that the nonzero scalar
`3*beta/(8*alpha^2)` is invertible. This is a global divisibility consequence
of the common polynomial R rows, not a patching of pointwise roots.

Factor the cubic over `C`. At a root `a` of multiplicity `m`, let
`n=ord_a(A1)`. Since `r | A1^2`, `2n >= m`. If `m=1`, then `n>=1` and
`ord_a(A1^2/r)=2n-1>=1`; both terms in (R2') after division by `r` vanish at
`a`, so `Y(a)=0`. If `m=3`, then `n>=2`, hence
`ord_a(A1^2/r)=2n-3>=1`; again `Y(a)=0`. Every degree-three polynomial has a
root of multiplicity one or three: the only other partition, `(2,1)`, has a
simple root. Thus there is always at least one root `a` with both
`A1(a)=0` and `Y(a)=0`.

Evaluate the retained endpoint E0 at this same point. Its left side is
`X'(a)Y(a)-A1(a)B3'(a)=0`, contradicting `kappa != 0`. The argument never
divides by `A1`, `X'`, `Y`, `B3'`, or a potentially vanishing endpoint
coefficient.

## Result and scope

Therefore the corrected fixed-profile full-array system is empty already from
R0--R2 and E0 over `C`; imposing K1--K2, R3--R6, the other endpoint
`G3=B3^2-lambda*X^3`, all seven corrected literal P/Q memberships, the
hatted-infinity condition, and polynomial termination cannot restore a
completion. In particular every scalar point on the exact second-layer affine
fiber `X=Xstar+u2*T`, `Y=Ystar+(3/2)*(beta/alpha)*r*u2*T` that is coupled to a
common full array and the retained endpoint is excluded. This conclusion is
not an infinity or J2 residue obstruction: `deg(r)=3d` still has automatic
infinity solvability, and the exclusion occurs only after imposing global
R0--R2 and the same-array low endpoint.

The proof is confined to `d=1,p=2,q=3,deg(r)=3` and the specified unchanged
polynomial pair. It gives no q=1-to-q>1/source-cover transfer, no admission of
other charts or profiles, and no singleton/multiple-prime conclusion.
