# Every affine target section of the original three-variable control

9 September 2026. Complete author reconstruction; independent review pending. This is an all-parameter obstruction to one concrete dimension-reduction mechanism, not a plane counterexample or a proof of JC2. Refreshed upstream audit found the current DC2 FE theorem in docs/nonlinear-coordinate-reduction-obstruction.md already covers this exclusion and more. The standalone argument is retained for its exact interface, not claimed as novel progress or historical priority.

## Theorem AS

Let T=(a,b,c) be the ORIGINAL polynomial map of control-normalization.md:

    h=1+xy,
    a=h^3 z+y^2 h(4+3xy),
    b=y+3x h^2 z+3xy^2(4+3xy),
    c=2x-3x^2 y-x^3 z.

For every (alpha,beta,gamma)!=0 and every d in C, form the entire source fiber

    V={alpha a+beta b+gamma c=d} subset A^3.

An irreducible component of V is isomorphic to A^2 if and only if alpha=beta=d=0 (and hence gamma!=0), and that component is exactly {x=0}. On this sole plane component the restricted map to {c=0} is the polynomial automorphism

    (y,z) |-> (a,b)=(z+4y^2,y),
    (a,b) |-> (y,z)=(b,a-4b^2).

In particular NO affine target plane, including exceptional levels and individual components of reducible fibers, extracts a degree-greater-than-one plane Keller map by identifying one of these source components with A^2. Arbitrary polynomial coordinate identifications of a component do not evade the statement: the obstruction is its isomorphism type, not the degree of its parametrization.

This does not exclude nonlinear target surfaces, quotients, or an unrelated original plane construction. A dominant non-isomorphic parametrization by A^2 would require its own Keller identity and degree/descent proof; it is not a coordinate identification of this source fiber.

## 1. Exact z-linear presentation and smooth fibers

Write H=alpha a+beta b+gamma c=A(x,y)z+B(x,y), where

    A=alpha h^3+3 beta x h^2-gamma x^3.

The determinant of JT is -2. Therefore dH is nowhere zero for the stated nonzero coefficient vector, and every V is a smooth reduced affine hypersurface, of pure dimension two. Its irreducible components are pairwise disjoint: a smooth local ring is a domain, so two components cannot meet.

Projection to the (x,y)-plane is an isomorphism over D(A), with z=(d-B)/A. Over a base point on A=0, the fiber is empty if B!=d and is A^1 if B=d. A two-dimensional component supported over A=0 consequently exists precisely when B=d identically on an irreducible component of A=0. If no such entire curve occurs, V is irreducible: it has one dense irreducible graph over D(A), and pure dimension two leaves no additional component over finitely many base points.

We use the compactly supported Euler characteristic. It is additive on algebraic constructible decompositions; chi(A^1)=chi(A^2)=1 and chi(C*)=0. The decompositions below are literal graph pieces and copies of A^1, not an assumption that a nonproper map is a finite covering.

## 2. The complete factor and restriction formulas

On x!=0 put t=y+1/x. The field identities already proved in control-normalization.md give

    b=2/x-3ct^2+4t,
    a=-ct^3+t^2+t/x.

Thus, identically as rational functions (and with no specialization of parameters),

    H=(gamma-alpha t^3-3 beta t^2)c
        +alpha t^2+4 beta t+(alpha t+2 beta)/x.       (AS1)

Also

    A=x^3 R(t),   R(t)=alpha t^3+3 beta t^2-gamma.   (AS2)

For each finite root lambda of R, the curve

    C_lambda={h-lambda x=0}

is isomorphic to C*, with x its invertible coordinate and y=lambda-1/x. Curves belonging to distinct roots are disjoint: their intersection would force x=0, whereas h-lambda x=1 at x=0. On C_lambda the z-independent part of H is

    B=C_lambda^0+E_lambda/x,
    C_lambda^0=alpha lambda^2+4 beta lambda,
    E_lambda=alpha lambda+2 beta.                  (AS3)

The superscript distinguishes the scalar C_lambda^0 from the curve C_lambda. Equation B=d has exactly one point on this curve if E_lambda!=0 and d!=C_lambda^0; no point if exactly one of E_lambda and d-C_lambda^0 is zero; and the whole curve if both are zero. Repeated roots of R do not change the reduced base curve or this point count. Their multiplicities have NOT been discarded in the defining equation of V.

## 3. All cases with alpha!=0

Now A=0 is the disjoint union of the C_lambda for the distinct roots of the cubic R. Its Euler characteristic is zero.

First suppose no whole C_lambda satisfies B=d. Let N be the number of the isolated base points listed in (AS3). Section 1 gives an irreducible V and the exact constructible decomposition

    V = graph over (A^2 minus union C_lambda)
          disjoint-union N copies of A^1.

Hence chi(V)=1+N. If N>0, V cannot be A^2. If N=0, A and B-d have no common zero in A^2. By the Nullstellensatz (A,B-d)=C[x,y]. The equation Az+B-d=0 then makes A a unit on V, and projection identifies V with D(A). This is a nonconstant unit, since A is a nonconstant polynomial on the dense base graph. The coordinate ring of A^2 has only scalar units, so this case is not A^2 either.

Next suppose B=d on some entire C_lambda. The irreducible polynomial f=h-lambda x divides both A and B-d, so it divides H-d. Smoothness of V forces its multiplicity in H-d to be one and separates its component from every other component. The vertical component is C_lambda times A^1_z, isomorphic to C* times A^1, and has the nonconstant unit x. On every other component f is an everywhere nonzero regular function and hence a unit. There is only one component meeting D(A); on that component f is nonconstant because the projection contains the dense open D(A). Any further component is vertical over another entire C_lambda and again has the unit x. Consequently none is A^2. This argument includes all exceptional cubic factorizations without a generic-root assumption.

## 4. All cases with alpha=0 and beta!=0

Here

    A=x(3 beta h^2-gamma x^2),  B|_(x=0)=beta y.

The reduced base locus A=0 is the disjoint union of the line x=0 and the curves C_lambda for the distinct roots of 3 beta lambda^2-gamma. The line supplies exactly one isolated base point, (0,d/beta). Every root has E_lambda=2 beta!=0, so there are no whole vertical curve components. V is irreducible.

The Euler characteristic of this reduced base locus is one. If N is the number of isolated points contributed by its C_lambda components, the same exact decomposition now gives

    chi(V)=0+1+N=1+N.

If gamma!=0, there are two distinct roots lambda and -lambda, and their excluded values 4 beta lambda and -4 beta lambda are distinct. At most one can equal d, so N>=1. This is not A^2.

If gamma=0, the only root is lambda=0. For d!=0 it contributes a point and chi(V)=2. For d=0 it contributes none. In this remaining case h is nevertheless a nonconstant unit on V: h=0 forces x!=0 and (AS3) gives H=2 beta/x!=0, so h has no zero on H=0. Its restriction to the dense graph is nonconstant. This last fiber is also not A^2.

## 5. All cases with alpha=beta=0

Now gamma!=0 and H=gamma c, with

    c=x(2-3xy-x^2z).

If d!=0, x is a unit and the fiber is isomorphic to C* times A^1 with coordinates (x,y); solve for z. If d=0 there are exactly two disjoint components:

    x=0,
    2-3xy-x^2z=0.

They are disjoint because the second factor is 2 at x=0. The second component again has x invertible and is C* times A^1. The first is A^2 with coordinates (y,z). Substitution in T gives (a,b)=(z+4y^2,y), with the inverse stated in the theorem. Direct substitution verifies both inverse compositions. This proves all cases and Theorem AS.

## 6. Why this is a plane test; first failed transfer and evidence

The theorem is about the exact source surfaces required to obtain an ORIGINAL two-variable problem from this three-variable map. It does not assert that every source surface is a plane because its dimension is two, nor replace C* times A^1 by A^2 after localization. The first failed implication in the proposed affine-section transfer is precisely that its actual source fiber component is A^2. On the unique component where this premise holds, the restriction has degree one and both inverse compositions are explicit.

The cubic degree-three field certificate of T remains valid, as do its determinant -2 and its three-point collision. No alteration of T, approximation, characteristic-p polynomial representation, or assumed normality of an auxiliary cover occurs.

Imported inputs are the original formula and exact field identities in control-normalization.md (attributed there to Gao, arXiv:2608.00222v1), the elementary smoothness criterion, the Nullstellensatz, and additivity of complex algebraic Euler characteristic. The universal proof is the exhaustive symbolic case analysis above. The current canonical research/check_section_and_center.py gives 46 exact assertions, SHA256 7eaac6105ec0b43be423c26ff41fee7a0e91b0556921c61d02d6de24c89d0791, Git blob 4758a67ed4ff32a51bebe3e14df0fdddf7e4fb8f. Both isolated fresh replays matched. The earlier 47-assertion/source metadata and mismatched initial publication were superseded by bd454d6f8f96a1c8af691ac21539c1567d918676; see notes/decision-log.md. The checker is an identity regression, not a finite substitute for the all-parameter argument. No independent reviewer or formal proof run is claimed.
