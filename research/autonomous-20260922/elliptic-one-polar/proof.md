# One polar end on an elliptic generic fibre

22 September 2026. **AUTHOR-PROOF; independent review required.**
Author: Astra Low, `elliptic_one_polar_low`.
Base: `028f36e592eafa998160ecd98f3747bb053f52ce`.

An independent referee should check the passage from integral singular
genus-one fibres to a differential regular on the entire original plane.
The relative dualizing sheaf supplies this passage without changing the
finite normalization or contracting source curves.

## Statement and carriers

Let `(u,v)` be a polynomial Keller pair on the original plane
`X=Spec C[x,y]`, with `du wedge dv=kappa dx wedge dy`, `kappa!=0`.
Put `K=C(u)` and `L=C(x,y)`. Let `Y` be the integral closure of
`C[u,v]` in `L`, and let `Z` be the normalization of
`A1_U x P1_V` in the same field. Write `f:Z -> A1_U` for the projection.
The finite `V` chart of `Z` is precisely `Y`, and contains the original
`X` as its specified open subset.

**Theorem.** The generic fibre of `u` cannot have genus one and exactly
one end at which its actual polynomial mate `v` has a pole.

The exact consumer is the directional identity
`R_U=mu+2g_U+k_U-2`. Together with the independently reviewed exclusion
of `(g_U,k_U)=(0,2)`, this removes the elliptic branch `(1,1)` at
`R_U=mu+1`. The rational branch `(0,3)` is outside this theorem.

## The exhaustive section and every special fibre

We reuse the reviewed complete-support input: every component of the
complete nonproper set, including images of unramified missing primes,
is finite and nonconstant over the target coordinate `U`. The generic
source fibre is geometrically integral. These assertions apply to every
polynomial target coordinate, with no generic-direction assumption.

The polar-section construction in `../two-polar-source-sections/proof.md`
uses the number two only to determine the degree of the resulting etale
divisor. Here the same construction gives degree one. Explicitly, over a
small base disk `B`, all nonproper `V`-values are bounded. The original
source above `B x {|V|>A}` is consequently the entire finite etale
cover of degree `mu`. With `w=1/V`, every connected component is the
cyclic cover `(u,z) -> (u,w=z^e)` of the punctured product disk.
Its unique finite normal filling is the corresponding restriction of
`Z`. The single generic polar end means there is one such component.
Therefore

    D=(rho^-1(A1_U x {infinity}))_red

is one global section, exhaustive over infinity, and `f` is smooth near
`D`. Its fibre intersection consists of one smooth reduced point. The
cyclic degree is `mu`; higher pole order is allowed throughout.

The integral normal surface `Z` is projective and flat over `C[U]`:
its local rings are torsion-free over that PID. Its generic fibre is the
smooth geometrically integral projective curve of genus one with field
`L/K`. Fix a closed base point `c`. Every irreducible component `T` of
`Z_c` maps onto `{c} x P1_V`, since the normalization map is finite.
Thus every component contains the sole point `D_c`. Smoothness of the
fibre at that point permits only one component through it. There is
therefore exactly one component, and its multiplicity is one because
the fibre is reduced near `D_c`.

Normal surface local rings are Cohen--Macaulay. Their quotients by the
nonzerodivisor `u-c` are one-dimensional Cohen--Macaulay rings, so the
fibre has no embedded points. Its generic reducedness now makes it
reduced everywhere. Hence **every closed fibre is integral**. This
also excludes multiple fibres; no smoothness of the whole normalizer
was assumed. Proper flat cohomology makes the Euler characteristic
constant, equal to zero. Since an integral proper complex curve has
only constant global functions, every fibre has arithmetic genus one.
For the cohomology input use [Stacks 07VK](https://stacks.math.columbia.edu/tag/07VK),
applied to `O_Z`, which is coherent and flat over the Noetherian base.

## Dualizing forms on the singular fibres

We give the local argument to include cuspidal as well as nodal fibres.
Let `C` be any integral projective complex curve of arithmetic genus one,
and let `nu:Ctilde -> C` be its normalization. Its normalization sequence
gives

    genus(Ctilde) + length(nu_*O_Ctilde/O_C) = 1.

Either `C` is a smooth genus-one curve, or its normalization is `P1`
and there is exactly one singular point of delta invariant one. Complete
at that point, and write `A` for its completed local ring and `B` for
the product of its normalized complete branches. Then `dim_C(B/A)=1`.
If there are `r` branches, equality of residue constants gives
`r-1<=1`. For `r=2`, the equal-constant subring of
`C[[s]] x C[[t]]` already has codimension one, so equals `A`; this
is the node `C[[s,t]]/(st)`. For `r=1`, write `B=C[[t]]`.
The ring `A` cannot contain an element of order one, since completeness
would then give `A=B`. Thus `A` is contained in `C+t^2 C[[t]]`;
both have codimension one in `B`, so they agree. This is the cusp
`C[[t^2,t^3]]`, a hypersurface. These completions show that every fibre
is Gorenstein. The smooth generic fibre is Gorenstein as well.

On an integral Gorenstein arithmetic-genus-one curve the dualizing
line bundle `omega_C` is trivial. Indeed curve duality gives
`h0(omega_C)=h1(O_C)=1` and `h1(omega_C)=h0(O_C)=1`.
A nonzero section induces an injection `O_C -> omega_C`, with a
finite-length cokernel. The two sheaves have the same Euler characteristic
zero, so this length is zero. Every nonzero global dualizing section
therefore generates the line bundle at every point, including the node
or cusp. The duality statements used here are
[Stacks 53.4.1--53.4.3](https://stacks.math.columbia.edu/tag/0E31),
on proper Cohen--Macaulay curves; all our fibres satisfy those hypotheses.

## A differential on the unchanged family

Since `f` is proper, flat, finitely presented, with Gorenstein fibres
of pure dimension one, its relative dualizing sheaf
`omega=omega_(Z/A1)` is invertible and commutes with base change by
[Stacks 109.19.3](https://stacks.math.columbia.edu/tag/0E6R).
Its restriction to each closed fibre is the trivial bundle proved above.
In particular both `h0(omega|Z_c)` and `h1(omega|Z_c)` equal one.

Consequently `M=f_*omega` is a line bundle on `A1`, and formation of
`M` commutes with passage to each fibre. Here is a direct base-change
justification: apply the finite projective cohomology complex of
[Stacks 07VK](https://stacks.math.columbia.edu/tag/07VK) to `omega`,
which is flat over the base. Over a local PID this complex splits into
single free modules and two-term complexes given by nonzero powers of
the uniformizer. Any nonunit two-term factor increases the residue-field
cohomology dimensions above the generic dimensions. The constant values
one in degrees zero and one, and zero elsewhere, exclude every such
factor. Thus both cohomology modules are locally free with base change.

The evaluation map `f^*M -> omega` is an isomorphism on each closed
fibre because a nonzero dualizing section generates there. It is an
isomorphism everywhere by Nakayama, or by testing a map of line bundles
at closed points. A line bundle over `Spec C[U]` is free. Choosing a
generator of `M` therefore gives a global nowhere-zero section `eta`
of `omega` on all of `Z`.

The restriction of the relative dualizing sheaf to the smooth locus of
`f` is the relative differential line bundle. This identification is
local for the source: relative dualizing complexes restrict to open
sets ([Stacks 48.28.5](https://stacks.math.columbia.edu/tag/0E2X));
on a smooth relative curve the diagonal is a regular immersion with
conormal `Omega^1_(Z/A1)`, giving the identification by its Koszul
resolution, as in the proof of
[Stacks 48.15.7](https://stacks.math.columbia.edu/tag/0BRT).
The use here is its local diagonal calculation, not an assertion that
the smooth open subset is proper.

The entire original plane `X` lies in this smooth locus: the Keller
condition makes `du` nonzero everywhere. Thus `eta|X` generates
`Omega^1_(X/A1)` at every point. Wedge with `du` yields a regular
nowhere-zero two-form `Omega` on **the whole original plane**. Precisely,
the smooth cotangent sequence identifies
`f^*Omega^1_A1 tensor Omega^1_(X/A1)` with `Omega^2_X`; this defines
`du wedge eta` without choosing a lift of the relative form.
Consequently

    Omega = c dx wedge dy,                  c in C*.

The coefficient is a polynomial with no zero on `A2`, hence a unit
and therefore a nonzero constant.

## The mate has an impossible differential

The Keller equation now implies on `X`

    dv relative to u = (kappa/c) eta.

Pass to the original function field `L` over `K=C(u)`. This identity
holds as rational differentials on the smooth complete generic curve
`Z_K`, since the retained generic source is dense. Its right-hand side
is a nonzero everywhere-regular differential. Its left-hand side cannot
be regular: `v` has its specified pole at `D_K`. At a pole of order
`m>=1` in characteristic zero, writing `v=a t^-m+...` gives
`dv=-m a t^(-m-1)dt+...`, a pole of order `m+1`.
This contradiction proves the theorem. It does not require a bound on
`m`, a degree-three presentation, or a global Weierstrass coordinate.

## Exact calibration and scope

The unit step uses information absent from the nearest nonplane control.
Let `E` be the smooth projective completion of
`b^2=a^3-a`, and let `Z'=A1_u x E`, with `v=a`.
This is finite of degree two over `A1_u x P1_v`; there is one polar
section, of order two. Its finite chart is
`Y'=Spec C[u,a,b]/(b^2-a^3+a)`. Retain the open `X'={b!=0}`.
There `du,da` form an etale coframe, and

    eta=da/(2b),             du wedge dv=2b du wedge eta.

The relative form extends without zeros across `b=0` using
`db/(3a^2-1)` and across the point at infinity. On `X'`, the factor
`2b` is a nonconstant unit. Thus this control has the exhaustive single
polar section, integral genus-one fibres, and the global differential,
while its retained source is not the original plane. Direct differentiation
of the cubic verifies the displayed identities. No bounded computation
or additional test script is needed for this calibration.

The dimension-specific argument is the classification of integral
arithmetic-genus-one **curves** and their dualizing sections. The actual
three-dimensional control has surface fibres for one target coordinate;
none of that curve argument applies. No unrestricted JC2 conclusion,
all-genus one-polar theorem, or historical novelty is claimed.

## Provenance and review boundary

The current PLAN, compact frontier tree, carrier contract, and exact C3
control were read. The directional proof and its scoped review, the
polar-section proof and its scoped review, and the two-polar continuation
with its separate source and conic reviews were read. The latter
continuation is a comparison and consumer input; this proof does not use
its conic presentation.

The Stacks statements and proofs linked above were read on 22 September
2026. The new author obligations are the single-section specialization,
integrality of every fibre, singular genus-one argument, global relative
dualizing trivialization, and its restriction to the entire original plane.
No author self-review or authoritative promotion is made.
