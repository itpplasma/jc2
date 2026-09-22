# A global W16 chart on the actual smooth partial normalization

22 September 2026. AUTHOR-PROOF, pending fresh independent reconstruction.
Source revision and dependency fingerprints: `01-frontier.md`. This is a
repair of the source-admission implication, not an exclusion theorem.

## 1. Precise theorem

Use the original rings

    R=C[P,Q] subset S=C[x0,y0], K=Frac(R), L=Frac(S),
    A=integral closure of R in L, Y=Spec(A), X=Spec(S).

Let `F=(P,Q):X -> T=A2_C` be Keller, let `X -> Y` be its actual open
immersion, and let `pi:Y -> T` be the finite normalization map. Select a
missing prime `M`. Assume that the SAME partial open `V=X union M` is
connected affine, is smooth along `M`, and has reduced boundary `M=A1_C`.
It is then smooth everywhere, since its complement of `M` is `X`.
Let `e>=1` be the ramification index of the actual DVR inclusion at the
generic points of `M` and `D=pi(M)`. Let `f>=1` be the residue degree.

Then there are polynomial coordinates `(x,y)` of the original ring `S`,
an integer `q>=1`, `n=q+e`, and `beta(w) in w C[w]` with the following
properties. Set `kappa=Jac_(x,y)(P,Q) in C*`, expressing the SAME functions
`P,Q` in these coordinates. There is an actual morphism

    lambda:A2_(c,u) -> V

whose restriction to `u!=0` lands in `X` and is

    theta(c,u)=(x,y)=(u^(-q),u^n(c-beta(1/u))).                 (1)

Its restriction `u=0 -> M` is an isomorphism. The composite `pi o lambda`
is the polynomial map

    Pi=(A_ch,B_ch)=(P o theta,Q o theta) in C[c,u]^2,           (2)
    Jac_(c,u)(Pi)=q*kappa*u^(e-1).                            (3)

For `q>1`, the data satisfy the necessary separatedness condition

    gcd(q,{k-n : [w^k]beta != 0})=1.                          (4)

At least one coefficient of `beta` with `1<=k<=n-1` is nonzero. No upper
bound on `deg(beta)` is asserted. The boundary map `Pi(c,0)` is finite
onto `D` of degree `f`; when `f=1` it is its normalization parametrization.

Thus the requested residue-one theorem holds with its sign repaired. In
fact the chart construction, polynomiality, and Jacobian do not require
`f=1`. This removes that hypothesis from admission only. It excludes no
higher-residue or other Keller source.

## 2. Imported fibration and polynomial source coordinates

Apply BGV Theorem 11.2(1) to the specified embedding `X -> V`. The input
is this actual affine surface, not an abstract model with matching numerical
invariants. It gives `sigma:V -> P1_x` with

    sigma^(-1)(A1_x)=X, sigma^(-1)(infinity)_red=M.

The restriction to `X` is an affine-line bundle over `A1`. Such a bundle
is a torsor under an invertible sheaf: automorphisms of a polynomial algebra
in one variable over a domain are affine in that variable. On `A1_C` its
linear part is trivial since `Pic(A1_C)=0`, and its translation cocycle is
trivial since `H^1(A1_C,O)=0`. A fibre coordinate `y` therefore gives an
isomorphism `X -> A1_x times A1_y` over `A1_x`.

Consequently `S=C[x,y]` as the SAME subring of `L`; no extension or
replacement of the source is made. Equivalently, BGV's proof on p. 53
chooses the extension of one of the original coordinate projections with
a pole along `M`. Either description supplies actual polynomial source
coordinates. A polynomial change of coordinates has constant nonzero
Jacobian, so the re-expressed `F` remains Keller with constant `kappa`.

Write the Cartier infinity fibre as `qM`. Since `sigma` is dominant and
has this nonempty fibre, `q>=1`; by definition

    -v_M(x)=q.                                                (5)

## 3. Normalize the cyclic base change and keep its retained branch

Form the fibre product for `b:P1_w -> P1_x`, `x=w^q`, and normalize:

    Z=Norm(V times_(P1_x) P1_w), rho:Z -> V, tau:Z -> P1_w.    (6)

It is finite over `V`. Its generic field is
`L'=L(w)=C(w,y)`, with `w^q=x`; this has degree `q` over `L` because `x`
is a polynomial coordinate. The fibre product is integral: it is finite
flat over the integral `V`, its algebra injects into its generic algebra,
and that generic algebra is this field. Hence `Z` is connected, integral,
normal, and affine. The group `mu_q` acts by `w -> zeta*w`, fixing `y`,
and extends to `Z` by uniqueness of normalization.

Over the retained `X`, normalization does nothing:

    rho^(-1)(X)=Spec C[w,y], rho(w,y)=(w^q,y).                 (7)

For `q>1` this map is branched along the entire retained line `w=0`:
its Jacobian is `q*w^(q-1)`, and

    Omega_(C[w,y]/C[x,y])=C[w,y]/(q*w^(q-1)) dw.               (8)

This line stays in `Z`. No global etaleness or free-action claim is used.

In contrast, `rho` is etale in a neighbourhood of EVERY point of `M`.
Here is the local normalization calculation. On a sufficiently small affine
neighbourhood in the smooth `V`, put `t=1/x`; take a local equation `r`
of the smooth divisor `M`. The equality of Cartier divisors `div(t)=qM`
gives

    t=r^q*v, with v a unit.

The base change has `u^q=t`, with `u=1/w`. Put `z=u/r`. The algebra

    O_V[z]/(z^q-v)                                            (9)

is finite etale: `z` and `q*z^(q-1)` are units. It is normal and has the
same generic algebra as the base change, so it is its integral normalization
on this neighbourhood. This proves the claim at every point, including
closed points of `M`.

It follows that `rho^(-1)(M) -> M=A1_C` is finite etale of degree `q`.
Every connected finite etale cover of the complex affine line has degree
one: its analytification is a covering of the simply connected plane.
Therefore

    rho^(-1)(M)=M_0 disjoint-union ... disjoint-union M_(q-1),
    rho|M_i:M_i -> M is an isomorphism.                        (10)

The `mu_q` action permutes these `q` lines simply transitively; this follows
also from (9), whose distinct roots form a `mu_q` torsor. Moreover `u=rz`
is a local equation of each `M_i`, and `rho` has ramification index one
there. Thus `v_(M_i)|L=v_M`.

## 4. A global affine chart on this SAME normalized base change

Fix `M_0` and put

    Z_0=Z minus union_(i!=0) M_i.

BGV Theorem 11.2(3.a),(3.c), with the cyclic base change (6), makes
`tau|Z_0` a Zariski locally trivial affine-line bundle over `P1_w`.
This identifies the carrier, not just its isomorphism type: the proof
p. 53 constructs exactly the opens obtained by deleting the other infinity
components. One can also read the identification directly from its stated
bundle-open cover. Each fibre of a bundle open is `A1`, open in a fibre of
`Z`. For finite `w`, that ambient fibre is `A1` by (7), and an open subset
of `A1_C` isomorphic to `A1_C` is the whole fibre. At infinity the bundle
fibre is similarly an entire one of the disjoint `M_i`. The bundle open
through `M_0` is therefore precisely `Z_0`.

The retained chart of this bundle is exactly `Spec C[w,y]`. Its restriction
over `A1_u=P1_w minus {w=0}` is a trivial affine-line bundle by the same
`Pic=0`, `H^1=0` argument as above. Choose its fibre coordinate `c_0`:

    U_infinity=Z_0|A1_u=Spec C[c_0,u].                        (11)

On the intersection `w*u=1`, both `(w,y)` and `(w,c_0)` are polynomial
fibre coordinates over `C[w,w^(-1)]`. Therefore

    c_0=a*w^n*y+b(w), a in C*, n in Z,
    b(w) in C[w,w^(-1)].                                     (12)

This is a GLOBAL Laurent polynomial transition, not a formal expansion.
Divide `c_0` by `a`, then subtract its translation terms of nonpositive
`w` degree using a polynomial in `u`. This changes only the infinity
chart coordinate and yields

    c=w^n*y+beta(w), beta in w C[w].                          (13)

The source coordinate `y` in `C[x,y]` has not changed. Solving (13) gives
the displayed substitution (1), initially with `n in Z`. Define `lambda`
as the inclusion of (11) into `Z` followed by `rho`. This is a morphism
on the whole chart plane, maps `u=0` isomorphically to `M`, and on `u!=0`
has exactly the source formulas (1). The restriction there is a finite
etale map of degree `q` onto `X|x!=0`.

The chart can omit the retained line `x=0` from its image while the
construction keeps that line in (7). The morphism `lambda` maps to `V`;
the rational/Laurent `theta` is its expression in the source coordinates
on the open `X`. They must not be conflated at `u=0`.

## 5. Global polynomiality and the normal order

The functions `P,Q` on the original `X` extend as `pi^*U,pi^*V` on the
actual finite normalization `Y`, hence on `V`. Pull them back through the
actual morphism `lambda`. Its domain is the entire affine plane (11), so
these pullbacks lie in `C[c,u]`. On the dense open `u!=0` they are the
Laurent substitutions in (2). Equality on that dense open proves (2)
globally. In particular, this argument introduces neither poles in `c`
nor an exceptional set of boundary parameters.

For completeness the same statement has a precise valuative form. Since
`V` is normal with complement of `X` equal to the sole prime `M`,

    O(V)={g in S : v_M(g)>=0}.

This is the intersection-of-codimension-one-local-rings criterion for a
normal variety: `g in S` has no pole anywhere on `X`, and only `M` remains.
By (10), the value of `v_M(g)` is the `u` order of `g o theta`.
For `g in S` the substitution already lies in `C[c,u,u^(-1)]`; nonnegative
`u` order is therefore exactly membership in `C[c,u]`. This also proves
that the W16 chart ring is the ring of the SAME partial normalizer `V`.

Now compute in `C(c,u)`, with the indicated variable order:

    dx wedge dy = q*u^(n-q-1) dc wedge du
                = -q*u^(n-q-1) du wedge dc.                 (14)

The terms coming from `beta` drop out since they involve only `u`.
Thus its order along `M_0` is `n-q-1`. Because `rho` is etale at `M_0`,
this is the order of the same rational two-form along `M` in `V`.

At the generic point of `D`, the actual finite map `pi` has normal
ramification index `e` and separable residue extension. Consequently

    ord_M(pi^*(dU wedge dV))=e-1.                             (15)

Here is the local calculation behind the tame different. At a general
smooth target point of `D`, choose a transverse parameter `s` and a
tangential parameter `t`. At the generic point of `M` write
`s=r^e*a` with `a` a unit. The residue of `t` is nonconstant on `M`, and
its differential is nonzero because the residue extension is separable
in characteristic zero. The coefficient of `dr wedge dt` in
`d(r^e*a) wedge dt` has exact order `e-1`; its leading term is
`e*a*r^(e-1)`. The target volume form is a unit multiple of `ds wedge dt`
at the generic point, giving (15). This does not require residue degree
one and agrees with the reviewed C/immersed-source-extension, section 4.

The Keller identity is an equality of rational forms on this same `V`:

    pi^*(dU wedge dV)=dP wedge dQ=kappa*dx wedge dy.

Comparing (14) and (15) gives

    n-q-1=e-1, hence n=q+e>=2.                                (16)

Finally the chain rule, first on `u!=0` and then as a polynomial identity,
gives (3). Its sign is positive for the order `(c,u)`. The boundary
restriction in (2) is the actual `pi|M` under the isomorphism in (10),
so it is nonconstant of degree `f`; for `f=1` it is birational onto `D`.

## 6. Separatedness and the unrestricted gluing polynomial

These are consequences of the constructed chart, not additional source
hypotheses. Fix a primitive `q`th root `zeta`. Transport the chart along
the action `g_i:w -> zeta^i*w`, `y -> y`. On `g_i(U_infinity)` choose

    c_i=w^n*y+beta_i(w),
    beta_i(w)=zeta^(i*n)*beta(zeta^(-i)*w).

Its `w^k` coefficient is `zeta^(i*(n-k))*b_k`. If `beta_i=beta`, the
two infinity divisors have the same valuation on `L'=C(w,y)`: use the
coordinates `u=1/w,c=w^n*y+beta(w)` to see that both valuations are
`ord_u`. A valuation has at most one center on the separated `Z`, so the
divisors would be equal. For `0<i<q` that contradicts their simple
transitive permutation in (10).

Thus for each such `i` some `b_k!=0` has `q` not dividing `i(n-k)`.
This is equivalent to (4). Conversely, if `beta_i!=beta`, their difference
has a positive `w` degree, and `w^n*y+beta(w)` has value zero at `M_0`
but negative value at the `i`th divisor. This explicitly distinguishes
the valuations. Only the necessary condition for this existing source is
asserted; no arbitrary-data construction or affineness converse is used.

The selected bundle `Z_0` is affine by BGV Theorem 11.2(3.a) and its p. 53
bundle-open construction.  This direct input is essential: affineness is not
being inferred merely from deleting an effective Cartier divisor from the
affine variety `Z`.

If all coefficients of `beta` in degrees `1,...,n-1` vanished, (13) would
read `c=w^n*(y+h(w))` for a polynomial `h(w)`. Changing the fibre coordinate
on `Spec C[w,y]` to `y+h(w)` would identify `Z_0` with the total space of
the line bundle having this linear transition. Its zero section would be
a closed `P1` in the affine `Z_0`, impossible. This proves the stated
nontriviality condition.

That change of fibre coordinate on the COVER is not necessarily an allowed
change of the original source. A source change `y -> y+p(x)` changes
`beta` only by a term in `w^n C[w^q]`; translations of `c` account for
nonpositive powers. For `q>1`, a term `w^k` with `k>=n` and
`q` not dividing `k-n` cannot be removed in this way. Accordingly the
theorem retains arbitrary-degree `beta`. No argument requires `y` itself
to be regular along `M`.

## 7. Literal ring direction for RL and the remaining degree binder

The source-coordinate substitution is the INJECTIVE ring map

    iota_theta:S=C[x,y] -> C[c,u,u^(-1)],
    x |-> u^(-q), y |-> u^n(c-beta(1/u)).                      (17)

For injectivity, the top `c` coefficient of the image of
`sum_(j=0)^a P_j(x)y^j`, with `P_a!=0`, is
`u^(n*a)*P_a(u^(-q))`, which is nonzero. Therefore

    iota_theta(R)=C[A_ch,B_ch] subset C[c,u],
    C[A_ch,B_ch] subset iota_theta(S) subset C[c,u,u^(-1)].    (18)

If a reviewed algebraic consumer proves `u` integral over the literal
ring `C[A_ch,B_ch]`, then `u` and hence `u^q` are integral over
`iota_theta(S)`. But `u^q=iota_theta(1/x)` belongs to its fraction field.
Normality of the polynomial ring `S` gives `1/x in S`, impossible for a
polynomial coordinate `x`. This is exactly RL in the actual source field,
with no chosen branch of `theta^(-1)` and no replacement target ring.

The admission proof also supplies positivity of the two chart degrees.
Indeed a nonconstant `P` of `y` degree zero lies in `C[x]` and has a pole
after `x=u^(-q)`, contradicting (2). Since the Keller identity forbids a
constant `P` or `Q`, both have positive `y` degree. Formula (17) gives

    deg_c(A_ch)=deg_y(P)>=1, deg_c(B_ch)=deg_y(Q)>=1.          (19)

There is no assertion that these degrees are coprime, or lie in a class
reached by reviewed legal descent. The birational boundary pair
`(c^2,c^4+c)` retains its role as a control against that inference.
No target-divisor degree is identified with (19).

## 8. Status, consumer, and limits

Proposed delta: an actual smooth affine partial normalization with a selected
`A1` missing prime supplies the literal W16 chart, with arbitrary-degree
`beta`, correct map direction, global polynomiality, positive chart degrees,
and exact monomial Jacobian. The smoothness hypothesis is on `V`, not merely
on the curve `M`. Other missing primes may exist on `Y` and may be singular;
they are absent from this particular `V`. No simultaneous object is inferred.

The source-admission argument works for all residue degrees and all `e>=1`.
Residue one is needed only to identify the boundary parametrization as
birational. This is a proposed hypothesis removal requiring fresh review.

FIRST GAP WITHIN THE CLAIM: none identified by the author, conditional only
on the stated primary BGV bundle theorem and the explicit source hypotheses.
FIRST REMAINING APPLICATION GAP: actual positive chart degrees must enter
one of the reviewed exclusion classes, or the outstanding chart theorem
must be proved for the residual degrees. Singular selected `V` remains
outside the admission theorem.

The unchanged W16/RL algebra is the conditional suffix. No inverse, source
exclusion, cap, singular-normalizer replacement, novelty claim, independent
PASS, or authoritative graph promotion is asserted. The next decision is
fresh independent reconstruction of sections 2--7, especially the exact
BGV bundle-open carrier and the residue-degree hypothesis removal.
