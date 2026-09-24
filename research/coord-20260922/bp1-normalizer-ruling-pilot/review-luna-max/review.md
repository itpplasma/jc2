# Independent audit: full-normalization source projection

24 September 2026. Fresh proof audit of `docs/full-normalization-ruling.md`.
This review is scoped to the displayed projection and its descent to the
actual finite normalizer. It does not prove Jacobian conjecture degree one.

## Verdict

**PASS-WITH-SCOPE.** No unsupported load-bearing bridge was found in the
stated source-projection argument, assuming the exact actual-map resolution
and normalization contracts recorded below. The finite-fiber graph descent
works over singular points of the normalizer and yields the claimed
scheme-theoretic open preimage. The proof supplies a morphism to `P^1` whose
infinity fiber contains every missing boundary divisor. It does not supply a
regular source coordinate in the normalization ring or an `A^1`-fibration on
the full normalizer.

## Frozen inputs

- Base: `34bcc9b821a7d32c841985598dece3a11e68dde3` (`main` = `origin/main` at
  review start; fetched before the audit).
- Tracked worktree/index patch against that base: SHA-256
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
  (empty). Existing untracked research was left untouched; the review output
  itself is added after this freeze.
- `docs/full-normalization-ruling.md`:
  `21ddae401fbf860874a4654ce8efd43249c154367f7a4ca1c1eed2bd2554f3fc`.
- `docs/plane-boundary-and-fibers.md`:
  `4fc3e88112d05c9cdf11b7e5200691613541f8c5bbb6acf5697a91506565aa7d`.
- `docs/normalization-boundary-budget.md`:
  `c6d4358394230a4d23f9919827508f2a47bb49ba2f956743865994fd8a965b74`.
- Actual-normalization/open-source contract `docs/proof.md`:
  `fcf5feab4357cb00b28821aafbe53afd58478c5a0772f464b361b65b2bcc9534`.
- Target and hostile control: `docs/target.md` SHA-256
  `046d40ba65c8de058c3b7ae94ad42e2cd50832f05aa188f58bbde9930abda8ab`;
  `docs/control-normalization.md` SHA-256
  `6f1d395498899927dd7a4ebea6fa3343e53e38d31cb2f975c287bfaffd6c14e5`.
- Stopped-ruling history was consulted only for the former unfinished
  Section 4 issue: `research/stopped-global-ruling-20260909.md` SHA-256
  `1a181147974ddc2b922ff25f3e6e88c8880f03e589751d88f75619f7820e924a`.

The cited scheme facts were checked against Stacks Project Tags [02LS]
(proper with finite fibers is finite) and [0AB1] (finite birational to an
integral normal target is an isomorphism).

## Reviewed scope and bridge audit

Write `Y=A^2_target`, `X=Spec(A)` for the full integral closure, and
`U=A^2_source` for the original plane. The actual Keller hypotheses give the
needed carrier: `docs/proof.md` proves `A` finite over `C[P,Q]`, `A subset
C[x,y]`, and the induced `U -> X` is an open immersion. The resolution in
`docs/plane-boundary-and-fibers.md` is the resolution of the actual
projectivized polynomial map, by finitely many point blowups over the source
line at infinity. Thus this is not a claim about an abstract birational
compactification.

1. **Finite avoidance and the pencil.** Let `T` be the images in the source
   infinity line of the finitely many exceptional curves of `p`. It is finite,
   and `p` is an isomorphism away from `T`. A dense open of the strict
   transform `H'_s` maps into the target infinity line because at least one
   top-degree form of `(P,Q)` is nonzero. Since that line is closed and `q` is
   a morphism, all of `H'_s` maps into target infinity. Choose the pencil base
   point `b_0` outside `T`; then its unique preimage is on `H'_s`, outside
   `W°=q^-1(Y)`. Hence `[p*ell:p*Z]` has no base point on `W°`. The same choice
   makes `ell` nonzero on `T`, so this morphism equals infinity on every point
   of `W° minus U`. Avoiding also the finitely many common zeros of the
   nonzero leading forms is a compatible open condition. This proves the
   needed generic-source-direction assertion.

2. **The map `rho` and `rho^-1(U)=U`.** Each element of `A` is integral over
   the target coordinate ring, so pulls back to a regular function on smooth
   `W°`; this defines `rho:W° -> X`. The graph over `Y`, followed by the base
   change of the proper map `W° -> Y`, proves `rho` proper. Its function field
   is the same `C(x,y)`, so it is birational and surjective. On
   `rho^-1(U)`, compare `p` with the source-plane morphism induced by
   `rho -> U`; they agree on dense original `U`, hence everywhere because
   `P^2_source` is separated and `W°` is integral. A point of `W° minus U`
   has `p`-image on source infinity, so cannot map into `U`. Conversely the
   original `U` maps to its canonical open image. This establishes the
   equality, not just containment. It also shows that every fiber over an
   `X`-point outside `U` lies entirely in the boundary, with `h=∞` there.

3. **Graph-image descent, including singular points.** The map
   `(rho,h):W° -> X x P^1` is proper: its graph over `W°` is closed because
   `P^1` is separated, and projection from `W° x P^1` is a base change of
   `rho`. Its reduced closed image `Gamma` is integral. Every `rho`-fiber over
   `U` is the one original point; every fiber over `X minus U`, whether or not
   that point of `X` is singular, is sent to the single point `(x,∞)`. Thus
   `g:Gamma -> X` has finite set-theoretic fibers. Since it is proper and of
   finite type, Tag 02LS makes it finite. Over `U`, `Gamma` is the graph of
   `t`, so `g` is birational. The full normalizer `X` is normal, including at
   its singular points; Tag 0AB1 therefore makes `g` an isomorphism. No
   smoothness of `X` or reducedness of the `rho`-fibers is required.

4. **Scheme-theoretic preimage and divisor.** Under this isomorphism the
   second projection gives `tau`. Its set-theoretic inverse image of `A^1`
   is exactly `U`: points of `U` have finite `t`, and every point outside `U`
   has only preimages on which `h=∞`. Both are open subschemes of `X`, so
   equality of their underlying open sets gives `tau^-1(A^1)=U` as open
   subschemes. The pullback of the Cartier point `[∞]` is Cartier because
   `tau` is nonconstant on integral `X`. Its support is exactly the pure
   curve boundary `E=X minus U`; normality gives a positive DVR order
   `m_j=-v_{E_j}(t)` at each component and no other prime divisor. Thus the
   displayed equality is the actual Weil divisor of the Cartier fiber,
   with no assertion that it is reduced or connected.

The proof is applicable to the original Keller pair: it uses the full
integral closure and its actual source open, and explicitly allows `rho` to
contract exceptional curves rather than silently discarding them. Singular
points of `X` are covered by the fiberwise constant-value argument and the
normal-target finite-birational criterion. The deeper numerical sheet-budget
identities in `normalization-boundary-budget.md` are not needed for this
ruling; only the actual resolved model and the pure-curve boundary contract
are relevant.

## Scope boundary, two-dimensional step, and control

When `E` is nonempty, every `m_j>0` says that the source coordinate `t` has a
pole on the full normalizer. Thus `t` is regular on `U` but is not an element
of `A`; the result is a `P^1`-valued projection with an infinity fiber. It
does not establish an `A^1`-fibration on `X` with `t in A` (the stronger
premise associated with Fable's Case V), nor does it produce a second
polynomial coordinate, finite-etale triviality, or any of the four inverse
identities.

The plane-specific step is that the exceptional images lie in the source
infinity `P^1` and form a finite set, while a linear pencil has one base
point there. In dimension three the source infinity is `P^2`, the analogous
linear pencil has a line of base points, and exceptional centers may have
curve images there, so the same finite-point avoidance argument is
unavailable. The repository's exact 3D control remains noninvertible despite
its smooth finite-free full normalization (and even has one source coordinate
in that normalization). This ruling supplies no degree-one conclusion for
that control and makes no dimension-free claim.

## Required output fields

- **FIRST BAD BRIDGE:** none in the reviewed scope.
- **REPLACEMENT ARGUMENT:** none needed.
- **CONDITIONAL SUFFIX THAT SURVIVES:** the full stated `P^1` projection,
  scheme-theoretic `tau^-1(A^1)=U`, and positive pole-order boundary divisor.
- **UNNECESSARY DEPENDENCIES:** the numerical budget formulas and its
  residue-degree/point-correction identities are not used by this proof.
- **NON-CLAIMS:** no `t in A` when the boundary is nonempty; no `A^1`
  fibration on `X`; no regularity of special fibers; no second source
  coordinate; no exclusion of the finite map; no JC2 resolution.
- **REOPENING CONDITION:** a concrete defect in the actual-map resolution,
  the established source-open contract, the finite-fiber graph descent, or
  normality of the full normalization. A different desired conclusion such
  as `t in A` requires a new argument, since it conflicts with the recorded
  positive boundary pole orders whenever `E` is nonempty.

[02LS]: https://stacks.math.columbia.edu/tag/02LS
[0AB1]: https://stacks.math.columbia.edu/tag/0AB1
