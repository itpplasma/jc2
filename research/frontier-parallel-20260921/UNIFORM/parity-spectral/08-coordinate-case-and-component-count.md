# Coordinate-fibre exclusion and the complete disjoint-union reduction

2026-09-21. AUTHOR-PROOF / classical-consumer integration; review required.
Pin: 0b2d6c0a7230fc520acb89e01389eff300364250. Unrestricted JC2 OPEN.
This closes the coordinate alternative left explicit in 05--07. It does
not replace the unresolved based marking in the noncoordinate pair case.

## 1. Coordinate-fibre exclusion, for the COMPLETE nonproper set

Let F:C^2 -> C^2 be a polynomial Keller map. Suppose there is a polynomial
target coordinate u and a finite set E such that its ENTIRE nonproper set
satisfies S_F subset {u in E}. Then F is a polynomial automorphism.

A target coordinate means there is a polynomial automorphism T=(u,v).
It is not enough that u be an arbitrary polynomial pencil. Replace F by
G=T composed F=(p,q); its Jacobian is again a nonzero constant and its
nonproper set is contained in the finite union of vertical lines p-value in E.
We prove that G is an automorphism, then undo T.

### 1.1 General fibres of a Keller coordinate are irreducible

Here is a proof, so that no unproved all-fibre irreducibility assumption is
introduced. Set K=C(x,y), k=C(p), and let L be the algebraic closure of k
inside K. It is a finite extension of k. Let A be the integral closure of
C[p] in L. It is finite over C[p], and it is contained in C[x,y]: every
such integral element belongs to K and is also integral over the normal
ring C[x,y]. Thus C=Spec(A) is a smooth affine curve and there is a dominant
morphism C^2 -> C.

Restrict this morphism to an affine line on which some nonconstant element
of A remains nonconstant. This gives a nonconstant map A^1 -> C, hence a
nonconstant map P^1 -> Cbar to its smooth projective completion. By
Riemann--Hurwitz Cbar has genus zero, so Cbar=P^1. If C omitted two or more
points of Cbar, it would have a nonconstant unit. Such a unit pulls back
injectively to a unit of C[x,y], whose only units are constants, contradiction.
Since C is affine, at least one point is omitted; thus C=A^1.

Writing its coordinate as r in C[x,y], the inclusion C[p] subset A=C[r]
gives p=h(r) for a nonconstant polynomial h. The Jacobian identity reads

    h'(r) J(r,q) = J(p,q) in C^*.

Both factors must be units of C[x,y], hence h' is constant and h is linear.
Consequently L=k. In characteristic zero this means the generic fibre of
p is geometrically irreducible (Stacks Lemma 33.8.6). Geometric
irreducibility then holds for every a in a nonempty open subset of A^1
by Stacks Lemma 37.27.5. The Jacobian also ensures every p-fibre is smooth,
since dp cannot vanish anywhere.

This argument asserts general irreducibility, not irreducibility at every
special value and not the stronger Kaliman normalization used elsewhere.

### 1.2 Restriction to a general vertical line forces degree one

Choose a outside E with p^(-1)(a) irreducible. By the COMPLETE containment
hypothesis, the entire target line {u=a}, including every value of v, lies
in the finite locus of G. Restricting the finite etale map therefore gives

    q: p^(-1)(a) -> A^1

as a connected finite etale cover of degree d, where d is the generic
degree of G. To see directly that d=1, extend to smooth projective curves.
There is no ramification over A^1. If r_infty>=1 is the number of points
over infinity, total ramification there is d-r_infty. Riemann--Hurwitz gives

    2g-2 = -2d+(d-r_infty) = -d-r_infty.

Since g>=0 and d,r_infty>=1, this forces d=r_infty=1 and g=0. Thus G is
birational. This is not an inference from one fortunate sheet or from a
selected component of S_F; the full line carries the full covering degree.

### 1.3 The polynomial inverse, not just birationality

The birational etale morphism G into the normal target is an open immersion
by Zariski's Main Theorem (normalization form). Write V=G(C^2).
If its complement contained an irreducible curve h(u,v)=0, the polynomial
h(p,q) would be nowhere zero and hence a nonzero constant. Algebraic
independence of p,q makes this impossible. Thus the complement has
codimension at least two.

Every regular function on V is then a polynomial in u,v: as a rational
function it has no pole at any irreducible divisor of the factorial plane,
so all denominator factors cancel. Hence O(V)=C[u,v]. But V is affine,
being isomorphic to C^2; its canonical map to Spec O(V)=C^2 is therefore an
isomorphism. This map is its inclusion into the target, so V=C^2 and G is
a polynomial automorphism. F= T^(-1) composed G is as well. The polynomial
inverse F^(-1)=G^(-1) composed T satisfies both composition identities,
hence all four coordinate identities of the terminal JC2 formulation. QED.

## 2. Three or more pairwise disjoint A1-normalized components

Let D_1,...,D_k, k>=3, be pairwise disjoint irreducible affine plane curves,
all normalized by A^1. The common-pencil argument of 05 applied to each
pair (D_1,D_i) puts all of them in distinct COMPLETE fibres of the SAME
polynomial H defining D_1. Section 2 of 05 also makes every H-fibre reduced
and irreducible.

Assi's Theorem 3.1 states that when the total finite Milnor number mu>0,
a one-place polynomial has at most two rational fibres. Thus k>=3 forces
mu=0, and Proposition 2.1 makes H a polynomial coordinate. This is a
classical classification consequence, not a new general JC2 exclusion.

If the D_i constitute the ENTIRE S_F of a Keller map, section 1 applies
and proves F is an automorphism. The same conclusion holds for k=2 in the
coordinate alternative of 05. In particular a hypothetical counterexample
whose complete nonproper divisor has at least two pairwise disjoint
A1-normalized components must have

    k=2, a noncoordinate common pencil, N>=1 nodes per fibre,
    and the single A_(2N), E6 or E8 configuration of 07.   (2)

Statement (2) uses the new author template theorem and awaits its independent
review. The k>=3 exclusion and coordinate-case consumer above do not depend
on the semistable sign or connectedness proof in 06--07.

## 3. Scope controls and primary imports

G=(x^2,y) shows why finite covering of general vertical lines does not force
degree one without the Keller-coordinate irreducibility argument. Its
Jacobian is 2x, not a unit, and general first-coordinate fibres disconnect.
G=(x,xy) shows why degree one is not enough without global etaleness in the
last step; its Jacobian is x and it contracts the line x=0.

Most importantly, none of the conclusions above applies merely because
TWO CHOSEN components are disjoint while other nonproper components remain.
Those other components may intersect every general vertical test line.
The whole-S_F hypothesis is explicitly required. Intersecting/cyclic unions
and the single irreducible nonordinary sector are not settled by this note.

Primary imports read:

* Stacks Lemma 33.8.6, https://stacks.math.columbia.edu/tag/0364,
  the generic-function-field criterion for geometric irreducibility;
* Stacks Lemma 37.27.5, https://stacks.math.columbia.edu/tag/0559,
  passage from geometric generic irreducibility to general closed fibres;
* Stacks section 37.43, https://stacks.math.columbia.edu/tag/02LQ,
  normalization form of Zariski's Main Theorem;
* Assi, arXiv:1206.6189v2, Proposition 2.1 and Theorem 3.1, already read
  and scoped in 05. The finiteness of the relative algebraic field and its
  curve normalization, and Riemann--Hurwitz, are classical foundations.

No new computation or independent review is claimed. This is the terminal
consumer for the coordinate alternative and a finite-component reduction,
not a replacement for the exact source marking still missing after (2).
