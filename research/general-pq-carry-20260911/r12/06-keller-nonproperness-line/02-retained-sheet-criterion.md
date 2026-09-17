# R12-06.2 — One retained sheet suffices; exact loss and ramification formulas

2026-09-16. **AUTHOR PROOF / independent review pending.**
This is a corrected conditional consumer, not a proof of its universal
existence hypothesis. It applies directly to a complex plane Keller map,
without H6/U1 or a degree/corner specialization.

Let `Phi=(P,Q)` be Keller, `mu=[C(x,y):C(P,Q)]`, `S` its nonproperness set,
and `a notin S`. Take ANY affine line `L` through `a`. Set

    C=Phi^(-1)(L),  T=L intersect S,  U=L minus T,
    n(z)=#Phi^(-1)(z),  delta(z)=mu-n(z),
    D(L)=sum_{z in T} delta(z).

These are actual reduced fibre cardinalities, not intersection
multiplicities. In particular the definition retains singular target points,
tangencies, collisions and every finite sheet loss. Since `a notin S`, the
line is not a component of `S`, so `T` is finite. The notation `C` here means
a possibly disconnected smooth affine curve, not necessarily an irreducible
curve.

## 1. Basic facts used at every stratum

**Lemma 1.** `0 <= n(z) <= mu` for every target point, and `n(z)=mu` exactly
outside `S`.

**Proof.** The fibre is finite because `Phi` is etale and quasi-finite.
Every finite preimage has a local inverse on a small target neighbourhood;
choose these inverses disjointly. A nearby generic value therefore has at
least as many preimages, proving `n(z)<=mu`. If `n(z)=mu`, all these inverse
branches persist on a common sufficiently small ball. The same upper bound
shows there are no other preimages over that ball. The map there is a finite
trivial covering and is proper locally, so `z notin S`. Conversely, off `S`
the map is a finite etale covering of its generic degree. QED.

**Lemma 2.** The curve `C` is smooth and the restriction `h:C -> L` is etale.
Every connected component is an irreducible smooth affine curve and maps
nonconstantly to `L`.

**Proof.** The restriction is the base change of an etale morphism. Equivalently,
if `L` has linear equation `ell=0`, the gradient of `ell(P,Q)` cannot vanish
because the Jacobian matrix is invertible. A smooth curve's irreducible
components are disjoint, and an etale map between curves has nonzero
local derivative. QED.

## 2. A single proper component, rather than properness of the whole line

We quote [G]: over an algebraically closed field of characteristic zero, a
polynomial Keller map that is injective on one AFFINE SOURCE LINE is a
polynomial automorphism. This is Gwozdziewicz, Theorem 1.1. The qualifier
"source" is essential.

**Theorem 3 (proper-component consumer).** If a nonempty component `C0` of
`Phi^(-1)(L)` maps properly to `L`, then `Phi` is a polynomial automorphism.
The same conclusion holds if some component of `Phi^(-1)(L)` is isomorphic
to `A1`, even without an initially assumed proper map.

**Proof.** A proper nonconstant etale map `C0 -> A1` is finite, surjective
and connected. The affine complex line has no nontrivial connected finite
etale cover, so it is an isomorphism. In particular `C0` is a closed embedded
`A1` in the source plane. By AMS a polynomial source automorphism sends a
source line onto `C0`. Composing `Phi` with that automorphism gives a Keller
map injective on that source line. Apply [G], then undo the source change.

Alternatively, suppose `C0` is initially known to be `A1`. In its polynomial
coordinate the restriction to `L=A1` is a nonconstant polynomial with
nowhere-zero derivative, by Lemma 2. Its derivative is constant and nonzero,
so this polynomial has degree one. The preceding argument applies. QED.

An automorphism supplies an inverse in the polynomial automorphism group;
thus both coordinate equations of `Phi^(-1) o Phi=id` and both coordinate
equations of `Phi o Phi^(-1)=id` follow, not merely birationality.

This consumer uses the extra explicit input [G]. It does not attribute the
weaker proper-component hypothesis to Fable's original proof. Fable 21's
avoiding-line hypothesis supplies properness for every component and is a
special case.

## 3. The exact retained-sheet condition

Fix a fibre labelling `E=Phi^(-1)(a)`, so `#E=mu`. For each `z in T`, choose
paths for a free peripheral generating system of `pi_1(U,a)`. Transport the
local inverse branches at the finite points of `Phi^(-1)(z)` along the
corresponding path to `a`. Let `A_z subset E` be this RETAINED set. Then

    #A_z=n(z),

and every member of `A_z` is fixed by the peripheral monodromy at `z`.
All sets must use the same fibre labelling and a compatible generating
system. Independently relabelling the punctures is not allowed.

**Theorem 4 (retained-sheet criterion).** The following are equivalent:

1. A component of `C` maps properly to `L`.
2. Some `s in E` belongs to every `A_z`.

Either condition implies polynomial automorphy by Theorem 3. For `T=empty`
the intersection is understood to be all of `E`.

**Proof.** A proper component is a degree-one copy of `L`, and its sheet
extends at every puncture. This supplies (2). Conversely, a sheet retained
at every puncture is fixed by each peripheral generator, hence by the whole
fundamental group of `U`. Its monodromy orbit is a singleton, so it defines
a degree-one connected component of the finite etale cover over `U`.
Take the closure of that component in the smooth affine curve `C`. Its map
to `L` is birational and etale, and hence an open immersion of smooth curves.
At each point of `T`, membership in `A_z` says exactly that this component
has a finite source point filling the possible missing point. There are no
other missing finite values. Thus its image is all of `L`, and it is an
isomorphism. QED.

The finite-return condition must NOT be deleted. The open immersion
`C* -> A1`, restricted over `A1 minus {0}`, has trivial monodromy but does
not fill its sheet at zero. In a completed curve map, a missing finite-image
puncture may similarly have ramification index one. Monodromy cannot see
that missing point. This control is not asserted to be a plane Keller map.

## 4. A numerical sufficient condition, with two independent proofs

**Theorem 5 (strict loss bound).** If `D(L)<mu` for one line as above, then
`Phi` is a polynomial automorphism.

**First proof: finite sets.** The union bound gives

    # intersection_z A_z >= mu - sum_z (mu-#A_z) = mu-D(L) > 0.

Use Theorems 4 and 3. QED.

**Second proof: Euler characteristic.** Throughout, use compactly supported
Euler characteristic, equal to ordinary Euler characteristic for these
complex algebraic curves. Over `U` there is a degree-`mu` finite etale cover,
and the remaining fibres have `n(z)` points. Additivity gives the exact
identity

    chi(C) = mu*(1-#T) + sum_z n(z) = mu-D(L).                 (1)

If this is positive, some smooth affine component has positive Euler
characteristic. For its projective genus `g` and number of boundary points
`r>=1`, that characteristic is `2-2g-r`. Positivity forces `g=0,r=1`, so the
component is `A1`. Theorem 3 applies. QED.

The loss bound is a sufficient numerical certificate for a common retained
sheet, not a necessary combinatorial condition for it. For example, all
punctures can lose the same sheet; counting the losses repeatedly can make
`D(L)>=mu` while another sheet survives everywhere. No such pattern is
claimed realizable by a Keller nonautomorphism, since Theorem 3 excludes it.

## 5. Riemann-Hurwitz keeps the missing unramified punctures

Let `C_i` be a component, `bar C_i` its smooth projective completion, and
`bar h_i:bar C_i -> P1` its extended map of degree `d_i`. Split the finite
boundary `bar C_i minus C_i` into poles of `bar h_i` and finite-image
punctures. For a finite-image puncture `b`, let `e_b` be its local degree.
Set

    epsilon_i=sum_{finite-image punctures b} e_b.

**Theorem 6 (exact component loss).**

    chi(C_i)=d_i-epsilon_i,
    sum_i d_i=mu,        sum_i epsilon_i=D(L).                (2)

In particular a hypothetical nonautomorphism satisfies

    epsilon_i>=d_i for every component,
    D(L)>=mu for every admissible line.                      (3)

**Proof.** All ramification of `bar h_i` occurs at boundary points, because
`h` is etale. Let `r_i` count all boundary points. The sum of local degrees
at poles is `d_i`. Riemann-Hurwitz therefore gives

    2g_i-2=-2d_i + (d_i+epsilon_i-r_i)
           =-d_i+epsilon_i-r_i,

which is the first identity. Degrees add over the generic fibre, giving
`sum d_i=mu`. At any `z in T`, the completed fibre has total local degree
`mu`; its finite source points have local degree one, and the missing
punctures contribute the remainder `mu-n(z)`. Summing proves (2).
A component with positive Euler characteristic would force automorphy by
Theorem 3. Thus in the hypothetical nonautomorphism case each characteristic
is nonpositive, proving (3). QED.

Notice `epsilon_i` contains `e_b`, not just `e_b-1`. Using only the different
forgets precisely the unramified missing punctures. Equality `D(L)=mu`
forces every component to have characteristic zero, hence to be `C*`; it
is not a contradiction for one special line by these formulas alone.
Note 03 proves that equality for the GENERIC line of a central pencil does
force an automorphism after using the entire pencil identity.

For a generic line transverse to the smooth generic strata of all components
of `S`, with `lambda_Gamma=mu-n(generic point of Gamma)`, (1) specializes to

    D_generic=sum_Gamma (deg Gamma)*lambda_Gamma.             (4)

At a tangency or a singular point, (4) must not be used in place of the
actual distinct-point sum defining `D(L)`.

## 6. Exact open producer

A universal theorem constructing, for every Keller map, a line and compatible
marking with `intersection A_z != empty` would finish this route. The stricter
numerical producer `D(L)<mu` is also sufficient. Neither producer is proved
here. Theorem 4 identifies exactly what the monodromy route must construct:
one COMMON finite-return sheet, not one possibly different retained sheet
at each puncture and not just a common fixed point of the permutations.

[G] Janusz Gwozdziewicz, *Injectivity on one line*, Bull. Soc. Sci. Lodz,
Ser. Rech. Deform. 7 (1993), 59-60; arXiv `alg-geom/9305008v1`, Theorem 1.1.
The two-page primary proof was checked. It uses AMS and a Newton-polygon
homothety theorem; it is not a consequence of the unproved JC2. The printed
composition in its final paragraph has an inverse-sign typo: with the
parametrization `gamma=H1|line`, the straightened map is `H1^(-1) o H`.
The theorem statement and the displayed Jacobian/inverse computation specify
that correction unambiguously.

The checker verifies identities and finite-set calibrations by independent
formulations. It does not replace [G], AMS, covering theory, or the missing
universal retained-sheet construction by finite computation.
