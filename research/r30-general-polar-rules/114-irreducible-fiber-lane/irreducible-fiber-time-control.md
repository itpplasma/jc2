# Lane D: a target-sheared irreducible-fibre Keller control

19 September 2026. **AUTHOR-PROOF / SCOPED CONTROL.** The checkout inspected
was `main@a3cedb1fd19604483cafe0a86c1e712e7ca4f5d1`. This note is deliberately
outside the RNS support, degree, and approximate-root normalization. It does
not edit the live plan or promote a graph node.

## Frontier packet

**CLAIM.** Produce one actual polynomial Keller pair whose finite fibres of
the selected first coordinate are all smooth and irreducible, and compute its
generic time form and complete normalized boundary. Use the computation to
test the tempting implication that irreducible finite fibres remove the time
boundary.

**SOURCE.** Start with the actual composed automorphism

```text
u = x + y^2,
P_0 = u^2 + y,
Q_0 = -u,
```

and apply the explicit target shear `(U,V) -> (U+h(V),V)`, with an arbitrary
`h in C[T]`. Thus

```text
psi_h(T) = T^2 + h(-T),
P_h = P_0 + h(Q_0) = y + psi_h(u),
Q_h = Q_0 = -u.
```

**INPUTS.** Only the determinant-one source shear `(x,y) -> (u,y)`, the
displayed polynomial identities, and the smooth normalization of the graph
fibres below are used. No RNS support, face, passport, approximate root,
degree-minimality, or RNS-to-chart bridge is used.

**FIRST OPEN IMPLICATION.** For an arbitrary Keller pair after a Kaliman-style
target transformation, prove that `P-c` irreducible for every `c` forces a
one-place normalization and identifies the restriction of the actual mate
with a degree-one coordinate. The calculation below proves this only for the
explicit automorphism family; irreducibility by itself is not used as that
missing bridge.

**CONTROLS.** The local target-automorphism warning is
`research/r20-kaliman-transfer/00-compatibility.md` and
`01-transfer-routes.md`: Kaliman's target shear changes RNS data, and the
hostile actual automorphism there shows that irreducible fibres do not control
an unrelated approximate-root ladder. `KAL93-T1` and `HEIT93-CORR` in
`docs/literature-statements.yaml` are recorded literature interfaces, not
inputs to this note. The elliptic one-place curve in
`research/exact-curve-sources-20260909.md` is a geometric control, not a
Keller pair: one-place/constant-units data alone does not determine genus or
exactness.

**CHECK.** The identities are proved symbolically below. A separate checker is
not added: there is no new finite identity beyond the explicit chain-rule and
normalization calculations, and the existing supplied-pair certificate already
contains the unsheared composed control.

## 1. The transformed pair is an actual polynomial automorphism

In `(u,y)` coordinates, the Jacobian is

```text
J_(u,y)(y + psi_h(u), -u) = psi_h'(u)*0 - 1*(-1) = 1.
```

The source shear has `J_(x,y)(u,y)=1`, so `J_(x,y)(P_h,Q_h)=1`. The inverse
is polynomial in target coordinates `(U,V)`:

```text
u = -V,
y = U - psi_h(-V),
x = -V - (U - psi_h(-V))^2.                         (1)
```

Consequently this is a genuine Keller pair and not a rational or truncated
shadow. The target shear can have arbitrary degree `deg(h)`; no RNS rectangle
is preserved or asserted.

## 2. Every finite fibre is a smooth irreducible graph

For `c in C`, use the determinant-one source coordinates `(u,y)`. The fibre
`P_h=c` has equation

```text
y = c - psi_h(u).
```

Therefore

```text
C[x,y]/(P_h-c) ~= C[u],                              (2)
```

and every finite fibre is smooth, geometrically irreducible, and reduced.
Its explicit normalization (indeed, closed graph parametrization) is

```text
nu_c(t) = ( t - (c - psi_h(t))^2,  c - psi_h(t) ).    (3)
```

The inverse parameter on the image is the polynomial `t=x+y^2`; hence no
normalization or irreducibility assertion is imported from an RNS chart.

This gives a useful exact countercontrol to the stronger sentence

> all finite fibres irreducible, therefore the compactified generic time form
> has no boundary pole.

That sentence is false even for this actual Keller family: irreducibility is
an affine statement, while the calculation in the next section has a pole at
the unique point at infinity.

## 3. Generic time and the complete boundary

Let `p` be transcendental, `K=C(p)`, and take the generic fibre of `P_h`.
Equation (2) gives its function field directly:

```text
L = K(t),       u=t,       y=p-psi_h(t),       Q_h=-t.  (4)
```

For `delta=J(P_h,-)`, one has `delta(Q_h)=1`. The canonical relative time
form is therefore

```text
eta_(P_h) = dQ_h = -dt in Omega^1_(L/K).              (5)
```

The smooth projective model is `Cbar=P^1_K`, with affine boundary consisting
of exactly one point `infinity`. With `z=1/t`,

```text
eta_(P_h) = z^(-2) dz,
ord_infinity(eta_(P_h)) = -2,
E = max(-ord(eta_(P_h))-1,0)[infinity] = [infinity].  (6)
```

Thus the time pole divisor has degree

```text
nu(P_h) = deg(E) = 1.                                  (7)
```

The primitive `Q_h=-t` has a simple pole at infinity, so (7) also agrees with
`[L:K(Q_h)]=1`. There are no finite-valued boundary ends at all. Hence the
strict plane budget from `R30_TIME_DEGREE_MISSING_SHEET_BUDGET` specializes to

```text
sum_(finite ends over a) e_beta <= nu(P_h)-1 = 0,       (8)
```

which is attained vacuously: the only end is the pole end at infinity. The
Riemann--Hurwitz identity likewise reads `0 = 1 + 2*0 + 1 - 2`.

The calculation also fixes the full rational-time ambiguity in this example.
Since `L=K(t)` and `delta(t)=-1`,

```text
delta(R)=1  iff  R=-t+a(p),  a(p) in K.                (9)
```

Every rational time has the same one-point pole divisor; adding a function of
`P_h` cannot create or remove a generic-fibre boundary end. In particular the
actual polynomial mate is recovered at the degree-one consumer (1), rather
than inferred from irreducibility.

## 4. What this does and does not establish

The scoped result is:

```text
For every h in C[T], the target-sheared actual Keller pair
  (P_h,Q_h)=(y+(x+y^2)^2+h(-(x+y^2)),-(x+y^2))
has all finite P_h-fibres smooth and irreducible, generic time eta=-dt,
one normalized boundary point, nu=1, no finite ends, and a polynomial inverse.
```

It supplies a transformed/irreducible-fibre normalization without any RNS
support. It also records the exact boundary control that irreducibility does
**not** remove: the canonical time has a double differential pole at infinity,
even though the finite fibres are graphs.

The first unsupported general implication is not an algebraic identity in
(1)--(9). It is the attempted promotion

```text
all affine fibres P-c irreducible + J(P,Q)!=0
    ==> the normalized generic fibre is P^1 with Q of degree one. (10)
```

For the displayed family, (10) follows from the explicit inverse and graph
coordinate. For an arbitrary transformed Keller pair, fibre irreducibility
alone supplies neither the genus, the number of points at infinity, the pole
divisor of `eta_P`, nor the degree of `Q` on the normalized generic fibre.
The R30 time-degree theorem consequently remains a consumer under its
geometric hypotheses, not a source-to-normalization theorem. Kaliman's
irreducible-fibre reduction cannot fill (10) while retaining the RNS data:
the local transfer audit gives an explicit degree/support incompatibility.

No JC2 conclusion, noninvertible Keller pair, universal irreducible-fibre
theorem, or RNS source bridge is claimed here.

## 5. Sparse handoff

**MODE / RESULT:** DISCOVER / scoped positive control plus exact boundary
countercontrol.

**CLAIM AND SCOPE:** (1)--(9) for the target-sheared family above.

**EVIDENCE:** direct determinant-one coordinate calculation, explicit inverse,
graph coordinate rings, normalized parametrization, and valuation calculation.

**FIRST GAP:** implication (10), namely the arbitrary-source bridge from
irreducible finite fibres to the actual normalized generic-time data.

**SURVIVING CONDITIONAL SUFFIX:** once a source supplies a one-place `P^1`
normalization with `Q` degree one, the R30 degree-one inverse consumer applies;
this note supplies that suffix only for the displayed automorphisms.

**NON-CLAIMS:** no RNS compatibility, no universal time/boundary restriction,
no published theorem imported as a proof, and no checker PASS beyond the
existing supplied-pair certificate.

**NEXT DISTINCT ACTION:** an arbitrary transformed Keller source would need an
independent proof of (10), or an exact source-level counterexample to one of
its four pieces (genus, infinity-point count, time pole divisor, or `Q`
degree), before the irreducible-fibre lane can feed the R30 budget.
