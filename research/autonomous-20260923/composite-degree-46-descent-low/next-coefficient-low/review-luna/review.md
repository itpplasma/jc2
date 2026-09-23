# Independent Luna review: corrected uniform odd-s first coefficient

**Verdict: PASS.** For every positive odd integer `s`, the frozen argument
proves `alpha | p7` for every original-plane Keller pair in
`C[f,u]` with `J_(f,u)(P,Q)=k in C*`, `deg_u(P,Q)=(8,4s)`, and
`lc_u(P)=alpha^2` for nonconstant `alpha in C[f]`. Consequently the
`u^3` coefficient of the quartic approximate root is polynomial.

**First bad bridge: none in the corrected proof.** The former inference from
Puiseux-regular Faber coefficients to a regular transformed Jacobian was
invalid because differentiating a ramified coefficient can create a pole.
The corrected `mu<=0` argument avoids that inference and proves the desired
valuation bound directly from the original section. The `mu>0` weighted
argument remains valid with the ramified derivative accounted for.

## Frozen inputs

- Base: `53cf1978c801f8b4d43b9276d4b0f0bab1cd9a12` (matches checkout HEAD).
- Proof SHA-256: `f8985e87090178d8818e40c8c0cd38c7468d7d913502bba217e5dccbf8bad4ce`.
- Patch SHA-256: `5b7013fbe14711197adcb1ccdc260a62df4fe5c2dc195bac7af3e49e8fd3206e`.
- Inputs read: frozen corrected proof, the earlier `s=9` proof and its Luna
  review, the uniform odd-s addendum and its Luna review, reviewed `C_cop`
  proof/review and Theorem T scope, `PLAN.md`, `docs/results-registry.md`, and
  `docs/control-normalization.md`.

## Reconstruction

The top Jacobian coefficient gives `lc_u(Q)=c alpha^s`; rescale `Q` to make
`c=1`. In the finite algebraic coefficient field adjoining `a` with
`a^4=alpha`, set `v=au+b`, `b=p7/(8a^7)`. Then `P` is monic depressed of
degree eight in `v`, `Q` has degree `4s` and leading coefficient one, and
`J_(f,v)(P,Q)=k/a`. This is a field calculation; the section later used is
still `u=0`, where `v=b`.

The fixed-`P` Faber expansion is sound: on `P(v)=tau^8`, differentiating at
fixed `tau` gives `D Q=-(k/a)/P_v`, of strictly negative `tau`-degree
starting at `-7`. Hence each nonnegative Laurent coefficient is constant;
the constant field of the finite algebraic extension of `C(f)` is `C`.
Subtracting its Faber polynomial leaves a polynomial in `v` with only
negative degree at infinity, so the remainder vanishes. This use of the
derivation is global in the algebraic function field and does not assert
that a derivative preserves a local ramified valuation ring.

At a root of `alpha`, put `x=f-r`, `eta=ord(a)>0`, and
`mu=max_i(-ord(p_i)/i)`. If `mu<=0`, every `p_i` is regular. Were `b` to have
a pole, `b^8` would have strictly smaller valuation than every
`p_i b^(8-i)` in the polynomial section
`P(f,0)=b^8+sum p_i b^(8-i)`, impossible. Thus `ord(b)>=0` and
`ord(p7)=7eta+ord(b)>=7eta>=4eta=ord(alpha)`. This also covers all
`p_i=0` and avoids any differentiation in this local case.

For `mu>0`, the leading forms under `W=x^mu v` are
`x^(-8mu)g(W)` and `x^(-4s mu)psi(W)`. The face `g` is monic depressed and
not `W^8`; `psi` is monic of degree `4s`. Faber weighted homogeneity gives
strictly lower pole weight to every index below `4s`. In differentiating
these local Puiseux expansions, `ord(Dh)>=ord(h)-1`; thus every strictly
higher-weight remainder remains higher after the common one-order derivative
loss. The leading Jacobian bracket is therefore
`4s g'psi-8g psi'` (up to the nonzero factor `mu`) at its stated weight.

If this bracket is nonzero, equality with `k/a` forces it to be a nonzero
constant. Then every root of `g` is simple and is not a root of `psi`.
Polynomiality of `P(f,0)` first gives `ord(b)>=-mu` and makes its scaled
leading value `b0` a root of `g`; polynomiality of `Q(f,0)` and the strict
weight drop of lower Faber indices force `psi(b0)=0`, a contradiction.
Therefore the bracket vanishes, and integration yields
`psi^8=c g^(4s)`. For odd `s`, root multiplicities in `g` are even, so
`g=h^2`, `psi=h^s`, with `h` a monic depressed quartic. If `b0` has
multiplicity `ell` in `h`, then `1<=ell<=3`: multiplicity four would force
`h=W^4` and `g=W^8`, contrary to `mu>0`.

The coefficient of `u^(2ell)` in the original `P` has nonzero leading
term of valuation `2ell*eta-(8-2ell)*mu`: it is the first nonzero
`2ell`-th face derivative at `b0`; lower-weight terms have strictly higher
valuation since `ord(b)>=-mu`. Its polynomiality implies
`mu<=ell*eta/(4-ell)<=3eta`. Therefore
`ord(p7)=7eta+ord(b)>=7eta-mu>=4eta=ord(alpha)`. The inequality holds at
each root of `alpha`, which is exactly divisibility in `C[f]`.

## Earlier results and controls

The earlier `s=9` proof and the odd-s addendum both used the false
`mu<=0 => J_(f,v) regular` bridge. Their reviews repeated that bridge, so
those review passages do not independently certify it. The corrected
section argument repairs the proof for `mu<=0`; the positive-`mu` suffix
and the stated `s=9` and odd-s conclusions are recovered. The old packets
and reviews remain unchanged, and the correction is the operative reviewed
argument for this divisibility claim.

This does not reopen `C_cop`: there `a` is a polynomial (`A=a^d` after the
coprime reduction), and the depressed coefficients lie in `C[f,1/a]`;
when they are regular at a root of `a`, their derivatives and `a'` are
regular as well. Thus the specific fractional-ramification defect is absent.
Theorem T consumes `C_cop` and the separate chart hypotheses/literature
inputs, and its conditional exact-chart numerical conclusion is unchanged;
the newer common `(18,27)` chart floor and its scope are also unaffected.

The hostile family `P_e` is correctly P-only: its `p7=8 alpha`, while its
next approximate-root coefficient has a pole, and the stated divisor
derivatives have no common zero. It supplies no mate and hence does not
contradict the joint Keller statement. The tame pair `H=u^4+f`,
`P=H^2+u`, `Q=H` has constant `alpha` and explicit inverse, so it is a
consistent calibration. The three-dimensional normalization control has
no carrier in `C[f,u]`, no one-variable fixed-`P` Faber expansion, and no
retained polynomial section of the required kind; no inversion inference
is made for it.

## Scope and non-claims

The result is a necessary condition for the exact original-plane class in
the statement, for all positive odd `s`, without a chart or total-degree
bound. It does not prove
`alpha | 4p6-(p7/alpha)^2`, polynomiality of the whole approximate root,
integrality over `C[P,Q]`, a source exclusion, or an inverse. Even `s` is
not covered. It yields no JC2 conclusion.
