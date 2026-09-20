# Reducible graph-dual geometry: peripheral saturation and the product gap

21 September 2026. DISCOVER / AUTHOR PROOF; not independently reviewed.
Scratch only. No research repository edits, commits, or promotion.
Source pin: `jc2@32db1437359d32966123a9499f355d08e10829dc`.
The shared checkout was first observed at `6c5532b4`; relevant source changes
after the pin did not change C/70, C/77, C/79 or C/82.

## 1. Exact result and first gap

For an ordinary graph-dual and finitely many distinct vertical translates,
with only transverse mutual nodes at smooth points and no triple points,
the actual peripheral group of each component has precisely the expected
image under the tuple of literal polynomial-root maps:

    nu_*(Gamma_i) = C_(B_n)(sigma_i) x product_(j!=i) B_n.       (Hroot)

This is an all-degree, all-component statement (`n>=4`, `k>=2`). It does
not assume that the tuple root map on the entire complement is injective.
Consequently, if the marked product assertion (P) is separately proved,
the stronger peripheral assertion (H*) required by the product-Euler
consumer follows from the geometry; it is not a further conjecture for
this class.

The still unresolved implication is

    nu_*: pi_1(C^2 \ union_i D_i) --> product_i B_n is injective. (Pgap)

The theorem below does prove its surjectivity. A kernel of this map cannot
be discarded when applying the actual-source monodromy conditions.

## 2. Polynomial family and actual markings

Write

    f(z)=z^n+sum_(a=2)^(n-1) c_a z^a,
    h_f(t)=(-f'(t), t f'(t)-f(t)),
    D_i=h_f(C)+(0,b_i),          b_i distinct.

Linear and constant terms of f can be absorbed by target translations.
At a target point (a,b) outside the union, the j-th root configuration is

    roots[ f(z)+a z+b-b_j ].

The tuple of these configurations is the map `nu`. A positive smooth
meridian of D_i maps to a half twist in factor i and identity elsewhere.
Choose common basepaths so this half twist is denoted sigma_i.

Assume `H_f=f'' disc_z(q_(f,t))` is squarefree, where

    q_(f,t)(z)=[f(z)-f(t)-f'(t)(z-t)]/(z-t)^2.

This is precisely the ordinary family of C/70 and C/79. Assume that all
mutual intersections are transverse, occur at smooth points of both
components, and no three components meet. The smooth part of D_i in the
union is therefore its normalization line with the intrinsic singular
parameters and all mutual-intersection parameters removed.

The peripheral group Gamma_i is the image of the oriented normal-circle
bundle over that actual punctured normalization. It centralizes its
positive meridian, so immediately

    nu_*(Gamma_i) <= C_(B_n)(sigma_i) x product_(j!=i) B_n.      (1)

Everything below concerns based loops in this actual bundle.

## 3. A fixed nonzero critical value does not restrict root braids

Lemma A. Fix `n>=3` and `delta in C*`. Let Y_delta be the affine space of
monic degree-n polynomials with a distinguished critical point t and with
value delta there:

    p(z)=delta+(z-t)^2 q(z),      q monic of degree n-2.

Let E_delta be the open subset where p is squarefree. Its root-map image
on fundamental groups is all of B_n.

Proof. First let delta vary in C*. The resulting space E maps to the
squarefree monic-polynomial space by forgetting t. This map is finite,
with fibre the distinct roots of p'; it need not be an unramified cover.
Nevertheless its map on fundamental groups is surjective. Base at
`p_0(z)=z^n+delta_0`, whose derivative has the unique root 0. Represent a
loop at p_0 by a piecewise smooth loop avoiding the derivative-discriminant
on its open interval. Select a continuous critical root on that interval.
At either endpoint its limit is necessarily 0, since all critical roots
of p_0 coincide. This gives a closed lift. Such a representative is
available by general position; a short initial and final path joins p_0
to the regular locus. Along the lift the critical value stays nonzero
because p remains squarefree. Thus `pi_1(E) -> B_n` is onto.

The critical-value map `E -> C*` is a locally trivial bundle. To see this
directly, choose locally an n-th root lambda of `delta/delta_0` and use

    p(z) -> lambda^n p(z/lambda),        t -> lambda t.

This identifies nearby fibres and preserves monicity and squarefreeness.
Its fibre E_delta is connected, being a nonempty Zariski-open subset of
the affine space Y_delta. Hence the fibre image is normal in pi_1(E),
and its root image N is normal in B_n.

N contains a standard discriminant meridian. Choose a monic polynomial
with exactly one ordinary double root and a critical point t away from
that root, with nonzero critical value. Such polynomials exist in every
degree n>=3: start with a generic `(z-u)^2 h(z)` with h squarefree and
`h(u)!=0`; at least one remaining critical point has nonzero value.
An affine change of variable followed by division by its leading
coefficient makes that critical point t=0 and its value delta (choose
an n-th root for the scaling). The double-root condition is transverse
inside Y_delta: varying q by a constant changes p(u) by `(u-t)^2`,
which is nonzero. A small positive meridian therefore maps to a half
twist. Its normal closure in B_n is all of B_n. Thus N=B_n. QED.

This proof includes the full braid centre; there is no quotient by it.
The degree condition matters: for n=2, E_delta is contractible and the
conclusion fails.

## 4. The actual punctured normalization already supplies those braids

Lemma B. Let f be monic of degree n>=3 and delta!=0, and put

    R_(f,delta)(t,z)=f(z)-f(t)-f'(t)(z-t)+delta,
    K_(f,delta)(t)=disc_z R_(f,delta)(t,z).

If K is squarefree, the map

    C \ Z(K) --> UConf_n(C),      t |--> roots R_(f,delta)(t,z)

is surjective on fundamental groups.

Proof. Regard the higher coefficients c=(c_(n-1),...,c_2) of f as
variables, after absorbing its irrelevant linear and constant terms.
Taking those coefficients in
`delta+(z-t)^2 q(z)` is a triangular polynomial coordinate isomorphism

    Y_delta ~= C_t x C_c^(n-2).

Thus E_delta is exactly the complement of `K_(c,delta)(t)=0` in these
coordinates.

The degree of K in t is `N=n(n-2)>0`, and its leading coefficient is
nonzero and independent of c. Here is a direct infinity check. One
critical root of R is z=t, where R=delta. The other n-2 critical roots
have expansions `z/t -> zeta`, one for each nontrivial `(n-1)`-st root
of unity. At such a root,

    t^(-n) R(t,z) -> (n-1)(1-zeta) != 0.

The critical-value product formula for the discriminant therefore gives

    K(t) / t^N -> epsilon n^n delta
                     product_(zeta^(n-1)=1, zeta!=1) (n-1)(1-zeta),

where epsilon is the conventional nonzero sign. This proves both claims.

Let W_delta be the coefficient locus where K is squarefree. It is
nonempty: for f=z^n the same product formula is the exact factorization

    K(t)=epsilon n^n delta
         product_(zeta!=1)[delta+(n-1)(1-zeta)t^n].

The factors have pairwise disjoint simple zero sets. Over W_delta the
punctured-t-line family is locally trivial: its fixed number N of simple
punctures move in disjoint discs, and none escape to infinity. Hence the
image of a chosen fibre in pi_1(E_delta restricted to W_delta) is normal.
The latter open subspace surjects on pi_1(E_delta), by perturbing loops
off its complex algebraic complement. Therefore the fibre image is
normal in pi_1(E_delta).

By Lemma A its root image is normal in B_n. A small t-loop about any
simple zero of K maps to a positive half twist: simplicity excludes
two double roots or a triple root and makes the slice transverse to the
smooth discriminant. There is at least one such zero since N>0.
The root image therefore contains a meridian and equals B_n. QED.

Only squarefreeness of K is needed in this lemma; f itself need not be
ordinary. In the stated geometric application, transverse intersection
with the other smooth discriminant branch makes K squarefree.

## 5. Isolating every other factor inside the actual peripheral image

Fix i and j!=i. Along the normalization h_f(t)+(0,b_i), the j-th polynomial
is precisely `R_(f,b_i-b_j)(t,z)`. Its discriminant zero set consists of
the parameters of D_i intersect D_j. Let S_i contain every puncture of
the actual smooth normalization: intrinsic singular parameters and all
mutual-intersection parameters.

Choose a basepoint t_* outside S_i. Choose a distinguished embedded system
of lollipop loops around the zeros of K_(f,b_i-b_j), with all arcs avoiding
S_i. After forgetting the other punctures, these loops generate
`pi_1(C \ Z(K_(f,b_i-b_j)))`. Push them into the actual normal-circle
bundle of D_i, using small radii and a local normal framing on each
intersection disc. The chosen global basepaths go out and return along
the same bundle paths.

For a local small loop about one of these intersection parameters:

* factor j is a positive half twist, by smooth transverse intersection;
* factor i is trivial, since the chosen normal push-off extends over
  that disc as a loop in the individual D_i complement;
* every factor l outside {i,j} is trivial, because no third component
  meets that intersection and its polynomial stays squarefree on the
  whole small disc and its push-off.

Conjugating by the common bundle basepath leaves the latter identities
unchanged, so every lollipop has a tuple braid supported solely in factor j.
In factor j its braid agrees with that of the unpushed normalization:
shrink the normal displacement to zero along this compact loop, which
is disjoint from D_j. Lemma B says these factor-j braids generate B_n.
Therefore

    {1} x ... x B_n(j) x ... x {1} <= nu_*(Gamma_i)          (2)

for each j!=i. These subgroups jointly give the full product of the
other factors, with no quotient, congruence, or diagonal restriction.

After forgetting the other components, deleting the extra finite
normalization punctures induces a surjection on the fundamental group
of the original normal-circle bundle. The reviewed C/70 theorem (C/77)
therefore says that the i-th projection of nu_*(Gamma_i) is the full
centralizer C_(B_n)(sigma_i). For any element of that centralizer, choose
a peripheral lift and cancel all its other coordinates using (2).
Together with (1), this proves (Hroot).

For k>=2, (Hroot) also proves that `nu_*` for the whole complement is
surjective: for each factor j choose i!=j and apply (2). This is an
actual simultaneous surjection, stronger than separate factorwise
surjectivity. It still supplies no argument that its kernel is trivial.

## 6. Scope, controls, and consumer

The class is nonempty for every n>=4 and every finite k. The ordinary
coefficient locus is nonempty by C/76/C/81. Fix an ordinary f. For a
generic nonzero translation difference delta, the intersections of D_f
and D_f+(0,delta) are transverse and avoid intrinsic singularities:
critical tangencies have distinct parameters t,u with f'(t)=f'(u), and
their slopes are t,u, hence cannot coincide; the exceptional translated
intrinsic singularities impose finitely many delta-values. A generic
finite tuple of b_i also avoids triple intersections. Equivalently one
can take the nonempty open locus in joint coefficients and b_i; Lemma B's
monomial seed proves the transverse-intersection locus nonempty, and
the ordinary coefficient locus is a second nonempty open subset.

The n=2 control is decisive. Then the tangential polynomial is
`(z-t)^2+delta`, whose root braid image is trivial. Distinct translates
of a parabola are disjoint after a polynomial coordinate change, and
their complement group is the free group F_k. Thus neither the critical
value lemma nor a universal translate-product principle can include
degree two. The new proof uses n(n-2)>0 exactly where this control fails.

For n>=4, the direct product-Euler consumer in
`/tmp/sol-reducible-product-euler.md` can replace its separate geometric
(H*) hypothesis by (P) plus the ordinary/transverse vertical-translate
hypotheses above. Its numerical intersection threshold is attained:
Lemma B gives n(n-2)=(n-1)^2-1 mutual intersection points. The present
packet does not assert an exclusion while (Pgap) remains open.

Oka--Sakamoto's degree-product theorem does not prove (Pgap): these
curves have projective degree n but only n(n-2) affine mutual points.
The primary theorem is in M. Oka and K. Sakamoto, J. Math. Soc. Japan
30 (1978), 599--602, DOI 10.2969/jmsj/03040599, theorem on page 599:
https://www.jstage.jst.go.jp/article/jmath1948/30/4/30_4_599/_pdf .
Its missing n^2 affine intersections cannot be supplied by an abstract
group fingerprint or by the peripheral surjectivity proved here.

## 7. Frozen inputs and validation status

At the source pin, the dependency blobs are:

* C/70 general peripheral: `3270bed993855e37ee12794a29e099928c555608`.
* C/77 fresh peripheral review: `13461521c352e49e0f3b142fb41381cc97f6a999`.
* C/79 ordinary root isomorphism: `5cd6dae8c9cf61e620639a599f54bb2e0fe02ac1`.
* C/82 fresh ordinary review: `ca642812dd05fa6ea7dadfa6bd39a99336c32971`.
* torsion/15 product fingerprints: `3230aab917bcbc4782a4c5729c6338b914726059`.
* torsion/23 conditional reduction: `813d29d75387bf517b013d8e56c18a3a89e49eb0`.

The proof is mathematical, not inferred from finite group scans. Fresh
independent review should concentrate on Lemma A's branched critical-root
lifting and fixed-value normality; Lemma B's no-escape calculation and
fibre normality; and the actual bundle paths isolating a single factor.
No Lean build, global repository gate, independent review, or product
injectivity verification is claimed by this scratch packet.

MODE / RESULT: DISCOVER; author proof of all-degree peripheral saturation
in the simultaneous root image, for every ordinary transverse union of
vertical translates.
FIRST GAP: injectivity of the simultaneous root homomorphism (Pgap).
SURVIVING SUFFIX: under (P), the required (H*) holds geometrically and
the proposed product-Euler exclusion can be consumed after its review.
NON-CLAIMS: no universal reducible product theorem; no exclusion of these
unions yet; no claim about arbitrary nonvertical unions or JC2.
NEXT DISTINCT ACTION: a marked van Kampen presentation or a genuine
injectivity theorem for the simultaneous shifted-discriminant slice.
