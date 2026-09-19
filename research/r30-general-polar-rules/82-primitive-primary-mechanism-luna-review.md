# Luna Max review — canonical primitive primary mechanism

19 September 2026. **PASS WITH SCOPE.** This is an independent audit of the
canonical proof candidate and checker at the current merged main. It does not
edit `PLAN.md`, `docs/proof-graph.yaml`, or any authoritative status.

## Frozen packet

The current reviewed main is

```text
6ace4da3d9b47b532adf9c424e345157005c5a91
```

The candidate's internal header mentions an earlier inspected base; this
review freezes the actual bytes present at `6ace4da3`:

```text
52018048180c2276aad4da2feeca56e9e1e8f801ac94edbab7eda51c8d62c4c0  primitive-primary-mechanism-author-proof-20260919.md
f9d9e1131c22f198b411d914096041b058b13649512a419def69650305a5ce04  check_primitive_primary_mechanism.py
```

## Replay

The full exact checker was rerun:

```text
python3 research/r30-general-polar-rules/check_primitive_primary_mechanism.py --suite all
PASS primitive-primary mechanism exact controls
```

Its exact outputs include primitive orders `27, 71, 64, 13, 51, 47, 20,
115`, the nonprimitive one-chart order `32` versus `34`, the two
all-component controls at `34` and `69`, and the mate-matrix control. These
are finite controls only; the review below audits the symbolic mechanism.

## Section 2: complete jet-kernel audit

For a weight group `d=b*i-a*j`, primitivity makes its support progression
exactly `(i,j)=(i0+a*q,j0+b*q)`. Substitution of a raw monomial into the
literal jet is

```text
x^i y^j -> t^d Y^(j0) (Y^b)^q,
Y=1+t^(a*k)w.
```

Thus a whole weight group is `t^d Y^(j0) R_d(Y^b)`. The row `(e,h)` has
`e=d+a*k*h`, so distinct weights cannot cancel the same `(e,h)` coefficient.
Multiplication by the unit `Y^j0` and the simple local coordinate `Z=Y^b`
preserve vanishing order at `Y=1`. Therefore the exact condition is
`(Z-1)^s_d | R_d(Z)`, with
`s_d=max(0,floor((b-d)/(a*k))+1)`, and the displayed basis and dimension count
follow. The checker independently compares that basis with the full binomial
jet matrix, including the nonprimitive test; no finite hand-selected set of
`w` powers is substituted for (K).

For a nonzero group, `d+(a*k)s_d>b`, and `s_d<=r` because the x-width is
`ar`. Hence `d>-(a*k)r`, so no Delta term lies on or below the seed edge. The
corner group is consequently zero and the P corner coefficient remains one.
This implication is from the complete kernel, not from rectangle support alone.

## Sections 3–4: all-root and ramification audit

With `sigma=t^a, X=t^(a+b)U`, the homogenized polynomial has the exact form
`Phi=t^((a+b)M)A`. Direct chain-rule differentiation gives

```text
F=t^((a+b)(M-1)) A_U,
G=t^((a+b)M) g,
g=kr*A-(t/a)A_t+(b/a)U*A_U.
```

At `t=0`, the three cluster types are exactly

```text
U=0 (a-1 roots),        U^a=1 (a roots, r-1 roots each).
```

The leading coefficient of `f=A_U` is the unit `M+O(t)`, so there is no
root at `U=infinity` and the total degree is `M-1`. At the zero cluster,
`g(0,0)=kr*(-1)^r` is a unit.

For a root-of-unity cluster, the exact coordinate
`U=zeta*(1+t^(a*k)v)^(1/a)` gives `U^a-1=t^(a*k)v`. Every kernel basis term
contributes to `B` only in order at least `t^(b+1)`, so

```text
B=v^r+lambda*zeta*t^b+t^(b+1)R(t,v).
```

At fixed `t`, `f` is a unit times `B_v`. Weierstrass preparation at
`(t,v)=(0,0)` gives a distinguished factor of degree `r-1`; its roots all
reduce to `v=0` and retain multiplicity. Since the global `f` cluster has
degree exactly `r-1`, this local factor exhausts the cluster, including
ramified and colliding roots. This is the needed all-root step; a single
chosen branch is not being substituted for the resultant product.

On `f=0`, direct differentiation at fixed `U` gives

```text
g=-(t^(E+1)/a) B_t.
```

The terms involving `B_v` cancel on the polar. Since
`B_t=lambda*zeta*b*t^(b-1)+t^b S`, every exhausted branch contributes
`-(b/a)lambda*zeta*t^(E+b)` with nonzero coefficient. The coefficient remains
valid when roots collide because it is evaluated as a norm/product with
multiplicity, not by division by a discriminant.

## Section 5: norm and cover scaling

The product formula uses `deg(f)=M-1`, `deg(g)=M`, and leading coefficient
`lc(f)=M+O(t)`. The zero cluster contributes the unit
`(kr*(-1)^r)^(a-1)`. Multiplying the `a` root-of-unity clusters gives the
factor `(-(b/a)lambda*zeta)^(r-1)` for each `zeta^a=1`; using
`product(zeta)=(-1)^(a+1)` yields the sign `(-1)^(M-1)` and exactly the
displayed `C0`.

The resultant scaling is also oriented correctly:

```text
Res_X(F,G)(t^a)=t^((a+b)M(M-1))*Res_U(f,g).
```

The row factors contribute twice that exponent, while the change
`X=t^(a+b)U` contributes `(a+b)M(M-1)` and is subtracted when passing back to
the X-resultant. Dividing the resulting t-order by `a` gives
`I=M(D-k-1)-b`. Since the original resultant is a polynomial in `sigma`, the
cover valuation is a multiple of `a`, so the displayed `O(sigma^(I+1))`
remainder is legitimate. The nonzero leading coefficient gives finite local
intersection and rules out a common polar component on this canonical slice.

## Section 6: nonprimitive all-component repair

For `g=gcd(a,b)>1`, the one-chart kernel imposes divisibility only at
`Z0=1` and leaves the other `g-1` components. The exact witness in the
candidate has order `32`, not the old `34`, and the checker resolves its three
clusters as orders `0,10,6`; this is consistent with the missing orbit rather
than a degree-drop artifact.

Imposing `(Z0^g-1)^s_d` in every weight group gives vanishing order `s_d` at
all components. The progression now has step `(a/g,b/g)`, so the factor has
degree `g*s_d` and the basis range becomes `q<=ell_d-g*s_d`. On a nonzero group
this implies `s_d<=r`, preserves the seed edge, and supplies the same local
`B` expansion at every `U^a=1` root. Thus the primitive proof's all-root/norm
argument legitimately extends under this stronger all-component hypothesis.
It does not repair the old one-chart claim.

## Verdict and open bridge

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: complete primitive jet-kernel equivalence; leading-face
  preservation; all Hensel/Weierstrass clusters and multiplicities; the
  moving transverse coordinate; norm coefficient; cover/resultant scaling;
  and the stated nonprimitive all-component repair.
FIRST BAD BRIDGE: none inside the canonical theorem under (K), lambda!=0,
  primitive gcd(a,b)=1, and the displayed support hypotheses.
CONDITIONAL SUFFIX: Theorem P is a valid canonical-slice primary-order
  mechanism, and the all-component extension is valid under its explicit
  stronger jet hypothesis.
OPEN NEXT BRIDGE: an arbitrary RNS/Keller source has not been shown to lie in
  (K), nor has a translated/nonconstant-prefix source been identified with
  this canonical slice. The one-chart nonprimitive claim remains refuted.
NON-CLAIMS: no source adapter, no arbitrary translated-prefix theorem, no
  mate construction, no submersion/global properness result, and no JC2
  conclusion.
```

No mathematical repair was required. The proof's explicit separation of the
canonical kernel from the source/Keller bridge is essential and is preserved.
