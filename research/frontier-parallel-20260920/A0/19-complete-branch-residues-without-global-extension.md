# A0-19 — Complete branch residues without a global extension theorem

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Historical novelty: **NOVELTY-UNRESOLVED**.

Initial live main: `cefdd4148f0bad3754df1905c4257dd896d2d8c6`.
Pre-write main, refreshed twice: `c35affeabd3b0a832988218fcc54fcff23fc28bc`.
The intervening comparison adds reviews, instruction edits and other lanes;
A0-04/05/10/15 are unchanged. The new A0-15 and A0-17 reviews, current
AGENTS, workflow and AC-P plan slice were read. Only the assigned A0 scope
is written. No execution, independent review, or terminal closure is claimed.

## 0. The new implication and its limit

A0-15 detects whether a primitive can have coefficients in the SCALAR trace
kernel K0. It does not decide membership in the smaller Hsat_0; same-image
missing components can have cancelling scalar traces. A0-07 proposed a full
geometric D-module realization, with separate global-extension dependencies.

Here we compute the ENTIRE H^2(Hsat_0) and a complete branchwise primitive
test using algebraic localization and elementary point-module calculations.
No global missing-curve realization, holonomicity theorem, IC comparison,
A1-normalization assertion, or exceptional-point extension is used. The
point quotient may have infinitely many support points. Finiteness of that
set, or finite generation over A, is NOT silently assumed.

This removes those dependencies for the full restricted-cohomology/test
statement. It does not force the already nonzero boundary class to vanish.
The next task remains an independent source-forcing theorem, not a second
proof that the boundary class has no restricted primitive.

## 1. Quantified source and theorem

Let P,Q in B=C[x,y] be ANY polynomial pair with J(P,Q)=1. Put

    A=C[P,Q]=C[U,V], K=Frac(A), L=Frac(B), mu=[L:K],
    S=the integral closure of A in L,
    D_U=Q_y partial_x-Q_x partial_y,
    D_V=-P_y partial_x+P_x partial_y,
    H=D_A S,
    Hsat={b in B : b/1 in H tensor_A A_(h) for every height-one h},
    Hsat_0=ker(Tr|Hsat), M=B/Hsat.

Use the ACTUAL finite S and open immersion Spec(B)->Spec(S). The elementary
open-source and tame-hull inputs are A0-04/05 at their reviewed scopes. The
relevant facts, including their application below, are reconstructed here.
No finite generation of Hsat or M over A or D_A is needed in this proof.

Let E_1,...,E_s be all missing height-one components, with target images
h_i=0, allowing several E_j over the same h_i. Put e_j=v_Ej(h_i),
k_j=C(E_j), k_i=C(V(h_i)), f_j=[k_j:k_i]. Let d be the product of the
DISTINCT h_i, or 1 when there are none.

For each h_i fix a transverse target coordinate v: use V if h_(i,U) is
nonzero modulo h_i, and U otherwise. In the first case the commuting local
coordinates are

    xi=h_(i,U)^(-1)D_U,
    eta=D_V-(h_(i,V)/h_(i,U))D_U;
    xi(h_i)=1, xi(v)=0, eta(h_i)=0, eta(v)=1.

Exchange U,V in the other case. These are regular-coefficient combinations
at the target DVR and act on the localized source modules.

**Theorem BR.** There are explicit residue isomorphisms

    H^1_dR(M) ~= C^s,
    H^2_dR(Hsat_0) ~= C^s.                                  (BR1)

The de Rham complexes are unshifted, with target degrees 0,1,2. A component
of the first isomorphism is the ordinary-sector normal residue at the
INDIVIDUAL E_j in the local module of Section 4. It is one constant per
actual E_j, not f_j or e_j f_j constants per component.

For c in Hsat_0 choose ANY polynomial one-form gamma with

    d gamma=c dP wedge dQ.

Reduce gamma modulo Hsat and take its individual normal residues. Denote
these numbers by R_j^full(c). They are constants in C and are independent
of the chosen polynomial primitive. The vector R^full induces the second
isomorphism in BR1. In particular,

    R^full(c)=0
      iff c=D_U b-D_V a for some a,b in Hsat_0.               (BR2)

The canonical radial primitive in A0-15 is one allowed choice; a polynomial
primitive need not itself be trace-zero or Hsat-valued.

This is a FULL criterion, not merely nonvanishing of the finite-frame
subspace. No assertion is made that R^full(c_full)=0: it is nonzero.

## 2. An elementary zero-dimensional module lemma, without finiteness

**Lemma Z.** Let N be any left D_A-module whose localization at the generic
point and at every height-one prime of A is zero. Then

    H^0_dR(N)=H^1_dR(N)=0.                                  (Z)

Its support can be an infinite set of closed points.

Proof. For each n in N, the cyclic A-module An is finite over A. Its support
contains no prime of height at most one. Hence it has finite length and
finite closed support. Primary decomposition and the Chinese remainder
theorem decompose n into its point-primary parts. These decompositions are
compatible as the cyclic submodule grows. Thus N is the INTERNAL DIRECT
SUM of its point-primary modules N_p; every element has only finitely many
nonzero components. Target derivatives preserve N_p: differentiating a
relation killed by m_p^k gives annihilation by m_p^(k+1).

Translate p to u=v=0. On N_p both u and v act locally nilpotently. The
relations [partial_u,u]=[partial_v,v]=1 and the other commutations give

    N_p=C[partial_u,partial_v] tensor_C W_p,
    W_p=ker(u) intersect ker(v).                            (2.1)

Here is a proof allowing arbitrary dimension of W_p. If u^(n+1)m=0, set
w_n=(-1)^n u^n m/n!, so u w_n=0. Subtract partial_u^n w_n from m; the
remaining element has smaller u-nilpotence order. Induction gives an
expansion in powers of partial_u with coefficients in ker u. Applying the
highest power of u proves uniqueness. Repeat with v on ker u. This proves
(2.1), with finite expansions for each individual element.

The de Rham complex becomes the cochain Koszul complex for multiplication
by the two variables partial_u,partial_v on their polynomial ring, tensored
with W_p. Its only cohomology is in degree two, where it equals W_p.
Direct sums preserve this calculation. This proves Z. In particular a
finite-support or holonomic hypothesis is unnecessary. QED.

## 3. Localize only after fixing the full missing set

Let Sigma=A minus the union of the finitely many ideals (h_i). It is a
multiplicative set. A_Sigma is semilocal of dimension one, with maximal
ideals (h_i). Indeed a prime disjoint from Sigma is contained in the finite
union of the (h_i), hence contained in one of them by prime avoidance.

First, every b in B has d^n b in S for some n. To see this, b is regular at
all retained normalization divisors. Its finitely many possible poles on
Spec(S) are therefore among the missing E_j. Multiplication by a sufficiently
large power of d, whose value at E_j is positive, removes all of them.
Normality of S gives d^n b in S. This is also valid without an assumption
about isolated boundary points. Consequently M is d-primary torsion and
B[1/d]=S[1/d]. At a height-one prime outside d, H_(h)=B_(h).

The natural map

    M -> M_Sigma                                             (3.1)

is injective. If a representative b in B maps to zero, some u in Sigma has
u b in Hsat. At every h_i this u is invertible, so b belongs to H_(h_i).
At every other height-one prime H_(h)=B_(h). The definition of Hsat now
puts b in Hsat, proving injectivity. No Nakayama or coherence argument is
involved.

Let Q=M_Sigma/M. Localization at every target height-one prime makes (3.1)
an isomorphism, and both sides are generically zero. Thus Q meets Lemma Z,
including when its closed support is infinite. The exact sequence of the
SAME differential modules gives

    H^1_dR(M) -> H^1_dR(M_Sigma) is an isomorphism.             (3.2)

Both H^0(Q) and H^1(Q) vanish; this proves surjectivity as well as injectivity.
A rational primitive does not simply get called polynomial: the vanishing
of this explicit cokernel's H^0 is what supplies descent in degree one.

By elementwise primary decomposition over the semilocal Dedekind ring,

    M_Sigma=direct_sum_i M_(h_i).                            (3.3)

Target derivatives preserve the primary summands. One can check (3.3) on
each element using annihilating powers of the pairwise comaximal h_i in
A_Sigma. It is an equality for modules, not a splitting of the original
source algebra into globally selected branches.

## 4. Compute every local two-direction complex exactly

Fix R=A_(h_i) and Rhat=k_i[[h_i]]. A0-05 proves the literal source identity
T_R=B tensor_A R=(S tensor_A R)[1/a], with a positive precisely at missing
primes. Completion has integral DVR factors on retained primes and full
fraction fields on missing primes. Retained factors have e=1 by Keller
etaleness. All primes and residue fields are those of the same L/K.

In a split tame factor h=t^e, write O=k'[[h]], F=k'((h)). A0-04's
calculation, reproduced by differentiating t^r, is

    D-span_O(k'[[t]])=O plus direct_sum_(1<=r<e) F t^r,
    xi^n t^r=product_(l=0)^(n-1)(r/e-l) h^-n t^r.             (4.1)

Every product on the right is nonzero for 1<=r<e. Thus a missing factor
contributes F/O and a retained one contributes zero. Tangential differentiation
preserves all these sectors and fixes t in the adapted coordinates.

Before splitting, the ordinary projection is normalized trace onto the
maximal unramified subextension k_j((h)) of the completed field of E_j.
It identifies that quotient, with BOTH derivations, with

    V_j=k_j((h))/k_j[[h]].                                   (4.2)

The normal derivative kills k_j and differentiates h. The tangential
derivative is the unique extension of d/dv to the ACTUAL finite field
extension k_j/C(v). These statements follow after the faithful finite
coefficient extension used for (4.1) and descend through normalized trace.
One does not choose independent arbitrary tangent actions on split factors.

Completion loses no part of this torsion module. For an h-primary R-module
N, the canonical map N->N tensor_R Rhat is an isomorphism as R-modules:
write N as the union of N[h^n] and use R/h^n=Rhat/h^n. It is compatible
with the continued derivations by the Leibniz rule and finite-jet truncation
(one may take an extra h-order before differentiating). This is tensor
extension, NOT the inverse-limit h-adic completion, which can be zero.
Also (Hsat)_(h)=H_(h), since H subset Hsat subset H_(h) at this prime.
Thus (4.2) computes the actual M_(h), not just an auxiliary module.

The change of coframe from dU,dV to dh,dv is invertible at R. The de Rham
complex on (4.2) is consequently the ordinary two-direction complex with
commuting xi,eta. Its first cohomology is exactly C:

Take a closed form A dh+B dv, so xi B=eta A. On V_j, xi has zero kernel
and its image is exactly the finite principal parts with zero h^-1 term.
Choose m with xi m=A-a(v)/h, where a(v) is the residue of A. Subtract dm.
The new form has normal coefficient a(v)/h. Closedness says that xi of its
tangent coefficient is eta(a)/h. The left side has zero h^-1 coefficient,
so eta(a)=0. Its tangent coefficient then belongs to ker xi and is zero.
The form is represented uniquely by

    a dh/h, with a in ker(eta:k_j->k_j)=C.                   (4.3)

For the last equality, if eta killed a transcendental element of the
one-variable function field k_j, it would kill its finite separable
extension k_j as well, contrary to eta(v)=1. Algebraic constants are C.
This proves H^1_dR(M_(h_i))=C^(number of actual E_j over h_i).
Residue degree f_j produces one connected function field k_j, not f_j
independent GLOBAL constants. Ramification e_j is absent from this count,
but present in the scalar trace weights below.

Together (3.2)-(4.3) prove the first isomorphism BR1. No upper-bound count
is being confused with existence: (3.2) proves that every tuple of constants
has a global closed representative in M.

## 5. Original-polynomial descent and the full primitive criterion

The target coframe dP,dQ identifies the complex on B with the polynomial
de Rham complex on A2. Thus H^1(B)=H^2(B)=0 by polynomial integration.
The exact sequence 0->Hsat->B->M->0 gives

    H^1_dR(M) ~= H^2_dR(Hsat).                              (5.1)

Trace(Hsat)=A: trace of H_(h) is A_(h) by the integral trace and derivative
identities, so normality of A gives the inclusion in A; normalized trace
of A is onto. Therefore

    Hsat=A direct_sum Hsat_0

as differential modules, with projection Tr/mu. Since H^2(A)=0, (5.1)
proves the second isomorphism BR1.

For c in Hsat_0, an ordinary polynomial primitive gamma exists; its image
in M is closed. Formula (4.3) computes the component residues of that class,
and so proves constancy and sufficiency in BR2. Different polynomial
primitives differ by df with f in B and have the same residues.

For an explicit descent description when all residues vanish, (3.2) and
(4.3) give an element of M whose differential equals gamma mod Hsat. Lift
that element to f in B. Then rho=gamma-df is Hsat-valued and d rho=c omega.
Its trace is a CLOSED POLYNOMIAL target one-form because Tr(c)=0. Write
Tr(rho)=dq with q in A by polynomial target integration. The form

    rho-(1/mu)d(q(P,Q))

has coefficients in Hsat_0 and is the required primitive. This proves the
stronger source adapter; zero scalar residue alone would not suffice.

## 6. Exact transfer to scalar trace and comparison with earlier classes

Our component residue is the coefficient of dh/h in the normalized ordinary
sector (4.2). On the scalar target trace this coefficient is multiplied by

    e_j Tr_(k_j/k_i).

Since the component residue of a CLOSED quotient form is a complex constant,
its scalar contribution is e_j f_j times that constant. Hence, under BR1
and A0-13's scalar description, the ENTIRE map

    H^2_dR(Hsat_0) -> H^2_dR(K0)

is the grouping map (a_j) |-> (sum_(j over h_i) e_j f_j a_j)_i. It is onto,
with kernel dimension s-r. This extends the previous calculation on the
finite-frame subspace to the entire restricted cohomology.

For A0-10's beta_(E_j)=alpha_(E_j)-alpha_0 the normalized residue is
-1/e_j at E_j and zero elsewhere. Thus the same map in THAT basis has
coefficients -f_j, agreeing with A0-11. There is no conflict between the
e f weights here and the f weights in the divisor-frame convention.

For the finite source-kernel beta_a in A0-11 the component residue is
ord_(h_i)(a). A reduced equation of the full missing image therefore has
residue one on every missing E_j. Its class is nonzero, exactly as before.
BR does not annihilate it. Nor does BR require A0-10 to prove the dimension
upper bound or surjectivity; the local module plus Lemma Z already do so.

## 7. Controls, review obligations, and remaining implication

Controls are mathematical checks, not claimed executions:

* E_h tensor C[v] has H^1=C, and E_h tensor C(v) also has H^1=C.
  Their quotient is supported at ALL closed v-values and is not generally
  finite length. Its lower de Rham groups vanish by Lemma Z. A proof that
  assumes a finite support set here is invalid.
* A direct sum of arbitrarily many point delta modules still has only
  degree-two cohomology. Use the explicit Koszul complex, not Nakayama.
* A ramified residue field k_j/C(v) of degree f contributes constants C,
  not C^f. Distinct missing E_j remain separate even at the same target h.
* The automorphism case has d=1 and M=0, so s=0 and BR is the zero-space
  statement. No lower-coordinate M1 range is invoked when mu=1.
* F_m=(x,xy^m+y) allows the local module test at u=0 but not the global
  polynomial Keller differential action. The global theorem is not applied
  to this non-Keller family.
* A localized exact-J=1 source can have nonzero H^1(B). The implication
  from H^1(M) to polynomial curvature nonvanishing/BR2 then changes. The
  two deleted same-image branches in A0-10 remain a binding control.
* P=x+x^2y alone has no supplied polynomial Keller mate and does not define
  these two-target differential modules.

Luna tasks: Z1 check the arbitrary-support primary direct sum and Weyl
Koszul calculation; L1 check the actual-source d-torsion, saturation injection
and exact localization quotient; L2 check both arrows of (3.2), not just
injectivity; N1 check completion as a tensor extension, e=1 branches,
coefficient-field descent and the two-direction coframe; N2 compute (4.3)
and distinguish f conjugates from one field's constants; P1 check the
polynomial lift and target trace correction; T1 check e f versus f weights
and the full s-r kernel. Review does not require a new IC or holonomicity
claim: importing one would obscure the bypass being tested.

The remaining red parent is unchanged: derive INDEPENDENT source-forced
vanishing of the particular all-missing residue vector, or a different
incompatibility. The vector is already known to be nonzero under the
hypothetical source. BR closes the complete-restricted-primitive test and
its global comparison dependency, not the terminal annihilation.

No CAS, Lean, repository gate, or independent model execution occurred.
The elementary module proofs above import no new deep literature theorem.
Existing source/open/tame inputs are A0-04/05 with their reviewed hypotheses;
source polynomial Poincare integration is supplied explicitly by A0-15.
