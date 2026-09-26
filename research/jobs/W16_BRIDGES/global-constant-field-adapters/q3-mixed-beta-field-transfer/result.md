# q=3 mixed-beta field transfer: corrected chart audit

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Lead re-audit of the
actual q=3 chart gives a conditional source-chart exclusion for the entire
`t!=0` stratum. The q=3 field-transfer route remains unresolved on `t=0`.
The earlier independent review must not be applied to the mixed chart as
written: it substitutes a different beta support.

## Frozen inputs and correction trail

The exact input files at base `4d967f008699ed1548b17e5db8da5bc41682c136`
are recorded in `freeze.json`. The pivot is
`research/jobs/W16_REFILL/boundary-prime-count/leading-form-bounds-at-r1/astra-xhigh-20260926T013522Z/pivot-beta/pivot.md`
(SHA-256 `16cd7c80c651cc65f07177588bc84a27a7a6ecb40bf586e266323eb67ee2bef3`);
the cited review is
`research/jobs/W16_REFILL/boundary-prime-count/leading-form-bounds-at-r1/review-independent-luna-20260926/review.md`
(SHA-256 `dc533336643cd74161cfe5ecb096c3ed880bbd6e8f1c6724738b5513b11fc335`);
the continuation that imports its verdict is
`research/jobs/W16_REFILL/boundary-prime-count/leading-form-bounds-at-r1/continuation-codex-luna-20260926/result.md`
(SHA-256 `4e0a5f2fbfc01a833fa4de845889a2ff01c7af622073d72e408a3d0834518851`).
Those prior files are unchanged.

Correction trail: an initial lead message transcribed the `u` coefficient
as `+6tb^2`. That coefficient cancels exactly; the claim is withdrawn. The
recomputed expansion below has no `u` term. This correction was made before
committing the capsule result, and its exact inputs and result digest are
frozen for subsequent independent review.

## Actual chart and intersection proof for `t!=0`

Use one source `S=C[x,y]`, the unchanged pair `P,Q in S`, and the actual
chart map for `beta(w)=a w^2+b w^3+t w^5`:

```text
x=u^(-3),  y=u^4*c-a*u^2-b*u-t/u,
S -> C(u,c),  K_source=C(x,y) subset K_cover=C(u,c),
u^3=1/x,  [K_cover:K_source]=3.
```

Keep `u` in the cover field; it is not a source coordinate. Let
`H=y^3+t^3*x-3*t*b*y+3*t^2*a`. Direct substitution gives the exact finite
polynomial

```text
H = 3*t*(t*c-a*b)*u^2
  + (-3*a^2*t-b^3)*u^3
  + (-3*a*b^2+3*b*t*c)*u^4
  + (-3*a^2*b+6*a*c*t)*u^5
  + (-a^3+3*b^2*c)*u^6
  + (6*a*b*c-3*c^2*t)*u^7
  + 3*a^2*c*u^8 - 3*b*c^2*u^9 - 3*a*c^2*u^10 + c^3*u^12.
```

There are no negative powers, constant term, `u` term, or `u^11` term.
For `t!=0`, the leading coefficient `3*t^2*(c-a*b/t)` is a nonconstant
linear polynomial in the independent residue coordinate `c`, so the Gauss
valuation at `u=0` is exactly 2. Also `y=-t*u^(-1)+O(u)`, with valuation
`-1`.

Because `t!=0`, `(y,H)` is a polynomial coordinate system on the source:
`H=t^3*x+y^3-3tby+3t^2a`, and `J_(x,y)(y,H)=-t^3`. Every source
polynomial has a unique expression `F=sum f_(i,j)y^i H^j` with scalar
coefficients. Its monomial `y^iH^j` has Gauss valuation `-i+2j`; at a
fixed minimum valuation, distinct `j` give distinct powers of
`c-ab/t`, which are linearly independent over `C`. Thus no leading
cancellation is possible, and

```text
F in C[u,c]  iff  i<=2*j for each supported monomial y^i H^j.
I = C[x,y] intersect C[u,c] = C[H,yH,y^2H].
```

This reconstructs the pivot's semigroup proof on the corrected chart,
including the exceptional value `c=ab/t`: the argument uses Gauss valuation
over `C(c)`, not specialization at that value. Every nonconstant element of
`I` is divisible by `H` in `S`; hence both actual outputs restrict to
constants on the source line `H=0`. Their source Jacobian vanishes there,
contradicting `J(P,Q)=kappa in C*`. Therefore no same-source constant-
nonzero-J pair lies in this intersection for any `b` or allowed `a` when
`t!=0`. This is conditional on an actual admitted chart with exactly this
source map and lawful beta normalization; it is not a selector theorem.

The prior review's first invalid bridge is now exact: it expands
`y=-t*u^(-1)-a*u^2-b*u^3+c*u^4`, while the pivot and actual `{2,3,5}`
chart have `-b*u`. The review consequently finds a spurious `u^(-1)` pole
for `b!=0`; that pole and its `K=H+3tby` countercontrol belong to the other
chart and do not refute the corrected proof. On the shared subcase `b=0`,
both charts coincide and the prior contraction conclusion is consistent.

## Actual Euler field and residual strata

For unchanged pullbacks `A=P o lambda`, `B=Q o lambda`, the chart
Jacobian is `J_(u,c)(x,y)=-3`; set `j=J_(u,c)(A,B)=-3*kappa`. The full
polynomial derivation is

```text
Dhat=(h*A*B_c-k*B*A_c) partial_u
    +(k*B*A_u-h*A*B_u) partial_c,
Dhat(A)=h*j*A, Dhat(B)=k*j*B,
div(Dhat)=(h+k)*j, Dhat(A^k/B^h)=0.
```

Thus `Dhat/j` is the faithful lift of the actual source Euler derivation
to the degree-three cover. In the residual `t=0,b!=0` and
`t=b=0,a!=0` strata, the existing exact intersection rings are respectively
`C[y,H,B]` and the eight-generator ring in the frozen pivot; neither ring
alone supplies a Fermat-Hamiltonian adapter or a stable curve field
`K(T)` with `D(T)=1`. No actual dual differential, complete pole list, or
`d L(D_omega)` certificate is claimed for these residual cases.

The first source-global implication still missing is a theorem selecting
an actual prime and legal frame in an excluded stratum, or another
source-complete contradiction. This result does not handle `t=0` and does
not establish W16 or JC2. Next same-source falsifier: on the actual `t=0`
arrays, derive a stable-curve equation or a later exact Jacobian/membership
relation that excludes or realizes a nonzero-`kappa` pair, retaining every
lower row and both endpoints.
