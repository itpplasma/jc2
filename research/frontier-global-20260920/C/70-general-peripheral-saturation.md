# Peripheral saturation for the ordinary dual of a polynomial graph

21 September 2026. DISCOVER / AUTHOR-PROOF, pending fresh independent review.
No repository changes or promotion. Frozen research input:
`jc2@9fc218c26f730a7e47a3457654fce680b5850dbf`, read in
`/tmp/jc2-sol-wave-20260920`; current shared main was separately observed at
`75211693a6f918070ac4dbcdf4f9c786745caf6f` and was not changed.

**Result.** The actual oriented normal peripheral subgroup of every member
of the stated simple-flex/simple-bitangent graph-dual family maps onto the
full half-twist centralizer under its polynomial-root map. This is proved
by an explicit bundle of punctured normalization lines. No generic-plane
Lefschetz theorem and no computation of individual Artin words is needed.
The theorem does not prove injectivity of the complement's root map.

## 1. Exact statement and geometric scope

Fix `n >= 4`, put `m=n-2`, and work over the complex numbers. Divide the
polynomial by its nonzero leading coefficient and absorb its linear and
constant terms into the two plane coordinates. We may therefore write

    f_c(z)=z^n + sum_(j=2)^(n-1) c_j z^j,   c in C^m.
    D_c = {(a,b): f_c(z)+az+b has a multiple root}.
    h_c(t)=(-f_c'(t), t f_c'(t)-f_c(t)).                 (1)

The root map is the literal coefficient inclusion

    nu: C^2 \ D_c --> Conf_n(C)/S_n,
        (a,b) |--> roots of f_c(z)+az+b.                (2)

Define the monic degree-m polynomial and the puncture polynomial

    q_(c,t)(z) = [f_c(z)-f_c(t)-f_c'(t)(z-t)]/(z-t)^2,
    J_c(t) = disc_z(q_(c,t)),
    H_c(t) = f_c''(t) J_c(t).                          (3)

Assume `H_c` is squarefree. Equivalently for the family in the task,
the only affine singularities of the dual are `m` ordinary cusps and
`m(m-1)/2` ordinary nodes, with no cusp/bitangent coincidence or other
multiple tangent. Section 2 verifies the needed direction from those
geometric hypotheses to squarefreeness.

Let `F_c=C\Z(H_c)`, which (1) identifies with `D_c^reg`. Let `T_c` be the
oriented normal-circle bundle of this smooth affine curve in its plane,
included in the complement using any sufficiently small varying radius.
Choose a basepoint and a path to it so that its positive meridian has
root braid `a_*=sigma_1`. Then the theorem is

    nu_*( image[pi_1(T_c) --> pi_1(C^2\D_c)] )
         = C_(B_n)(a_*).                               (4)

Changing the common basepath conjugates both sides. Equation (4) is a
statement in the full affine braid group, including its center. If (2)
induces an isomorphism, it identifies the actual peripheral subgroup with
that centralizer. More generally, (4) already suffices for any source
monodromy representation which factors through this literal root map.

## 2. The exact punctures and the control at infinity

Polynomial division makes (3) polynomial in `(c,t,z)`, and

    q_(c,t)(t)=f_c''(t)/2.                              (5)

For a simple flex `t_0`, this is a simple zero as a function of `t`.
There is no other repeated root of `q_(c,t_0)` when the associated dual
point is an ordinary cusp with no other branch. Thus `J_c(t_0) != 0`.

At a node with distinct tangent parameters `t_0,u_0`, `q_(c,t_0)` has one
double root `u_0` and otherwise simple roots. Both `f_c''(t_0)` and
`f_c''(u_0)` are nonzero. Differentiating (3), for `z != t`, gives

    partial_t q_(c,t)(z)
       = -f_c''(t)/(z-t) + 2q_(c,t)(z)/(z-t).

Consequently

    partial_t q_(c,t)(u_0)|_(t=t_0)
       = -f_c''(t_0)/(u_0-t_0) != 0,
    partial_z^2 q_(c,t_0)(u_0)
       = f_c''(u_0)/(u_0-t_0)^2 != 0.                 (6)

Near a polynomial with exactly one ordinary double root, its discriminant
is a unit times the value at its nearby critical point. The derivative of
that critical value along `t` is the first expression in (6), since
`partial_z q=0`. Thus `J_c` has a simple zero at each node parameter.
Every zero of `J_c` gives either another tangency parameter or a higher
contact at `t`; the assumed absence of other singularities excludes all
other cases. Therefore the geometric hypotheses imply `H_c` squarefree.

For completeness, (1) is the normalization: the polynomial map is finite
and birational, since its coordinate degrees are `n-1,n` and the degree
of a common intermediate function field divides both. Away from the zeros
in (3) it is an injective immersion. At a simple zero of `f_c''`, its
second and third derivative vectors are independent, giving an ordinary
cusp. At a bitangent the tangent directions are `(-1,t_0)` and `(-1,u_0)`,
giving a transverse node. A multiple root of either factor in (3), or a
common root of the two, is exactly excluded by squarefreeness. In
particular the algebraic squarefreeness condition also gives this geometry.

There are no disappearing finite punctures at infinity as `c` varies.
Indeed, set

    Q_n(w) = [w^n - nw + n-1]/(w-1)^2.

Then `Q_n` is monic of degree `m`, and

    t^(-m) q_(c,t)(tw) --> Q_n(w)  as t --> infinity.

The roots of `Q_n` are simple and different from 1. To see this, a repeated
root `w != 1` of its numerator would satisfy `w^(n-1)=1`; substituting
in the numerator gives `(n-1)(1-w)=0`, a contradiction. At 1 the numerator
has exactly a double zero and `Q_n(1)=n(n-1)/2 != 0`. Discriminant scaling
therefore gives

    deg_t J_c = m(m-1),
    lc_t(J_c)=disc(Q_n) != 0,
    deg_t H_c=m^2,
    lc_t(H_c)=n(n-1) disc(Q_n) != 0.                   (7)

These leading coefficients are independent of `c`. A smooth-family fibre
thus has exactly `m^2=m+2*m(m-1)/2` distinct punctures.

## 3. Universal smooth discriminant normalization

Let `q` range over all monic degree-m polynomials and put

    Y = C_t x Poly_m = C^(m+1),
    A = {(t,q): q(t)=0},
    B = {(t,q): disc(q)=0},
    E = Y \ (A union B).                              (8)

The map `(t,q) |--> (z-t)^2 q(z)` identifies `E` with the smooth locus of
the discriminant in `Poly_n`: exactly one double root is distinguished,
and the other roots are simple and different from it. Equivalently `E`
is the configuration space of one distinguished point and `m` unordered
ordinary points in the plane, all distinct. Thus its fundamental group is
the mixed braid group `B_(1,m)`.

Taking the coefficients of degrees `n-1,...,2` in `(z-t)^2 q(z)` gives
a polynomial coordinate isomorphism

    Y ~= C_t x C_c^m.

For fixed `t` this transformation of the coefficients of `q` is triangular
with diagonal 1; its inverse is precisely `q_(c,t)` in (3). In these
coordinates `E={(t,c): H_c(t) != 0}`. Let

    W = {c: disc_t(H_c) != 0}.

Our chosen coefficient vector lies in `W`, so this is a nonempty Zariski
open subset of `C^m`, hence path connected. It contains every polynomial
with the geometric hypotheses of section 1.

By (7), over `W` the punctures are `m^2` distinct roots of a polynomial
of constant degree and nonzero constant leading coefficient. Near each
basepoint, label the roots in disjoint small discs and move each root by
an ambient isotopy supported in its disc. This gives explicit local
trivializations of

    E_W := E intersect (C_t x W) --> W,                (9)

with fibre `F_c=C\Z(H_c)`. This proves the required locally trivial
fibration for this specific coefficient direction. It also deals directly
with infinity; no equisingular compactification theorem is imported.

## 4. Normality and the two meridians force surjectivity

Fix the basepoint in `F_c`. The fibration (9), with connected fibre, gives
an exact sequence at the middle term

    pi_1(F_c) --> pi_1(E_W) --> pi_1(W) --> 1.

Hence the fibre image is normal in `pi_1(E_W)`. The inclusion
`E_W --> E` induces a surjection on fundamental groups: its complement
is a proper complex algebraic subset, and a based loop in the smooth
manifold `E` can be perturbed off that subset. The image

    N := image[pi_1(F_c) --> pi_1(E)]

is therefore a normal subgroup of `pi_1(E)`.

The two hypersurfaces `A,B` in (8) are irreducible and distinct. For `A`,
the equation is linear in the constant coefficient of `q`. For `B`, the
repeated-root polynomials are the image of `(u,h) |--> (z-u)^2 h(z)`;
this parametrizes the irreducible discriminant hypersurface in `Poly_m`,
and the extra `t` coordinate does not change irreducibility. Distinctness
follows, for example, by taking either `q` squarefree with a root at `t`,
or `q` with a double root away from `t` and `q(t) != 0`.

The fundamental group of `Y\(A union B)` is normally generated by one
positive meridian of each of these two hypersurfaces. A direct proof uses
a nullhomotopy disk in the simply connected `Y`; perturb its interior
transversely to the smooth hypersurfaces and off their singular/intersection
strata. Cutting out the finitely many intersection discs expresses its
boundary as a product of conjugates of meridians. Meridians along each
irreducible component are conjugate.

Both normal generators lie in `N`. A small loop of `t` around any simple
flex is a positive meridian of `A`, by (5). A small loop around a node
parameter is a positive meridian of `B`, by (6). Neither loop meets the
other hypersurface. There are `m >= 2` flex parameters and `m(m-1) > 0`
node parameters, by (7). Paths from the fixed fibre basepoint to these
small loops lie in `F_c`; their conjugates consequently belong to `N`.
Normality now gives

    image[pi_1(F_c) --> pi_1(E)] = pi_1(E)=B_(1,m).     (10)

This is the new load-bearing step. It proves onto-ness for the actual
punctured normalization, without choosing separate artificial loops in
the full coefficient space as if they belonged to the slice.

## 5. Restoring the normal circle gives the whole centralizer

Let `T` be the oriented normal-circle bundle of `E=Delta^sm` in `Poly_n`,
mapped into the squarefree-polynomial space by a small normal push-off.
One concrete model is

    (t,q,w) |--> ((z-t)^2-w) q(z),   0<|w|=epsilon(t,q).

Choose the continuous radius sufficiently small that the two roots near
`t` lie in a disc disjoint from all other roots. The phase of `w` is the
normal circle; one positive revolution exchanges the two roots once and
represents `a_*=sigma_1`. The resulting root braids are precisely cablings
of the distinguished strand in `B_(1,m)` by two nearby strands, together
with arbitrary internal powers of this half twist.

These braids form `C_(B_n)(a_*)`. Here is the usual geometric explanation.
A braid centralizing the half twist preserves the isotopy class of its
supporting two-puncture disc: its square is the Dehn twist about the
boundary, and equal essential Dehn twists have isotopic twisting curves.
Collapse that disc to a distinguished puncture. This maps its stabilizer
onto `B_(1,m)`; the kernel consists of the mapping classes inside the disc,
namely `B_2=<a_*>`. Conversely, any mixed braid can be cabled along that
disc; the possible internal framings are exactly the powers of `a_*`.
The oriented two-puncture disc preserves the sign of its half twist.
Thus all and only these cabled braids centralize `a_*`, and

    image[pi_1(T) --> B_n] = C_(B_n)(a_*).             (11)

The classical statement was also checked at theorem level in Dale
Rolfsen, *Braid subgroup normalisers, commensurators and induced
representations*, section 3, manuscript pages 4--5: his cabling description
of `Z_(B_M)(B_k)` applies with `k=2`, `M=n`; the internal central factor is
then generated by the half twist itself. It gives `B_(1,n-2) x Z`.
Primary source:
[Rolfsen, section 3](https://personal.math.ubc.ca/~rolfsen/papers/braidnorm/B_nFinal2.pdf).
Only this centralizer/cabling fact is imported; the polynomial-family
surjectivity in sections 2--4 is proved here.

The plane containing `D_c` meets `Delta` transversely along `D_c^reg`.
For example, varying its constant term by `delta` changes the local
root-separation coordinate to first order by

    w = -delta/q_(c,t)(t) + O(delta^2),

whose linear coefficient is nonzero by (5). Consequently the plane's
normal-circle map has degree `+1` onto the universal normal circle.
Compatible tubular neighborhoods give the commutative homotopy diagram

    T_c  -->  T
     |         |
    F_c  -->  E.

The lower map is onto on `pi_1` by (10), and the map of fibre circles
is onto. Hence the upper map is onto on `pi_1`: lift any target base
loop using (10), lift its source base loop into `T_c`, and correct the
difference by a power of the normal-circle generator. The homotopy exact
sequence of a circle bundle justifies the last correction. In particular,
no simultaneous global framing choice is needed; differing longitude
framings only add a power of the same available meridian.

Together with (11) this proves (4).

## 6. Exact consumer and remaining independent dependencies

Under an actual root marking `pi_1(C^2\D_c) ~= B_n`, or for monodromy
already known to factor through (2), peripheral invariance of the retained
set `R subset Fix(rho(a_*))` now implies invariance under the full
centralizer. Therefore `R_s=rho(g)R`, for `s=g a_* g^-1`, is well defined.
This is precisely condition (P) in
`/tmp/sol-general-euler-support-adapter.md`.

With the separately supplied actual local cusp compatibility and the
source Euler formula, that packet derives

    sum_x binom(s(x)-1,2)=1,
    W_support <= 1.

The reviewed C/60--61 theorem then contradicts a transitive pure-braid
image. Those downstream hypotheses and their reviews are not established
by this packet. In particular (4) alone does not show that an arbitrary
complement action factors through the root braid group: injectivity of
the actual complement root map remains a separate question.

The source polynomial's degree is arbitrary `n>=4`; the scope is restricted
by `H_c` being squarefree. Singular duals outside this locus, other
nonproper curves, reducible divisors and unrestricted JC2 are not covered.

## 7. Falsification targets and provenance

The closest exact degeneracy control is `f(z)=z^n`: then `H_c` is a
nonzero scalar times `t^(m^2)`. Its normalization complement is `C*`,
whose cyclic fundamental group cannot surject onto nonabelian `B_(1,m)`
for `m>=2`. This violates the squarefreeness hypothesis and demonstrates
why it cannot be silently removed. In this case the small normalization
loop is not a transverse meridian of either separate boundary component.

The quartic control `f(z)=z^4-6z^2` gives

    q_t(z)=z^2+2tz+3t^2-6,
    J(t)=24-8t^2,
    H(t)=96(t^2-1)(3-t^2).

Its punctures are exactly the independently specified `+/-1,+/-sqrt(3)`
in C/21. This is a check of the polynomial-to-puncture dictionary, not a
re-review of the separate quartic Artin-word transport.

Executed `python3 /tmp/astra-general-peripheral-check.py` with Python
3.14.7 and SymPy 1.14.0; exit status 0. The script checked the quartic
above and, for every `n=4,...,9`, the polynomial
`z^n+sum_(j=2)^(n-1) (j^2+1)z^j`. All six samples have squarefree `H`.
Exact polynomial division/discriminants verify (5), (6)'s polynomial
identity, and the degrees/leading coefficients in (7). The six monomial
negative controls all have `gcd(H,H')` of degree `m^2-1`, as predicted.
These are bounded exact checks; the all-degree proof is sections 2--5.
Script SHA-256:
`bb945e97384a0a4ae8ac08c3e931675410f863f9a09af9f3a824504626f4f435`.

Source packets read at the frozen SHA: torsion/07,13,14; C/21 (marking
and polynomial model only), C/54 (centralizer explanation), C/62 (cusp
compatibility scope); the live PLAN and the graph record for
`UNBLOCK_20260921_DUAL_OF_GRAPH_FAMILY_BRAID_GROUP`. The graph remains
weaker on the all-degree complement isomorphism, and is preserved here.
The root-fibration argument in this packet is new author work; novelty
against the general literature is unresolved.

For coordination, the concurrent `torsion/20-peripheral-subgroup-is-the-
half-twist-centralizer.md` was read at `7c7154c6`. No statement from that
packet is used here. In particular no simultaneous path-tree assignment
of the node meridians, or invariance of a generated subgroup under
different conjugations of its generators, is assumed.

MODE / RESULT: DISCOVER / complete author proof of (4).
FIRST GAP IN (4): none identified; fresh independent review is required.
FIRST APPLICATION GAP: literal full-complement root marking or monodromy
factorization, plus the separately supplied source/cusp/PB inputs.
NEXT DISTINCT ACTION: independently audit the normality argument,
ordinary-singularity-to-squarefree adapter, and normal-circle diagram;
consume the result only at its reviewed scope.
