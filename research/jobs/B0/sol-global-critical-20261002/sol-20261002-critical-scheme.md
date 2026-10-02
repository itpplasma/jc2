# Actual-source affine critical scheme: checked B0 baseline

Author worker, 2 October 2026. Controller promotion and fresh independent
review remain separate. This packet proves an affine statement for every
actual Keller source; it does not produce the missing B0 infinity sign.

## Frozen inputs and scope

Controller-supplied base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Controller-supplied tracked-patch SHA-256:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
The worker neither changes nor independently certifies that root freeze.
Files read, with their SHA-256 at read time:

- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- `research/coord-20260926/proof-paths/controller-paths.md`:
  `ed1567e473da853c2a3f2a7238847050b8a93c730579e583b59b5881f4a505d5`.
- `research/coord-20260926/proof-paths/b0-path.md`:
  `ada024153c083463da4f872b92d5260276696044be732a094e3334f4a3f097ae`.

No literature theorem about tameness, properness, global Milnor fibrations,
or infinity singularities is imported. The proof uses the chain rule,
the inverse function theorem, elementary finite localization, and the
Jacobian criterion for etaleness. Local literature filenames were searched;
no PDF was needed or downloaded. The term Milnor lattice below means the
rectangular basis of the local Milnor algebra, not a Seifert-form claim.

Let `S=C[x,y]`, `R=C[u,v]`, and embed `R` in `S` by `u=P`, `v=Q`.
Assume `P_x Q_y-P_y Q_x=kappa` with `kappa in C*`. Put
`F=(P,Q):Spec(S)->Spec(R)` and
`mu=[C(x,y):C(P,Q)]`. For any `a,b in C`, integers `1<r<s`
with `gcd(r,s)=1`, and `beta in C*`, put

    p=P-a, q=Q-b, U=q^r-beta^r p^s, M=(r-1)(s-1).

Neither an RNS leading rectangle nor a generic center is needed for the
pointwise statements. Generic centers are needed only to replace the actual
fiber cardinality `n(a,b)` by `mu`.

## Exact gradient ideal and all affine fibers

**Proposition.** In the original source ring,

    (U_x,U_y)=(p^(s-1),q^(r-1)).                         (1)

Indeed, writing `A=-s beta^r p^(s-1)`, `B=r q^(r-1)`,

    U_x=P_x A+Q_x B,  U_y=P_y A+Q_y B,
    A=(Q_y U_x-Q_x U_y)/kappa,
    B=(-P_y U_x+P_x U_y)/kappa.

All displayed scalar divisors are nonzero constants. Thus these are
identities in `S`, with no localization or saturation. In particular every
affine critical point of `U` lies over the single target center `(a,b)`.

The ideal `(p,q)` has only finitely many closed points and is reduced.
At any such point `z`, the invertible differential of `F` makes `p,q`
analytic local coordinates, and makes `(p,q)` the maximal ideal in
the local ring. Each fiber is therefore zero-dimensional and reduced;
an affine zero-dimensional algebraic set is finite. Denote its cardinality
by `n(a,b)`, allowing zero.

Since `U` belongs to the right-hand ideal of (1), the affine singular
subscheme of `U=0` is exactly `Spec(S/(U_x,U_y))`. For every `t in C*`,

    (U-t,U_x,U_y)=S.                                    (2)

Indeed this ideal contains `U` and `U-t`, hence the nonzero constant `t`.
Thus every nonzero-value fiber is affine smooth, including an empty fiber
if one were to occur. This statement concerns affine singularities, not
bifurcation values or singularities at infinity.

If `F^{-1}(a,b)` is empty, the radical of the ideal in (1) is `S` by the
Nullstellensatz, so the critical scheme is empty and all affine `U`-fibers
are smooth. No assertion that such omitted centers exist is made. Nor does
membership in the complement of a chosen generic open imply emptiness.

## Local Milnor algebra, rectangular lattice, and scheme length

At every `z in F^{-1}(a,b)`, formal inversion gives

    completed O_(A2,z) = C[[p,q]],
    completed O_(Crit(U),z)
        = C[[p,q]]/(p^(s-1),q^(r-1)).                   (3)

The latter algebra has the exact basis

    { p^i q^j : 0<=i<=s-2, 0<=j<=r-2 }.               (4)

Reduction by the two pure powers proves spanning; independence follows
because an element of the monomial ideal has no monomial inside that
rectangle. Its multiplication is the usual monomial multiplication with
every monomial outside the rectangle set equal to zero. Formula (4) is the
local Milnor-algebra lattice, and its dimension, the local Milnor number,
is exactly `M`. Completion preserves the length of an Artinian local ring,
so no analytic-to-algebraic length transfer is missing.

Consequently the complete affine critical scheme, with every source point
retained, has

    length_C S/(U_x,U_y) = M*n(a,b).                    (5)

At a nonempty center each analytic zero-fiber germ is the irreducible cusp
`q^r-beta^r p^s=0`: its usual parameterization is
`p=zeta^r, q=beta zeta^s`. Coprimality supplies the one-branch assertion.
The local algebra and length themselves do not require coprimality.

## Uniform generic center and the relative critical family

There is one nonzero `d in R` such that

    F:F^{-1}(D(d))->D(d)

is finite etale of constant degree `mu`. To see this without assuming
global properness, `x,y` are algebraic over `Frac(R)`; invert the finitely
many denominators of coefficients in their monic equations. Then `S_d`
is generated by two integral elements over `R_d`, hence is finite.
The constant Jacobian makes `F` etale everywhere by the Jacobian
criterion. Thus this finite restriction is finite locally free; its
rank is `mu` at the generic point and is constant on the connected open
`D(d)`. Every complex closed fiber there consists of exactly `mu` points.
Therefore (5) becomes `mu*M` uniformly on this nonempty open.

For any center, `n(a,b)<=mu`. Indeed choose disjoint source neighborhoods
of its finitely many preimages on which `F` is biholomorphic, and a common
small target neighborhood covered by all of them. That neighborhood meets
the Zariski-dense open `D(d)`, where exactly `mu` preimages occur. This
proves the bound while retaining possible missing sheets at other centers.

The preceding uniformity is also scheme-theoretic. Introduce center
variables `a,b` and the relative critical algebra

    T=C[a,b,x,y]/((P-a)^(s-1),(Q-b)^(r-1)).             (6)

Set

    A=C[a,b,epsilon,eta]/(epsilon^(s-1),eta^(r-1)),
    R->A: u->a+epsilon, v->b+eta.

Then `T=S tensor_R A`. Upon inverting `d(a,b)`, the element
`d(a+epsilon,b+eta)` is a unit: its difference from `d(a,b)` is nilpotent.
Hence (6) over `D(d(a,b))` is the base change of the finite etale algebra
`S_d`, so it is finite locally free of rank `mu` over `A_d`.
Since `A_d` is free of rank `M` over `C[a,b]_d`, `T_d` is finite locally
free of rank `mu*M` over `C[a,b]_d`. This is a family statement over the
same actual source, not a construction of a finite map over the whole plane.

## Controls and exact residual

For the polynomial automorphism `P=x, Q=y+x^2`, `r=2,s=3`, `beta=1`,
`a=b=0`, equations (1) give `(U_x,U_y)=(x^2,y+x^2)` and length two.
The local basis is `{1,x}`, agreeing with `M=2`.

Deliberately removing the Keller hypothesis, take `P=x^2,Q=y` with the
same parameters. Then `U=y^2-x^6` has gradient ideal `(x^5,y)` and length
five, while the claimed rectangular pullback ideal would be `(x^4,y)`.
This mutated control locates the indispensable constant-J inverse matrix.

**Classification:** checked affine baseline, with a uniform relative
finite locally free formulation. The family refinement supplies no known
new implication toward B0-P. In particular (1)-(6) do not imply tameness,
global properness of `F`, absence of infinity critical values, a global
Milnor-fiber bouquet, or `mu=1`. They do not allocate conductor to the
specific omitted places with finite nonzero normalization parameter.
The exact residual remains the source-complete marked infinity conductor
inequality of `b0-path.md` A/C (or an independent whole-source exclusion),
together with its existing source-admission obligations. Repeating this
affine computation is not a fresh B0 producer.
