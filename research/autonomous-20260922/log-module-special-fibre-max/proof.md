# Uniform fibrewise cohomology does not force a unit section

22 September 2026. Author: `log_module_special_fibre_max`, Astra Max,
continuing the reviewed Low failure.
Writing base: `bd4c254e5d3f308c486f79cba26493db8985df54`.
Status: **AUTHOR-PROOF; independent review required.**

The proposed next property was injection of the logarithmic coefficient
module into de Rham cohomology on every source fibre. This note refutes
the abstract consumer of that property: nonsingular plane polynomial
controls exist in every rank at least two, with injectivity even against
rational primitives on every fibre. The control is a selected module,
not the full logarithmic canonical space. Its full canonical space
contains the coefficient 1, and its Hamiltonian derivation has no
rational slice. Those are exact missing hypotheses, not a realization
of a Keller source.

## 1. Frozen checkpoint

For an actual plane Keller pair, the reviewed source module is free of
rank `g+k-1` over `C[u]`, generates the source unit ideal, specializes
injectively, is saturated, and avoids the nonzero base field. Its generic
localization also avoids `Jac(u,L)`. The unchanged sources and reviews
are listed in Section 7.

The additional proposed implication tested here is

    those abstract module properties
    + injection into H1_dR(u=c) for every c in C
      ==> impossibility, or a coefficient that is a source unit.    (P)

The original carrier of the control is the entire plane `Spec C[x,y]`.
The information beyond the closest reviewed control is uniform
cohomological injection, including the reducible special fibre. The
consumer would have been the source-unit section contradiction. The
first checkpoint is a residue calculation on all fibres. It refutes (P).
No claim that the actual module has uniform injection is needed.

## 2. An all-rank control

Fix any integer `m>=2`, and put

    S=C[x,y],       t=xy^2,       u=x(1+t^m),
    B=C[u],         K=C(u),       L=C(x,y),
    D=Jac(u,-),
    a_j=x^j y^(2j-1)=t^j/y               (1<=j<=m),
    M=B a_1 + ... + B a_(m-1) + B(a_m-1).                (1)

The expressions involving `1/y` are field identities; the displayed
`a_j` are polynomials. Write `S_c=S/(u-c)` and let `F_c` be its total
ring of fractions. The derivation `D_c` induced by D acts componentwise
on `F_c`.

**Theorem.** The polynomial u is nonsingular and is not a coordinate.
The module M is free of rank m, generates the unit ideal of S, is
B-saturated, and satisfies

    M/(u-c)M -> S_c is injective                       for every c;
    M_K intersect K = 0;
    M_K intersect D(L) = 0;
    image(M/(u-c)M) intersect D_c(F_c) = 0              for every c. (2)

In particular the last condition gives injection into the algebraic
de Rham cohomology of every smooth affine source fibre, without a
degree bound on a primitive. Every assertion holds for every m>=2.

The elementary Jacobian identities are

    u_x=1+(m+1)t^m,       u_y=2m x^(m+1)y^(2m-1),
    D(t)=2uy,            D(y)=1+(m+1)t^m.                (3)

If `u_y=0`, then x=0 or y=0, and `u_x=1`. Thus u is a submersion.
Its zero fibre has `m+1` distinct components, so u is not a coordinate.
The source ideal of the generators in (1) is the unit ideal, since

    t^(m-1)a_1-(a_m-1)=1.                               (4)

On each source fibre there is a unique regular differential alpha_c
with `alpha_c(D_c)=1`. This follows because `D_c` is nowhere zero on
the smooth curve, component by component. Under this trivialization,
`d h=D_c(h) alpha_c`. Thus residue obstructions to exact differentials
are obstructions to membership in `D_c(F_c)`.

## 3. Every nonzero fibre and the generic fibre

Fix c!=0. The exact fibre presentation is

    S_c = C[t,y,(1+t^m)^(-1)] / (c y^2-t(1+t^m)),
    x=c/(1+t^m).                                        (5)

Indeed `x(1+t^m)=c` makes both x and `1+t^m` units. The relation
in (5) follows from `t=xy^2`, and the displayed expression for x
constructs the inverse homomorphism. The polynomial `t(1+t^m)`
has simple roots, so the quadratic relation is irreducible in C(t)[y].
This proves integrality, as well as identifying the function field.

Let `zeta_1,...,zeta_m` be the distinct roots of `1+T^m`. On the
smooth complete curve of the field in (5), let `q_i` be the point
`t=zeta_i, y=0`. These points are missing from (5). The projection
to the t-line has ramification index two at each q_i. On the field,

    alpha_c=dt/(2cy),
    a_j alpha_c=t^(j-1)dt/[2(1+t^m)]                    (1<=j<=m). (6)

The first expression in (6) is regular at q_i: differentiating the
curve equation gives

    alpha_c=dy/[1+(m+1)t^m],

whose denominator is -m there. Consequently subtracting alpha_c
from the last differential changes no residue at q_i.

Residues of the rational differential in (6) on the t-line are
multiplied by two upon pullback at q_i. The residue matrix of the
ordered generators `a_1,...,a_(m-1),a_m-1` is therefore

    R_ij=zeta_i^(j-m)/m=-zeta_i^j/m,        1<=i,j<=m.    (7)

This matrix is invertible: after multiplying nonzero row factors it
is the Vandermonde matrix with exponents `0,...,m-1` evaluated at
the distinct zeta_i. Every exact rational differential has residue
zero, as follows by differentiating its Laurent series. Hence a
C-linear combination of the specialized generators can be a rational
D_c-image only when all coefficients vanish.

The same proof works over K, replacing c by u. The points q_i are
K-rational and the residue matrix (7) is unchanged. It proves both
B-linear independence of the generators and
`M_K intersect D(L)=0`, with arbitrary rational primitives in L.

## 4. The entire zero fibre

The factors x and `t-zeta_i` are pairwise comaximal in S. The Chinese
remainder theorem gives the exact decomposition

    S_0 = C[y] x product_(i=1)^m C[y,y^(-1)],             (8)

where the first factor is x=0 and the i-th remaining factor is

    t=zeta_i,       x=zeta_i/y^2.

There are no omitted components or embedded points: the pairwise
comaximal factorization of u gives (8) directly.

On the first component `D_0=partial_y`. On the component indexed by
i, equations (3) give

    D_0=-m partial_y,       alpha_0=-dy/m,
    a_j=zeta_i^j/y.

Thus the residues at the missing point y=0 on those m components
are again exactly (7). The constant -1 in the final generator
contributes the exact differential `dy/m` and no residue. If a
linear combination is the derivative of any element of the total
ring of fractions in (8), all m residues vanish. Invertibility of
(7) forces all its coefficients to be zero.

This proves (2) at c=0. It also proves coefficient specialization
injectivity at every c: a zero specialized coefficient is, in
particular, a rational exact coefficient. To obtain saturation,
suppose `(u-c)s` belongs to M. Specialization injectivity implies
that its coefficients in the displayed basis are all divisible by
`u-c`. Canceling that factor in the domain S gives s in M. Factoring
any nonzero polynomial in C[u] proves full B-saturation.

It remains to check avoidance of K. The generic field presentation is

    L=K(t,y),       y^2=t(1+t^m)/u.                       (9)

The elements u,t are algebraically independent, for their Jacobian
is the nonzero polynomial `2uy`. The right side of (9) has an odd
zero at t=0, hence is not a square in K(t). The nontrivial involution
of this quadratic extension sends y to -y and fixes t. A combination
of the generators has the form

    P(t)/y-b_m,       P(t)=sum_(j=1)^m b_j t^j,
    b_j in K.

If this lies in K, invariance under the involution gives P=0. Since
t is transcendental over K, all b_j vanish. This establishes
`M_K intersect K=0` and completes the theorem.

## 5. The exact missing full-space and slice properties

The control does not reproduce the full canonical coefficient space
of an actual Keller pair. This is an explicit failure on the generic
curve, before any choice of special-fibre completion.

On the smooth complete curve of (9), the differential

    alpha=dt/(2uy)

is nonzero and holomorphic everywhere. At finite branch points the
calculation in Section 3 applies, including t=0. At a nonbranch finite
point the assertion is immediate. At infinity there are two cases:

* If m is even, there is one point over infinity, with orders
  `ord(t)=-2` and `ord(y)=-(m+1)`. The order of alpha is m-2>=0.
* If m is odd, there are two points over infinity, each with orders
  `ord(t)=-1` and `ord(y)=-(m+1)/2`. The order of alpha is
  `(m-3)/2>=0`.

These orders may be computed after extending constants to an algebraic
closure of K, which suffices for regularity. Therefore, for every
effective reduced marked divisor D on this complete curve, the full
coefficient space

    V_D={a in L : a alpha is in H0(omega(D))}

contains 1. In contrast `1 notin M_K`. The chosen M_K is consequently
not V_D for any marking for which all its differentials are logarithmic.
For example, mark the q_i and all points over infinity; (6) has at
most simple poles precisely within that set, and M_K is a proper
subspace of V_D. The full-space base-field avoidance used for an
actual Keller source fails here.

Moreover there is no h in L with `D(h)=1`. Such an h would satisfy
`dh=alpha`. A pole of h on the complete curve would give a pole of
dh of order at least two in characteristic zero, contradicting the
holomorphicity of alpha. Hence h would be constant after extending
the constant field, giving dh=0, another contradiction. Thus the
control lacks even a rational Hamiltonian slice, and a fortiori
lacks the polynomial mate of a Keller source.

Both failures matter. Fullness is available in the reviewed actual
module; an arbitrary selected submodule does not inherit its force.
The actual polynomial mate makes the generic relative volume form
exact, whereas the form alpha in this control is holomorphic and
nonexact. The theorem refutes the abstract inference (P), not a
proposed inference that explicitly uses these additional properties.

## 6. Scope and next checkpoint

MODE / RESULT: FALSIFY; uniform fibrewise avoidance of all rational
Hamiltonian primitives is compatible with every previously listed
abstract module property, in every rank at least two.

FIRST GAP: An actual-source producer must use the entire logarithmic
canonical space together with the actual mate, or another property
absent from this control. No theorem converting that coupling into
a source-unit section is supplied here.

The other open bridge remains distinct: proving uniform cohomological
injection for the actual module. The reviewed cusp example has the
exact dualizing form `dt/t^2=d(-1/t)` on its smooth locus. No absence
of such singular complete fibres has been proved. Allowing kernels
of that kind cannot repair the abstract consumer (P), since the
present control already has no such kernel on any source fibre.

SURVIVING CONDITIONAL SUFFIX: One nowhere-vanishing section of the
actual full module still has a constant source coefficient and
contradicts the pole order of the polynomial mate. Its unrestricted
producer remains OPEN.

NON-CLAIMS: No new actual-source genus class is excluded; no full
Keller finite-normalizer family is constructed; no actual-source
uniform-injection theorem, inverse identity, or Keller counterexample
is obtained. No inference on surface fibres of the three-dimensional
control is made. The decisive proof here concerns complete curves,
their exact differentials, and their residues.

NEXT DISTINCT CHECKPOINT: Formulate one additional consequence of
full canonical-space membership and the actual polynomial slice,
on the unchanged source, which is not already equivalent to the
missing unit-section producer. Uniform cohomological injection by
itself is no longer a candidate consumer of the abstract axioms.

## 7. Provenance and verification boundary

The proof consists of exact displayed identities, exact presentations
of all fibres, and the all-m Vandermonde argument. No finite search,
CAS execution, formal verification, or independent review is asserted.
No external literature theorem is a new premise of the control.
Only the assigned directory was written; no authority file, index,
commit, or push was changed.

Unchanged dependency SHA-256 values at writing:

    unrestricted-producer-next/proof.md
      e9907bf6f9b11879eb5dd3bd9142f74433e5284fbe0a79865b430daaa631517f
    unrestricted-producer-next/review-astra/review.md
      e87ff4c68b03272c7565ee9fcdf4076853eff3f968879b1a8ab41eb958282be9
    log-module-exact-image-low/proof.md
      90446f63ad76ea439d47d5f9467ec56052f5a6aa1de9ab96ca05a2bc6f00291f
    log-module-exact-image-low/review-astra/review.md
      174618107ed3eb85d8f4424ec455b84d2c25702193f57de293f8deb84c323d1c
