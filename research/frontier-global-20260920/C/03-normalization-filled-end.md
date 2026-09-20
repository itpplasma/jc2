# Canonical retained filling from the finite normalization

20 September 2026. **AUTHOR-PROOF; INDEPENDENT-PASS-WITH-SCOPE after the
explicit repairs recorded in the Luna review.**
Source: `7f598e8d3ca69d10a24fbe03cb6e08c53f37c938`.
Author: this Codex session, without delegation.
Novelty: classical normalization, resolution, and surface topology applied to
the missing C6 source adapter; no literature-priority claim.

The previous filled-end condition left its finite and infinity attachments
unspecified. This note supplies a canonical construction from the actual
algebraic target, its finite complement cover, and all retained divisor labels.
For a plane Keller source its output is a source-end sphere. The construction
does not certify an independently chosen Dehn filling with the same passports.

## 1. Statement and input

Let `D` be a reduced algebraic curve in the target `A2`, let `V=A2\D`, and let
`rho:pi_1(V)->S_mu` be transitive. Algebraize its finite cover by the Riemann
existence theorem and denote the resulting function field by `L`. Put

    Y = normalization of A2 in L,
    Ybar = normalization of P2 in L.

These normalizations are finite over their targets. Their restrictions over
`V` are the given cover. Supply a retained/missing label for **every** prime
divisor of `Y` over `D`. For prospective Keller data a retained prime must have
ramification index one. Full peripheral orbits, not just meridian cycle sizes
or a single fixed sheet, identify these primes and their labels.

Let `M` be the union of missing prime divisors in `Y`, and define the closed set

    B = (Ybar\Y) union closure_Ybar(M).

The following construction determines an oriented closed three-manifold
`Z_can(D,rho,M)` up to oriented diffeomorphism. If the data are those of an
actual polynomial Keller map with source `A2`, then

    Z_can(D,rho,M) is diffeomorphic to S3.                 (1)

Indeed it bounds a compact smooth source core whose exterior is, relative to
the boundary, `Z_can x [0,infinity)`. No inference from contractibility or
boundary homology is used.

## 2. Affineness recovers the entire missing set

**Affine-open lemma.** If `U` is a dense affine open in a normal separated
variety `Y`, the complement is the union of its codimension-one components.

For completeness, remove those components and call the result `Y0`. Then
`Y0\U` has codimension at least two. Normal Hartogs extension gives
`Gamma(Y0,O)=Gamma(U,O)`. Since `U` is affine, restriction defines a morphism
`r:Y0->U` whose restriction to `U` is the identity. The composite with
`U->Y0` equals the identity on the dense open `U`, hence on the reduced
separated variety `Y0`. Consequently `Y0=U`. This is also a special case of
[Stacks, Lemma 31.17.5, tag 0BCV](https://stacks.math.columbia.edu/tag/0BCV).

For a Keller map, the reviewed Zariski--Main factorization is an open immersion
`A2_source -> Y` followed by the finite normalization map. Outside `D` it is
the complete finite cover. The affine-open lemma therefore gives the exact
equality

    A2_source = Y\M.                                    (2)

In particular there is no additional choice of isolated omitted points.
At a retained/missing intersection the point is missing because `M` is closed.
A retained prime contributes only its portion outside `M` to the source.

## 3. A compatible resolved cover

Resolve `Dbar union L_infinity` on the target by point blowups, obtaining a
smooth projective surface `T` with simple normal crossings boundary `A` and
`T\A=V`. Normalize `T` in `L`, then resolve that normal surface and its
boundary, without modifying the inverse image of `V`. The result is a smooth
projective surface `X` with maps

    h:X->T,       a:X->Ybar,
    E_all = X\V_tilde = (h^*A)_red.

Here `a` is proper birational and `E_all` is simple normal crossings. The map
to `Ybar` follows from the universal property of normalization applied to the
proper map to `P2`. Further point blowups may be used to obtain the stated SNC
boundary; they do not change the cover over `V`.

Mark a component of `E_all` missing precisely when its image under `a` lies in
`B`. Equivalently put

    E_miss = (a^{-1}(B))_red,
    E_ret = union of the remaining components of E_all.

The inverse image in this formula is its full divisorial support. The chosen
resolution makes it a union of SNC boundary components. In particular every
exceptional component over a point of `B` is missing, including exceptional
curves over retained/missing crossings. Exceptional curves over points in
`Y\M` are retained. All components above target infinity are missing.

Choose a sufficiently small regular plumbing neighborhood `N(E_miss)` and set

    K_miss = X\int N(E_miss),
    Z_can = partial K_miss = -partial N(E_miss).           (3)

Vertex genera, Euler numbers, intersection edges, and normal circle slopes in
this plumbing are those of the resolved complex surface. None is chosen from
meridian cycle counts alone.

## 4. Identification with retained filling

A Hermitian squared norm of the canonical section of an effective SNC divisor
has local form `u product |z_j|^(2n_j)`, with `u>0` smooth and all `n_j>0`.
Near its zero set it has no positive critical values: differentiating in a
sufficiently small branch's radial direction makes the monomial term dominate
the bounded derivative of `u`. Compactness supplies a common small threshold.
Its small positive levels thus give a product collar of the divisor's
complement. This also proves that the plumbing boundary is an end section.

Apply this first on `T` to the divisor `A`. A sufficiently small positive
level bounds a compact target complement core `W`. The pullback norm under
`h` has the same local form, with positive multiplicities on every component
of `E_all`. Its core is **exactly the finite cover of `W`** because `W` lies
in `V`. Thus it identifies a full plumbing neighborhood `N_all` with

    K_all = X\int N_all = W_tilde.

Choose `N(E_miss)` inside `N_all`. Enlarging `K_all` by
`N_all\int N(E_miss)` gives exactly `K_miss`. This is the retained filling:
it restores the normal discs over `E_ret\E_miss`, using their actual normal
bundles and the crossing charts, while leaving the missing divisor deleted.
The local charts specify all attachments:

- at a retained/retained crossing both normal directions are restored;
- at a retained/missing crossing only the retained divisor is restored away
  from the missing axis; the crossing point remains deleted;
- at a missing/missing crossing both deleted axes remain in the plumbing;
- the same rule applies at infinity, whose components are all missing.

The disc meridian is the primitive normal circle of the retained component.
In a Keller source its transverse ramification index is one, so this is the
retained meridian lift. The global normal bundles fix its framing. Collars
between the chosen neighborhood levels add no surgery choice. This identifies
the filled boundary with (3), including all escaping ends of retained curves.

## 5. Independence and the plane end

Any two such resolutions have a common resolution by point blowups. A blowup
on the missing divisor preserves its neighborhood boundary: perform the
blowup in a small ball strictly inside the neighborhood and retain the total
transform of the divisor. The outer boundary is unchanged. A blowup away
from the missing divisor changes only the compact interior of its complement.
Both statements respect the orientation in (3). This proves independence of
the chosen resolution and neighborhood. Surface factorization is the
classical result in [Stacks, Section 54.17](https://stacks.math.columbia.edu/tag/0C5Q).

For actual Keller data, (2) identifies

    X\E_miss -> A2_source

as a proper birational morphism of smooth surfaces. It is a finite sequence
of point blowups, hence an isomorphism outside finitely many compact exceptional
fibers. Taking the missing-divisor neighborhood small enough avoids all those
fibers. Its collar therefore descends to a genuine end of the original source.

Here is a direct algebraic-topological identification of its cross-section.
The source coordinates give a birational map `X --> P2_source` regular on
`X\E_miss`. Resolve its indeterminacies by blowups supported on `E_miss`.
On the resulting surface `X'`, the morphism to `P2_source` is a composition
of blowdowns, equivalently `X'` is obtained from `P2_source` by point
blowups. Let `U'` be the inverse image of `X\E_miss` and `V'` the inverse
image of `A2_source`. The inclusion `U' -> V'` is open. It is proper over
`A2_source`: its graph is closed in the fiber product because `U'` is proper
over the base and `V'` is separated. Hence this open immersion is also closed;
density gives `U'=V'`. Consequently the total transform of the source line at
infinity is exactly the missing boundary on `X'`.

The line at infinity in `P2_source` has normal disc bundle of Euler number
`+1`, whose boundary is `S3` by the Hopf fibration. Blowups over that line
preserve the boundary as above; blowups over affine points leave it untouched.
Boundary blowups from `X` to `X'` also preserve it. This proves (1), with no
homology-sphere-to-sphere shortcut. Descending the collar gives the asserted
relative product exterior of a compact smooth core in `A2_source`.

## 6. Controls and remaining theorem

For the identity map with auxiliary divisor `{x=0}`, the compactification has
two intersecting `+1` lines: missing infinity and retained `{x=0}`. Filling the
retained line leaves the `+1` sphere plumbing, with boundary `S3`.
Blow up their intersection. The line weights become `0,0` and the intervening
exceptional curve has weight `-1`. It is missing. Filling the retained line
leaves the chain `[0,-1]`, which blows down to `[+1]`. Incorrectly retaining
the exceptional curve leaves `[0]`, whose boundary is `S1 x S2`.

For the cover `(x,y)->(x^n,y)` on `C* x C`, mark `{x=0}` missing. The
normalization is `A2`. Compute its end on the source compactification `P2`,
where the missing boundary consists of two `+1` lines. Its plumbing matrix
`[[1,1],[1,1]]` has boundary first homology `Z`; thus the
output is not `S3`. This is an affine localized source, not a plane Keller
counterexample. Omitting a point from `A2` instead illustrates the affineness
hypothesis: generic divisor labels cannot detect that nonaffine puncture.

`check_normalization_filling.py` checks these marking controls and exact
blowup matrices. It does not infer `S3` from a determinant, prove resolution
or algebraization, or independently review this proof.

The remaining universal assertion is to rule out `Z_can=S3` for every
nontrivial **admissible** marked cover, or to find a stronger obstruction when
the sphere condition survives. The present theorem supplies a canonical
source-end adapter; it does not supply that exclusion. A previously computed
filled plumbing is covered only after its slopes, incidence labels, and
infinity pieces are identified with this construction.

## 7. Imported premises

The affine-open and surface-factorization statements were read in the primary
Stacks text at tags `0BCV`, `0C5R`, and `0C5Q`. General Riemann existence is
imported from [Milne, *Lectures on Etale Cohomology*, version 2.10,
Theorems 3.4 and 21.3](https://www.jmilne.org/math/CourseNotes/LEC210.pdf),
printed pp. 28 and 125--126; the statements and Section 21 proof sketch were
read. Algebraization is unnecessary if the finite algebraic cover is already
supplied. Resolution of complex algebraic surfaces and embedded plane curves
is used classically. The reviewed finite-normalization interface is
`research/r30-general-polar-rules/frontier-survivor-gluing-20260919/168-zariski-main-boundary-class-group.md`.
