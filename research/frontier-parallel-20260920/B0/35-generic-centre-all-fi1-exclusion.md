# B0 generic-centre theorem: the all-f_i=1 branch is impossible

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Base: `6bad5ba27b689d86fd9f3bd948a154bdbd317ec3`.

This closes the split branch left open by B0/29 and B0/31. The key input is
the already-recorded translation stability of literal RNS: the centre of the
special target cusp can be chosen generically without leaving the RNS class.

## 1. Statement

Let

    F=(P,Q):A2 -> A2,       J(P,Q)=1,

be a literal RNS pair with coprime 1<=r<s and coefficient beta!=0. Let

    mu=[C(x,y):C(P,Q)].

Choose a generic target point c=(c_1,c_2) in the finite-etale open of F and a
source point above it, then perform the legal source translation / target
recentering of the recorded RNS recentering theorem. Write the resulting pair
again as P,Q. Its special cancellation is

    T=Q^r-beta^r P^s,

and the target cusp is

    C_beta : V^r-beta^r U^s=0.

Let

    T=prod_i T_i

be the squarefree factorization and let

    z:Cbar_i -> P1

be the normalized cusp map of degree f_i. Then sum_i f_i=mu.

**Theorem GS (generic split exclusion).** If mu>1, the centre c may be chosen
so that the branch

    f_i=1 for every i

is impossible. Equivalently, for a generic legal RNS recentering of any
non-birational survivor,

    some f_i>1.                                           (GS)

Thus the separate all-f_i=1 branch of B0/29 is closed.

## 2. Generic translated cusp meets every nonproper component cleanly

Return temporarily to the unrecentered target coordinates. For a centre
c=(c_1,c_2), the recentered cusp corresponds to the translate

    C_beta+c:
      (V-c_2)^r-beta^r(U-c_1)^s=0.                       (1)

Let D_alpha be an irreducible component of the actual nonproper set A_F.

### Lemma 2.1

There is a nonempty Zariski-open set Omega_alpha of centres c such that
C_beta+c:

1. meets D_alpha in at least one finite point;
2. every finite intersection with D_alpha is at a smooth point of D_alpha;
3. the intersections are transverse;
4. it avoids every singular point of the total divisor A_F and every
   intersection D_alpha cap D_gamma, gamma!=alpha.

### Proof

Consider the difference morphism

    delta:D_alpha^sm x C_beta^sm -> A2,
          (y,z) |-> y-z.                                  (2)

It is dominant. If its differential had rank at most one for all pairs, then
the tangent line of D_alpha at every smooth point would be parallel to the
tangent line of C_beta at every smooth point. Varying the two points
independently forces both curves to have one constant tangent direction,
hence both to be affine lines. The cusp C_beta is not a line for r<s, and a
Keller nonproper component is not a line at the recorded Chau scope.
Therefore delta is dominant.

Generic smoothness in characteristic zero gives a nonempty open set of
regular values of delta. For such c the fibre delta^(-1)(c) is nonempty,
finite and reduced, which is exactly finite transverse intersection of
D_alpha^sm with C_beta+c.

The bad translations passing through any fixed finite singular/intersection
point form the image of that point minus C_beta, a proper curve in the
translation plane. There are only finitely many such points. Removing those
curves preserves a nonempty open subset and proves the lemma. QED.

Intersect the finitely many Omega_alpha and the finite-etale target open.
Choose c in the resulting nonempty open. Hence the recentered C_beta meets
EVERY target nonproper component at a finite smooth transverse point and
passes through no singular/multiple-component target point.

The source translation used to send one chosen preimage of c to the source
origin preserves the literal RNS rectangles and beta, by the recorded
translation-stability theorem.

## 3. Degree-one splitting makes the cusp cover trivial

Assume now that every f_i=1.

Put

    C_beta^o = C_beta \ A_F.

Over C_beta^o the original Keller map is finite etale of degree mu. Its
preimage is the zero fibre T=0 with all points over A_F removed.

For every component C_i, the projective normalization map

    z:Cbar_i -> P1

has degree one, hence is an isomorphism. Therefore the restriction of C_i to
C_beta^o maps with degree one onto C_beta^o. Since

    number of components = sum_i f_i = mu,

the restricted complement cover is literally

    F^(-1)(C_beta^o)
       = disjoint union_(i=1)^mu C_beta^o,                (3)

as a covering. Its monodromy on the mu sheets is trivial.

No assertion is made about the omitted finite boundary points themselves;
they have simply been punctured from both sides of (3).

## 4. Every target meridian becomes trivial

Fix a target nonproper component D_alpha. By Section 2 choose a transverse
intersection

    y in C_beta cap D_alpha

which lies on no other component and is smooth on both curves.

A sufficiently small positive loop in C_beta^o around y is, in the ambient
complement A2\A_F, a conjugate of the standard meridian m_alpha of D_alpha:
transversality gives linking number one and the local pair is analytically
two transverse coordinate axes.

But (3) has trivial monodromy. Hence

    rho(m_alpha)=1                                        (4)

in the sheet permutation representation of the actual Keller complement
cover.

This holds for EVERY irreducible D_alpha.

The component meridians normally generate

    pi_1(A2\A_F).

Therefore (4) forces the whole permutation image rho(G) to be trivial.
The complement cover is connected, so rho is transitive. A trivial transitive
permutation action has one sheet. Thus

    mu=1,

contradicting the assumed non-birational branch mu>1. QED.

## 5. Consequence for B0/29

For a hypothetical noninvertible RNS pair, after one generic legal recentering,

    some f_i>1.                                           (5)

Hence B0/29's reviewed Riemann--Hurwitz conclusion is now unavoidable:

    R_fin,total >= mu - #(components of T=0) >= 1.        (6)

The all-degree-one unit-lattice theorem remains valid as a control and a
description of nongeneric/localized models, but it is no longer a live
survivor for a generic-centred polynomial Keller source if GS passes review.

The next B0 task is therefore exclusively the f_i>1 branch: combine the exact
weighted contact/infinity identities of packets 33--34 with (6), rather than
maintaining a separate split-fibre lane.

## 6. Review obligations

A fresh reviewer should check:

1. the dominance argument for the translation difference map, including r=1;
2. simultaneous genericity for every D_alpha and compatibility with the
   finite-etale centering open;
3. that the source translation/target recentering preserves literal RNS with
   the same beta;
4. that f_i=1 makes each restricted component a degree-one cover of the
   punctured target cusp, so the full restricted mu-sheet cover is trivial;
5. the local transverse loop = component meridian identification;
6. normal generation by target component meridians and connected/transitive
   cover => mu=1.

No finite computation, unit-lattice hypothesis, contact upper bound, or
Bodin/Suzuki theorem is used in this proof.
