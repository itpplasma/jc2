# Local-unit transfer review: simple roots in the selected delta-one shapes

26 September 2026. Independent reconstruction for `W16_INTEGRALITY`, frozen
at base `4d967f008699ed1548b17e5db8da5bc41682c136`.

## Verdict

**PASS, conditional on the reviewed selected-chart source hypotheses and the
exact full-array system.** The adapter in section 1 of
`delta-one-and-chart-adapters.md` satisfies the stronger simple-root theorem
for the listed profiles. No source-to-order, local-unit, endpoint, or
lambda-cancellation mismatch occurs. Therefore the same-pair full R/E system
has no solution with `kappa != 0` for `[3,1]` at its simple root, `[4,1,1]`
at either simple root, and `[5,1]` at its simple root.

## Reconstruction from one unchanged source pair

Use the selected carrier and one fixed `P,Q in I=C[s,t] intersect C[u,c]`,
with `c=s^3*t+s`, `J_(s,t)(P,Q)=kappa in C*`, coprime `h,k>=2`, and the
strict delta-one degrees. Set

```text
L=hk-h-k, p=dh, q=dk, w=dL+2, D=dhk-w=d(h+k)-2,
lambda=beta^h/alpha^k,
P=t^p A(s,z), Q=t^q B(s,z), W=Q^h-lambda P^k=t^w G(s,z), z=1/t.
```

The full polynomial arrays of this same pair satisfy, with no truncation,

```text
B^h-lambda*A^k = z^D G,                                           (R)
A_s*(wG-zG_z) - (pA-zA_z)*G_s = h*kappa*z*B^(h-1).                (E)
A_0=alpha*r^h, B_0=beta*r^k, G_0=c0*r^L*S.
```
All degrees/end rows are those of the actual finite polynomials: `deg_z A<=p`,
`deg_z B<=q`, `deg_z G<=w`, and the source leading coefficients are nonzero.
The chart membership rows for `P,Q` remain conditions on this same pair in the
original `s` coordinate; the local argument does not replace the pair, delete
rows, or assert membership for a translated pair. It needs only the already
valid consequence `P,Q in C[s,t]` for its final endpoint obstruction.

At any simple root `a` of this `S`, set `x=s-a`. The root-order adapter gives
`ord_a(S)=2 ord_a(r)/d=1`, hence `d=2m` and `ord_a(r)=m` for an integer
`m>=1`. Write arbitrary nonzero local units

```text
r=x^m u(x), S=x v(x), u(0)v(0)!=0.
```
Then the actual leading arrays—not newly chosen arrays—have

```text
A_0=alpha*x^(mh)*u(x)^h,       B_0=beta*x^(mk)*u(x)^k,
G_0=c0*x^(mL+1)*u(x)^L*v(x).
```
Thus `nu=mh`, `mu=mk`, `rho=mL+1`, and the leading constants are
`alpha0=alpha*u(0)^h`, `beta0=beta*u(0)^k`,
`gamma0=c0*u(0)^L*v(0)`, all nonzero. Crucially,

```text
beta0^h/alpha0^k = beta^h*u(0)^(kh)/[alpha^k*u(0)^(hk)] = lambda.
```
The local theorem's degree parameters agree exactly:
`p=2nu`, `q=2mu`, `w=2rho`, and
`D=2m(h+k)-2`. Higher terms of `u,v` are permitted `O(x^(e+1))` terms in
the theorem. Replacing `s` by `a+x` is an invertible affine notation change;
`P,Q,W`, their finite arrays, all R/E coefficients and the same nonzero
`kappa` are unchanged. The arbitrary-unit statement is also explicitly
confirmed in the frozen independent Newton audit.

For `[3,1]`, apply at the distinct simple root `b`, not the triple root. For
`[4,1,1]`, apply at either declared simple root; the symmetry constraint is
preserved but not needed. For `[5,1]`, apply at its simple root. In each case
all dependence on other roots is inside the local units, so no root separation
or special choice of their values is required beyond the profile's declared
distinctness.

The stronger theorem applies to the complete same-pair R/E identities and
nonzero Jacobian, and its residue obstruction contradicts polynomiality at
the source endpoints. Every `H` membership row remains imposed globally; none
is needed to strengthen the contradiction. In particular this is not a
finite-prefix inference or a transfer from an unrelated field/pair.

## Falsifier, next discriminator, and edge status

A hostile falsifier would be a single unchanged polynomial pair `P,Q` with
`kappa!=0`, the displayed local leading orders and common leading coefficient
relation, and complete finite polynomial `A,B,G` satisfying both exact R and
E identities. Equivalently, a counterexample must locate a specific failed
hypothesis in the adapter above (for example, `G_0` does not have order
`mL+1`, or local units fail to cancel in `lambda`). The frozen theorem and
audit provide no such counterexample.

The exact corollary for handoff is: in the selected `q_chart=1,n=3,beta=s`,
`delta=1` source, any ODE profile with a simple finite `S` root is excluded
for the full same-pair system, including the three profiles named above.
The next same-source discriminator is to pass this corollary to the existing
`[3,1]` and quartic-two-simple synthesis owners and mark these profile cases
excluded before considering any further rows. The remaining source-side gate
is actual chart admission into this selected carrier; this local theorem does
not establish that admission.

Thus the `W16_INTEGRALITY` edge advances by excluding these selected-chart
simple-root profiles under the exact source adapter. The selected-chart
boundary is unchanged: no claim for multiple-only roots, other delta, `q>1`,
other source carriers, universal chart admission, literal-ring integrality
production, or W16/JC2 closure follows.
