# Luna review: cyclic-braid meridional adapter

20 September 2026. **INDEPENDENT REVIEW; PASS WITH SCOPE.**

Reviewed input: `04-astra-cyclic-braid-adapter.md`, note base
`fa8abc84a748611629e0f8aadf9c33c9b0db0fd0`. This review checks the adapter,
its explicit family, and its fixed-frame noncyclic control. It does not
re-review the retained-meridian filling theorem LF.

## Verdict and hypotheses

The cyclic-braid adapter is valid under these hypotheses:

- `D` is reduced and has a monic equation
  `f(u,v)=v^n+a_1(u)v^(n-1)+...+a_n(u)`; hence there are no vertical
  components and no finite escape of punctures.
- `S` contains every finite discriminant value of the projection to `u`, and
  one regular fiber, base paths, and a single literal `B_n` framing are fixed.
- For every geometric generator, the actual braid satisfies
  `beta_j=beta^(m_j)` in that framing, not merely equality of conjugacy
  classes. If some exponent is nonzero, set `q=gcd(|m_j|:m_j!=0)`.
- The statement concerns the affine complement; no projective line-at-
  infinity relation is added.

Under these assumptions the component-meridian marked group of `D` is the
marked group of the closure of `beta^q`. If every finite braid is trivial,
the model is the `n`-component unlink. The later Keller exclusion remains
conditional on LF and on the actual finite étale complement cover and
retained-meridian filling hypotheses used there.

## Van Kampen and gcd calculation

Let `F_n=<a_1,...,a_n>` be the genuine puncture-meridian group of a regular
vertical fiber, and let `phi` be the Artin automorphism of `beta`. Affine
van Kampen gives

`G = F_n / << phi^(m_j)(g) g^(-1) : j, g in F_n >>.`

There is no extra infinity relation: the base is the affine `u`-line, and
all finite base loops are killed when the exceptional fibers are restored.

If `N` is the displayed normal subgroup, each generator family is stable
under `phi` and `phi^(-1)`, so `phi` descends to `F_n/N`; every
`phi^(m_j)` is then the identity. Bézout gives `phi^q=1` there, proving
`<<phi^q(g)g^(-1)>> subset N`. Conversely, `q|m_j` and telescoping powers
give the reverse inclusion. Thus

`N = << phi^q(g)g^(-1) : g in F_n >>.`

The complement of the closed braid `closure(beta^q)` together with its axis
has presentation `F_n semidirect_phi^q Z`; filling the axis kills its base
generator and gives exactly this quotient. The `a_i` remain strand
meridians. Components on both sides are the permutation orbits of
`<beta^(m_j)> = <beta^q>`, so every irreducible component is represented.

## The sector `v^n=h(u)`

For `h=c product_j (u-a_j)^(b_j)`, `c!=0`, the root configuration is the
pullback of `z -> z^n` over `C*`. In one common framing its local braids are
`delta^(b_j)`, hence the adapter gives the `(n,q)` torus-link group with
`q=gcd(b_j)`. Its component count is

`gcd(n,q)=gcd(n,b_1,...,b_l),`

which agrees with the irreducible-factor or permutation-orbit count. The
constant, zero, and `n=1` cases are separate elementary unlink/line cases.

For `v^3=u^2(u-1)^6`, the parametrization
`u=t^3, v=t^2(t^3-1)^2` is finite and birational, with rational inverse
`t=u(u-1)^2/v`; the braids are `delta^2,delta^6`, so the marked group is
that of the `(3,2)` trefoil.

## Noncyclic fixed-frame control

For

`u=t^3, v=t^4+t^2`,

elimination gives
`v^3-3u^2v-u^4-u^2=0`, with rational inverse
`t=u(v+1)/(u^2+v)`. The discriminant in `v` is
`-27u^4(u^2-1)^2`. The curve has a cusp at `(0,0)` and ordinary nodes at
`(1,-1)` and `(-1,-1)`, and one place at infinity.

The cusp local braid has a 3-cycle permutation. Each node contributes a
conjugate of a signed two-strand full twist, whose pure `P_3` pairwise
winding vector is a signed coordinate vector. Conjugation by the cusp braid
cyclically permutes the three pair coordinates, so this vector is not fixed;
the cusp and node braids cannot commute. Therefore they cannot all be powers
of one common braid in this frame.

## First unsupported universal bridge

The first unsupported implication is:

> Actual polynomial Keller source data force some finite target projection
> whose complete nonproper divisor has cyclic/common-power braid monodromy,
> or otherwise has a meridian-preserving link-complement model.

The adapter is sufficient, not necessary. The control only defeats the
coarse normalization/degree/cusp/node inference in its displayed frame; it
does not exclude another target coordinate frame or a different
meridian-labelled group adapter.

## Nonclaims

This note does not prove a universal cyclic-monodromy theorem, does not
exclude arbitrary nonabelian target complements, and does not yield a JC2
conclusion. No projective infinity relation, trace argument, or source
boundary homology statement is being added to the adapter.
