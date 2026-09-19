# R27 q=3 opposite-face full Keller coupling — odd-scale obstruction

19 September 2026. **AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED; fresh Luna
review required.** Companion checker:
`check_q3_opposite_face_full_keller_coupling.py`. This is a source-faithful
leading-face implication only. It does not edit `PLAN.md` or
`docs/proof-graph.yaml`.

## Frontier packet

The fixed packet-local `[3,3]` and `[3,2,1]` controls do not themselves use
the mate equation `J(P,Q)=1`. The present calculation keeps the literal
native source rectangles and uses the full unit Jacobian at the opposite
face. It asks only what the first `x`-leading bands of an actual mate must
look like; lower bands and the source-to-chart bridge are not silently
discarded from the scope.

Let `m>=1` be the mate scale and assume the literal supports

```text
supp(P) subset [0,4] x [0,6],
supp(Q) subset [0,2*m] x [0,3*m],
J(P,Q)=1,
[x^4*y^6]P=1,
[x^(2*m)*y^(3*m)]Q=beta != 0.
```

Define the actual opposite `x`-leading bands

```text
A0(u) = [x^4]P(x,u),
H0(u) = [x^(2*m)]Q(x,u).
```

Then `A0` is monic of degree six and `H0` has degree `3*m` with leading
coefficient `beta`. The exact source-level implication is

```text
m*A0'(u)*H0(u) - 2*A0(u)*H0'(u) = 0.                (1)
```

Consequently

```text
A0(u)^m = kappa*H0(u)^2,  kappa != 0.               (2)
```

For odd `m`, every root multiplicity of `A0` must be even. Thus the actual
opposite-face profiles `[3,3]` and `[3,2,1]` are impossible on the nonzero
corner stratum. For even `m`, the exact surviving face is

```text
H0(u) = beta*A0(u)^(m/2),                            (3)
```

which is a positive-dimensional face-compatible locus, not a full
source-faithful Keller pair.

## Derivation from the literal source and full Jacobian

Use the honest local chart at the opposite coordinate point

```text
x=tau^(-1),  y=u,
det(partial(x,y)/partial(tau,u))=-tau^(-2).
```

The rectangle bounds give exact expansions

```text
P(tau^(-1),u)=tau^(-4)*(A0(u)+tau*P1(u)+O(tau^2)),
Q(tau^(-1),u)=tau^(-2*m)*(H0(u)+tau*Q1(u)+O(tau^2)),
```

with polynomial lower bands `P1,Q1`. Since `J(P,Q)=1`, the transformed
Jacobian is

```text
J_(tau,u)(P,Q)=-tau^(-2).                            (4)
```

The first coefficient of the left side is computed without any rank or
genericity assumption:

```text
J_(tau,u)(P,Q)
 = 2*tau^(-2*m-5)
     *(m*A0'*H0-2*A0*H0') + O(tau^(-2*m-4)).          (5)
```

Because `m>=1`, the power in (5) is strictly more negative than `-2`; the
unit Jacobian therefore forces (1) identically. This is a full `P,Q`
coefficient identity over the literal native support, not a packet-local
quotient and not a generic-rank obstruction.

Integrating (1) in `C(u)` gives (2). More explicitly, if `rho` is a root of
`A0` of multiplicity `e` and of `H0` of multiplicity `f`, the first local
coefficient of (1) is proportional to

```text
(m*e-2*f)*(u-rho)^(e+f-1).                          (6)
```

Thus every root of `A0` is a root of `H0` and `2*f=m*e`. The degree identity
`deg(H0)=3*m=m*deg(A0)/2` leaves no additional roots, proving the stated
factorization. This valuation argument retains root multiplicity and does
not divide by a discriminant.

## Consequences for the remaining profiles

For `m` odd, (6) requires every `e` to be even. Therefore:

```text
A0=(u-a)^3*(u-c)^3       => impossible,
A0=(u-a)^3*(u-c)^2*(u-d) => impossible,
```

when the displayed roots are distinct. Root collisions are a separate
profile, not an omitted generic case: the same identity retains them and
allows only even multiplicities on the odd-`m` stratum (for example `[6]`,
`[4,2]`, or `[2,2,2]`).

For `m` even, `A0` may have any degree-six profile and (3) is forced. The
leading-face data are therefore source-compatible in a positive-dimensional
family of monic `A0` coefficients, including `[3,3]` and `[3,2,1]`. This is
only a necessary leading-face condition; the next `tau` rows, the remaining
native source bands, and the affine submersion constraints can still be
incompatible.

## Degree-drop and zero strata

The nonzero-corner condition `beta!=0` is load-bearing. If the Q northeast
coefficient vanishes, `deg_u H0` or even the leading `x` band can drop; then
the correct first `tau` exponent and the relation (1) must be recomputed.
The checker and this note do not infer exclusion on that degree-drop branch.
Similarly, `[x^4*y^6]P=1` fixes the P leading band; removing it is a different
source cell. The case `H0=0` is included in the same Q degree-drop warning,
not silently treated as a solution of (1).

No localization at `A0'`, `H0'`, a root separation, or a residual scalar is
used. In particular, the identity remains valid at root collisions and
rank-drop loci. The only source assumptions are the displayed support,
nonzero corners, and the full polynomial equation `J(P,Q)=1`.

## Exact controls and first unsupported implication

The companion checker independently verifies the transformed-Jacobian
identity for generic lower bands, solves the odd-scale `[3,3]` and `[3,2,1]`
face equations at `m=1,3,5`, and checks the even-scale survivors at `m=2,4`.
The even controls use `H0=beta*A0^(m/2)` and satisfy (1) identically; they
are deliberately recorded as compatible leading faces, not promoted to
Keller pairs.

**Reusable result:** an actual literal q=3 Keller source with nonzero Q corner
and odd mate scale cannot carry the opposite-face `[3,3]` or `[3,2,1]`
profile. For even mate scale the full-Jacobian leading face forces the
explicit coupling (3).

**First unsupported implication:** the q=3 RNS passport/source hypotheses by
themselves force `beta!=0`, determine the mate scale parity, or make the
even-scale face coupling incompatible with the next rows. The source-to-chart
bridge, lower-band Keller equations, affine submersion, and full `[3,3]`/
`[3,2,1]` closure remain OPEN.

**Forbidden inferences:** (1) is not a generic-rank count; an even-scale
face survivor is not a full polynomial mate; a degree-drop corner cannot be
silently excluded; and the odd-scale obstruction does not cover collisions
or other source cells without the stated support hypotheses.
