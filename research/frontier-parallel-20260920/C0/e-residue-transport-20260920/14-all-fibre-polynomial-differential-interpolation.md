# E continuation: all-fibre polynomial differential interpolation

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**. The ingredients are classical intersection theory and determinantal patching; no priority claim is made.

Initial main: `5f492a96c46eba7f53748b54c772381fedd54b7f`. Instruction/PLAN refresh: `a69a4520835239d35c057c83c70493df3d6ef717`. Pre-write main: `6764184ea45f967da10c0642bcb9bf19b614125d`. The final comparison added the critical-review dossier, not changes to the bounded source modules or their reviews. This file remains inside the original C0 write scope. No CAS, repository gate, Lean run or independent review is claimed.

## 0. Question and actual gain

Packet 12 constructs a bounded connection on a finite source module, but does not identify its correction map with an operator defined on the entire polynomial source. A possible next mechanism was to use the existence of such a local polynomial operator to obtain extra rigidity on the nonflat residue quotient.

We settle the extension question for EVERY finite saturated source module, including the FULL bounded module M_F, not just its already-solvable flat part. Every base-linear assignment has a finite-order polynomial differential realization, with a proved order bound and without introducing any parameter denominator. Consequently finite-order differential realizability by itself cannot distinguish the nonflat residue functional from an arbitrary assignment. The remaining strict bounded primitive problem is not solved by this theorem.

The all-fibre statement is stronger than generic-field differential interpolation: rank is checked at EVERY point of the original plane, including every exceptional P-value.

## 1. Quantified P-only theorem

Let S=C[x,y]. Let P be nonconstant, have no affine critical point, and have every closed fibre P=c irreducible. Put

    A0=C[P], k=C(P), D=-P_y*partial_x+P_x*partial_y.

Then D(P)=0 and D is nowhere zero on each smooth fibre. No polynomial mate is needed for this theorem. In the normalized Keller application D is exactly D_q.

Let M be a nonzero finite free A0-submodule of S satisfying base saturation:

    M = S intersect (k tensor_(A0) M) inside k tensor_(A0) S.     (1.1)

Equivalently, s(P)g in M, g in S, and s in C[t] nonzero imply g in M. Fix an A0-basis f_1,...,f_r. Set

    d_P=deg(P), d_M=max_i deg(f_i), N=d_P*d_M.                    (1.2)

**Theorem DI.** There exist polynomial coefficients b_ij in S, 1<=i<=r and 0<=j<=N, such that the operators

    L_i = sum_(j=0)^N b_ij D^j

satisfy

    L_i(f_l)=delta_il for every i,l.                              (DI1)

They commute with multiplication by P. Consequently EVERY A0-linear map

    A:M -> S

has an extension to an operator on the ENTIRE S of the form

    A_hat=sum_(j=0)^N a_j D^j, a_j in S,                          (DI2)
    A_hat|M=A, [A_hat,P]=0.

The same N works for every assignment of the target values A(f_i). No localization of the source or base is used. The zero module has the trivial statement with the zero operator.

## 2. Saturation prevents dependence on an exceptional fibre

For every c in C the natural map

    M/(P-c)M -> S/(P-c)S                                        (2.1)

is injective. Indeed, if f in M is (P-c)g for g in S, saturation puts g in M.

In particular the restrictions of f_1,...,f_r to P=c are C-linearly independent. To see this without invoking flatness, suppose sum_i lambda_i f_i=(P-c)g, with lambda_i in C. Saturation gives g=sum_i p_i(P)f_i. Independence over C[P] gives

    lambda_i=(t-c)p_i(t)

for each i. A constant divisible by t-c is zero, so all lambda_i vanish.

This is an all-closed-value assertion. A basis independent only over k need not satisfy it, and a common parameter factor in that basis cannot be ignored.

## 3. Uniform order of vanishing on an actual fibre

Fix z in A2 and c=P(z). Let f=sum_i lambda_i f_i be a nonzero C-linear combination. Section 2 shows f is not identically zero on P=c. Since P-c is irreducible, the two polynomials P-c and f have no common nonconstant factor.

If f is a nonzero constant its vanishing order is zero. Otherwise homogenize them using their ACTUAL degrees. Their projective plane curves have no common component. Bezout with local multiplicities gives

    ord_z(f|_(P=c)) = I_z(P-c,f) <= deg(P)*deg(f) <= N.          (3.1)

The first equality uses smoothness of the fibre at z. Intersections at infinity contribute nonnegative additional lengths; they are not discarded in obtaining this bound. No claim is made that all intersections are affine or transverse.

One elementary check of the degree bound is the Koszul Hilbert series for the two coprime homogeneous equations of degrees d_P and deg(f):

    (1-u^d_P)(1-u^deg(f))/(1-u)^3.

Its eventual Hilbert polynomial is the constant d_P*deg(f), the total length of their zero-dimensional projective intersection. Thus the bound applies to arbitrarily high local contact, not just to a count of distinct points.

On the completed smooth fibre at z choose a parameter w. The induced D has the form v(w)*d/dw with v(0)!=0. Therefore

    (D^j f)(z)=0 for j=0,...,n
       iff ord_z(f|_(P=c)) >= n+1.                              (3.2)

This follows from the triangular change between iterated D-derivatives and ordinary derivatives: its j-th diagonal coefficient is v(0)^j, which is nonzero. In characteristic zero the factorials are nonzero too. No global coordinate or polynomial slice for D is assumed here.

## 4. The jet matrix has a polynomial left inverse

Form the (N+1)-by-r matrix

    J_(j,i)=D^j f_i, 0<=j<=N.                                   (4.1)

It has column rank r at EVERY complex source point. Otherwise a nonzero vector (lambda_i) at that point would give a combination f with D^j f=0 there for all j<=N. This contradicts (3.1)--(3.2).

Let J_I be an r-by-r row submatrix and E_I its row-selection matrix, so J_I=E_I J. The maximal minors det(J_I) have no common zero in the original A2. Hilbert's Nullstellensatz gives polynomials u_I in S with

    sum_I u_I det(J_I)=1.                                      (4.2)

Define

    B=sum_I u_I adj(J_I) E_I.                                  (4.3)

Then B is an r-by-(N+1) polynomial matrix and

    B J = sum_I u_I det(J_I) I_r = I_r.                         (4.4)

The i-th row of B gives the coefficients b_ij in DI1. Since D(P)=0, each resulting L_i is C[P]-linear on the whole S. For an arbitrary A put g_i=A(f_i) and set

    A_hat=sum_i g_i L_i.

This proves DI2 and the entire theorem. The coefficients u_I need not have small degree; no unproved coefficient-degree bound is asserted. Equation (4.2), once explicitly supplied, is a finite polynomial certificate that can be checked independently.

## 5. Exact order criterion and sharpness

For any n>=0 replace N by n in (4.1). The following are equivalent:

(a) Every C[P]-linear map M->S has a realization sum_(j=0)^n a_j D^j with a_j in S.
(b) J_n has a polynomial left inverse.
(c) Its maximal minors generate the unit ideal in S.
(d) At each source point z, no nonzero constant combination of the specialized basis has order of vanishing greater than n on the fibre through z.

The proof is Sections 3--4; (a)=>(b) follows by requesting each coordinate functional f_l->delta_il. Hence N in Theorem DI is a guaranteed bound, not a claim that it is always minimal.

It is sharp in general even on a Keller automorphism. Take P=x, Q=y and

    M=C[x]*{1,y,...,y^d}.

The coefficient-at-y^0 map is realized by

    E_d=sum_(j=0)^d (-y)^j/j! * partial_y^j.                     (5.1)

For y^l, l<=d, the binomial identity gives E_d(y^l)=delta_l0. No operator of order less than d can realize this map: at a point y=a!=0, the polynomial (y-a)^d has all derivatives through order d-1 zero, but its coefficient-at-y^0 is (-a)^d!=0. Here d_P*d_M=d, so the upper bound is attained.

In particular arbitrary polynomial differential realization does NOT imply order one, a derivation, or a geometric horizontal lift. Even the actual plane automorphism control already separates those assertions.

## 6. Both source hypotheses are necessary

### 6.1 Saturation, on an actual Keller automorphism

Take P=x,Q=y and M=C[x]*1 + C[x]*(xy). It is free but not saturated. The assignment

    A(1)=0, A(xy)=1

cannot be realized by ANY operator with polynomial coefficients commuting with x: such an operator sends xy to x times its value on y, hence to a multiple of x. A generic 1/x coefficient would conceal precisely this failure at P=0. This control proves why (1.1) is load-bearing.

### 6.2 All-fibre irreducibility, even with a polynomial submersion

Take

    P=x+x^2*y,
    D=-x^2*partial_x+(1+2xy)*partial_y,
    M=C[P]*1+C[P]*x.

The gradient of P is nowhere zero. M is saturated: for a graded monomial order LM(P)=x^2 y, and the monomials not divisible by x^2 y form a C[P]-basis of S by leading-monomial division; 1 and x are two of these basis monomials. Thus M is a direct summand.

But P=0 is reducible. Its component x=0 is D-invariant, and every D^j(x) is divisible by x. Therefore no polynomial relative differential operator can realize A(1)=0,A(x)=1. Saturation on the whole fibre is not independence on each of its components. This is a non-Keller P-only countercontrol; no mate or inverse is claimed.

## 7. Exact E source adapters, including the nonzero-residue quotient

For the actual reduced Keller source use D=D_q. Every lattice S intersect V0, where V0 is a finite-dimensional k-subspace of the actual generic source ring, is base-saturated. Packet 03 proves finite freeness for these lattices. Thus Theorem DI applies to M_F, M_A, M_B, M_* and any other specified finite source subspace without adding a source-to-chart hypothesis.

In particular take the FULL M_F, including directions outside K_flat. The k-linear distinguished functional Lambda has rational values on its finite polynomial basis. Choose ONE nonzero s(t) clearing only those finitely many scalar denominators. Then

    ell=s(P)*Lambda : M_F -> C[P]

is C[P]-linear and has a global polynomial differential representative

    L_ell=sum_(j=0)^N b_j(x,y)D_q^j,
    L_ell(f)=s(P)*Lambda(f) for EVERY f in M_F.                   (7.1)

The representative exists equally for a zero or a nonzero functional. Thus polynomial differential representability of the forbidden-moment scalar is NOT a source-forcing vanishing theorem. The image condition L_ell(M_F) subset C[P] is on this module only, not on all S.

For the already-constructed maximal bounded connection in packet 12, its polynomial correction map A:M_*->M_A has an extension A_hat from DI2. Define on ALL S

    T_hat=h(P)D0-D_q o A_hat.                                   (7.2)

Then T_hat restricts to the packet-12 bounded connection, has order at most N+1, preserves M_*, and satisfies the exact global commutator

    [T_hat,P]=h(P).                                             (7.3)

No additional zero of h and no new base denominator is introduced by this extension. This is stronger than a connection defined only by a module matrix, but it remains a higher-order operator and does not enlarge the bounded residue domain.

## 8. What still has to be forced

This theorem removes the module-map-to-polynomial-differential-operator extension gap. It does NOT solve

    D0 f=g+D_q a,  g in Fcal, a in Acal

for a nonflat residue direction. That equation retains the reviewed necessary condition Lambda(f)=0. A finite-order realization of a functional or of an existing bounded connection is not a primitive for that functional's nonzero class.

The next precise attempt is whether a differential extension can be altered, without changing its prescribed values, to lie in the LEFT image D_q*D_rel. Formal adjunction tests that divisibility. It is not automatic from (4.2); the following packet investigates this changed requirement rather than re-proving interpolation.

## 9. Primary inputs and finite review obligations

Theorem DI is proved above. Classical inputs inspected in this continuation:

* Hilmar--Smyth, Euclid meets Bezout: Intersecting algebraic plane curves with the Euclidean algorithm, arXiv:0907.0361v1 (2 July 2009), Theorem 1 and the local-intersection discussion; primary HTML https://arxiv.org/html/0907.0361. Used only for the intersection-length bound, with coprimality and smoothness checked in Section 3. The Hilbert-series check is also supplied.
* Stacks Project, Theorem 10.34.1, tag 00FV, https://stacks.math.columbia.edu/tag/00FV. Used for maximal minors over the original complex affine plane, not for a source-completeness inference.

The general literature on differential operators on affine curves is adjacent background; no uninspected density theorem is imported and no historical novelty is asserted.

Luna should check: fibre specialization from saturation; the irreducible/smooth fibre use; local multiplicity versus derivative order; the maximal-minor Bezout certificate and matrix orientation; sharpness of (5.1); both failure controls; and the distinction between a global differential operator and a derivation or a bounded primitive. A finite replay may use P=x,Q=y and P=x+y^2,Q=y with M spanned by powers of Q. Such a replay is not claimed here and cannot replace the all-fibre proof.

No shared PLAN, graph or ledger is modified. A proposed integration entry should retain AUTHOR-PROOF until a fresh review covers this statement and its application.