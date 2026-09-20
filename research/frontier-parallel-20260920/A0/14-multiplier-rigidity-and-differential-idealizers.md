# A0-14 — Multiplier rigidity and the full differential-operator stabilizer

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.**
Novelty: **NOVELTY-UNRESOLVED**. No CAS, gate or review receipt is claimed.

Initial live main: `0b29f37d47a931aa0812acb6a8a42151d15ba253`.
Pre-write main: `b74411c0caa3cbcff24e6d7a53426c8c452a13fa`.
The comparisons through `34f558c8cebfa23686dc34422cb7aed25b4bd343` add the
A0-11 independent review and other lanes; no A0-04/05 module is changed.
The new A0-11 review, including its Cohen--Macaulay finite-freeness repair,
was read. Section 9 below makes that repair explicit for A0-13 as well.
Only the authorized A0 scope is written.

## 0. Mechanism and exact advance

A candidate restricted primitive often starts by applying source coordinate
multiplication, source derivatives, or a source-radial contraction to the
trace-regular hull. The necessary preservation is not automatic. We prove
an intrinsic all-source theorem identifying EVERY polynomial differential
operator which preserves each relevant module. It recovers the target Weyl
algebra exactly, at all operator orders, without an assumed finite-generation
property of those modules.

This is a rigidity/no-go theorem for a class of annihilation proposals, not a
proof that the forbidden operations must preserve the modules. It leaves A0
open and states precisely where a radial-contraction closer would assume the
conclusion. The proof of multiplier rigidity does not use the new trace-image
theorem A0-13, IC modules, missing-curve classification, or holonomicity.

## 1. General trace-regular multiplier theorem

Let A=C[U,V], K=Frac(A), and L/K be ANY finite separable field extension of
degree mu. Extend partial_U,partial_V uniquely to L. Let W subset L be an
A-submodule with

    1 in W, partial_U W subset W, partial_V W subset W,
    Tr_(L/K)(W) subset A.                                    (1.1)

No finiteness of W over A or D_A is assumed. Define its multiplicative
stabilizer in the FIELD by

    R(W)={b in L : b W subset W}.

**Theorem MR.** For every W satisfying (1.1),

    R(W)=A.                                                  (MR)

In particular W itself need not be an algebra. The statement is global over
the whole affine target plane, not a claim about every localized target.

### Proof, step 1: prove finiteness of the correct object

R(W) is an A-subalgebra of L. If b belongs to R(W), then b^j belongs to W
for all j>=0 because 1 belongs to W. Hence Tr(b^j) is in A for j=1,...,mu.
Newton identities in characteristic zero place every coefficient of the
mu-dimensional characteristic polynomial of multiplication by b in A.
Thus b is integral over A. The integral closure S of A in L is finite over
A, so R(W) subset S. Because it is an A-submodule of the finite module S,
R(W) is FINITE over A. This does not make W finite over A.

For either extended target derivative delta and m in W,

    (delta b)m=delta(bm)-b delta(m) in W.

Thus delta R(W) subset R(W). We now have a finite differential A-subalgebra
R of a finite separable field extension. The next step shows R=A.

### Proof, step 2: finite differential algebras are locally free here

We give the needed finite-module argument explicitly. If a finite A-module M
has a connection for each target coordinate derivative, choose a finite free
presentation A^m --X--> A^n -> M ->0. Lift a fixed connection to A^n by
nabla=delta+C. Its kernel is preserved. On a chosen finite set of kernel
generators this gives a matrix B with

    delta X=X B-C X.                                        (1.2)

Differentiating a p-by-p minor, (1.2) expresses its derivative as a linear
combination of p-by-p minors: the XB contribution replaces columns, and
-CX replaces rows. Thus every Fitting ideal of M is stable under delta.
Do this for BOTH target derivatives.

The only ideals of C[U,V] stable under both partial derivatives are 0 and A:
a nonzero element of minimal total degree in such an ideal can be successively
differentiated to a nonzero constant. For M=R, let q be its generic rank.
Its Fitting ideals below q vanish after localization to K, hence are zero
already; Fitt_q(R) is nonzero and differential, hence A. The Fitting
criterion (or the following direct argument) makes R locally free of rank q.
Locally Fitt_q=A allows q generators. A surjection A_p^q->R_p has a kernel
of rank zero, and a rank-zero submodule of the torsion-free A_p^q is zero.
This proves freeness at every p. The rank is positive because A subset R.

### Proof, step 3: the discriminant is a differential ideal

Over a local free basis of R, trace of the finite algebra is the field trace
of Frac(R)/K. That field extension is separable. For either derivative the
Gram matrix G satisfies

    delta G=C_delta^t G+G C_delta,
    delta(det G)=2 tr(C_delta) det G.                         (1.3)

Indeed derivations extend uniquely through a separable field extension and
commute with field trace. The connection coefficients are regular in this
local basis since the connection preserves R_p. Hence the locally defined
discriminant ideal is globally stable under both target derivatives. It is
not the zero ideal, because the generic trace pairing is nondegenerate.
It must therefore be A. The finite locally free algebra R is etale by the
perfect-trace-pairing criterion.

A finite etale cover of complex affine space is trivial: its analytic map is
a finite proper local biholomorphism and hence a covering of the contractible
space C^2. The analytic sheets give algebraic sheets as well: every coordinate
of a finite algebra generating set is entire and satisfies a monic polynomial
with polynomial coefficients, so has polynomial growth by the root bound,
and Cauchy estimates make it polynomial. Thus the finite algebra is a product
of copies of A. R is a subring of a field, so it is a domain and there is only
one copy. Hence R=A, proving (MR).

No finite etale conclusion is drawn from a nonfinite W, a formal trace dual,
or a connection on the old quotient B/S. The ring R was separately proved
finite, locally free and generically separable before its discriminant was used.

## 2. Apply MR to the actual Keller hulls

Now fix ANY polynomial Keller pair in the ORIGINAL B=C[x,y]. Let S be the
actual finite normalizer, and use

    H=D_A S,
    Hsat={b in B : b/1 in H_(h) for every target height-one h}.

The Keller lifts preserve B, and trace commutes with them. Integral trace
and A-normality give

    1 in H subset Hsat, Tr(H)=Tr(Hsat)=A.

Both are D_A-submodules; differentiation preserves each target-local ring
A_(h), hence also the intersection defining Hsat. These facts are those of
A0-04/05 and follow directly from the displayed definitions. They require
no global IC extension or holonomicity.

Applying (MR) gives

    {b in B:bH subset H}=A,
    {b in B:bHsat subset Hsat}=A.                             (2.1)

The multiplier statement even holds with b allowed in L. It does not say
H=Hsat, or that the codifferent is stable under either derivation.

## 3. Trace-zero modules: a separate field-duality proof

For the same actual source put

    K0=ker(Tr:B->K), H0=H intersect K0, Hsat_0=Hsat intersect K0.

**Theorem ZM.** Their multiplicative stabilizers INSIDE B are all A.

First verify the source intersection B intersect K=A. If b=f/g in K, with
coprime f,g in A, and h is a prime factor of g, the nonconstant polynomial
h(P,Q) has a source divisor. Quasi-finiteness makes that divisor dominate
h=0. Its valuation is nonnegative on B, positive on h, and zero on every
other irreducible factor of fg. It would give b negative valuation, a
contradiction. Hence g is constant. This uses the original plane: its only
units are constants, and it is quasi-finite over A. No missing prime was
excluded.

If mu>1, the K-span of each of K0,H0,Hsat_0 is exactly ker(Tr:L->K).
Indeed S spans L over K, and s-Tr(s)/mu belongs to H0 for each s in S.
For b preserving any of these three modules, field linearity gives
Tr(bz)=0 for every z in ker Tr. Nondegeneracy of the field-trace pairing
identifies its orthogonal complement with K*1. Thus b belongs to K and,
since b belongs to B, the intersection just proved gives b in A.
Conversely A multiplies each module into itself. If mu=1, the same
intersection already gives B=A; the zero module then has stabilizer B=A.
This covers the zero-rank edge case rather than applying a nonzero-kernel
argument there.

The theorem does not claim that K0 is an ideal of B. It proves exactly why
that ideal-like interpretation is unavailable when A is proper in B.

## 4. All finite-order polynomial differential operators

Let D(B)=B<partial_x,partial_y>, and denote the embedded target Weyl algebra
by D_A=B's subalgebra generated by P,Q,D_U,D_V. For any of

    W=H, Hsat, K0, H0, Hsat_0

define the full differential stabilizer

    Stab_D(W)={T in D(B):T(W) subset W}.

**Theorem DI.** For every original polynomial Keller pair,

    Stab_D(W)=D_A                                             (DI)

for EACH of these five modules, at every finite differential order.

The Kelvin/Keller coframe gives a B-basis D_U,D_V of source derivations,
and these derivations commute. Thus every polynomial differential operator
has a unique finite normal form

    T=sum_(i,j) b_ij D_U^i D_V^j, b_ij in B.                  (4.1)

For completeness, spanning follows by replacing partial_x=P_x D_U+Q_x D_V
and partial_y=P_y D_U+Q_y D_V and moving coefficients left. Uniqueness follows
in the associated graded algebra: the two symbols are an invertible B-linear
change of the source cotangent variables because J=1, so their monomials are
a basis at each order. Subtract the top symbols and induct on order.

Let N be the largest i+j with a nonzero coefficient. Commutators with
multiplication by P and Q preserve W whenever T does, because W is an
A-module. With ad_P(T)=[T,P], ad_Q(T)=[T,Q], the N-fold commutator for i+j=N
is exactly

    ad_P^i ad_Q^j(T)=i!j! b_ij                               (4.2)

as a multiplication operator. Every other total-order-N monomial is killed
unless its exponents are precisely (i,j); lower-order terms are killed too.
Equations (2.1) and ZM show b_ij belongs to A. Subtract the total-order-N
part, which is now in D_A and preserves W, and repeat. All coefficients in
(4.1) lie in A. Thus T is in D_A. The reverse inclusion is the defining
D_A-stability of W. This proves (DI).

In particular, for a polynomial vector field Z on the source,

    Z(W) subset W
      iff Z(P),Z(Q) belong to A
      iff Z=a(P,Q)D_U+b(P,Q)D_V, a,b in C[U,V].              (4.3)

This is intrinsic target-algebra recovery from the source module. It uses
ordinary finite-order differential operators, not arbitrary C-linear maps
or an infinite-order integration operator.

## 5. The source radial contraction would already force the inverse

Let E=x partial_x+y partial_y be the ORIGINAL source Euler field. This is
not the target Euler lift P D_U+Q D_V from the B0 potential programme.

**Corollary RC.** If E preserves ANY one of the five modules W in Section 4,
then F is a polynomial automorphism. Conversely an automorphism satisfies
all those preservation conditions.

By (4.3), preservation gives E(A) subset A. Translate the target constants
so P(0)=Q(0)=0, without changing A. Since E has nonnegative integer spectrum
on B and finite spectrum on each polynomial, every homogeneous component
of P or Q is obtained from it by a finite polynomial in E (Lagrange spectral
projection). Thus their linear parts P_1,Q_1 belong to A. The Jacobian at
zero is 1, so these two linear forms span x,y, yielding x,y in A. Hence B=A.
For an explicit finite recipe, on degrees 1,...,D use

    pi_1(z)=product_(k=2)^D (z-k)/(1-k),

where D>=max(deg P,deg Q); it sends P to P_1 and Q to Q_1 after centering.
Applying E repeatedly to A stays within A, so this constructs actual target
polynomials representing those linear forms. Inverting their two-by-two
constant matrix gives polynomial expressions x=G_1(P,Q), y=G_2(P,Q).
Algebraic independence of P,Q then verifies P(G_1,G_2)=U and Q(G_1,G_2)=V
separately. Restore target translations to obtain all four inverse identities.

For an automorphism, H=Hsat=B=A and all trace-zero modules vanish, so all
preservation conditions hold.

Interior contraction by E on W-valued forms in the Keller coframe preserves
coefficients only if E(P)W and E(Q)W lie in W, as follows by applying it to
m dP and m dQ. By multiplier rigidity that condition is again E(P),E(Q) in A.
Thus the usual Cartan/radial contraction cannot be used on the restricted
complex by simply importing polynomial-plane exactness. Its required
coefficient preservation is already strong enough to imply invertibility.

We do NOT infer that every possible homotopy is a finite-order differential
operator. The ordinary radial integration includes an inverse Euler spectral
operator and is not covered by (DI) as a differential operator. A candidate
using nonlocal or infinite-order operations needs its OWN preservation
proof; it is neither rejected nor granted by (DI).

## 6. Exact controls

1. Tame factor h=t^e, e>=2: for
   W_e=C[[h]] plus sum_(r=1)^(e-1) C((h))t^r,
   multiplication by t fails. The element h^-2 t^(e-1) belongs to W_e,
   but its product by t is h^-1, outside W_e. This is a local module
   control, not a polynomial Keller source. At e=1, W_1=C[[h]] and
   multiplication by t=h is allowed. Test the e=1 branch separately.
2. A finite algebra with a connection need not be etale without generic
   separability/reducedness: A[epsilon]/(epsilon^2) with coordinatewise
   derivatives is a countercontrol. Its Gram determinant is identically
   zero. Section 1 requires a subalgebra of the separable field L.
3. A localized TARGET is not the whole target plane: over
   A_*=C[U,U^-1,V], the finite etale ring C[t,t^-1,V], t^e=U,
   is stable under partial_U=(e t^(e-1))^-1 partial_t. Its integral ring is
   its own multiplier ring, larger than A_*. The no-finite-cover step of MR
   would fail on this target. MR is not a local one-divisor assertion.
4. The localized exact-J=1 source U=t^2-t with inverse generators is not an
   original polynomial plane for RC: the coordinate polynomials and their
   finite nonnegative Euler spectrum used there are absent. MR itself is a
   field/module theorem and remains valid at its stated global-target scope.
5. F_m=(x,xy^m+y) is polynomial but non-Keller; its rational inverse-Jacobian
   lifts do not preserve the whole B, so DI's polynomial coframe hypothesis
   fails. It does not refute the abstract multiplier theorem or imply a
   new exclusion at its local etale chart. P=x+x^2y alone supplies no mate.
6. For a polynomial automorphism, A=B and DI reads Stab_D(B)=D(B), while
   the zero trace kernel also has stabilizer D(B)=D_A. No spurious proper
   stabilizer is claimed in degree one.

## 7. What the theorem does and does not remove

This classifies the permissible source multipliers and ALL finite-order
polynomial differential operations on the actual trace-restricted modules.
There is no longer an unspecified 'polynomial source operation preserves the
hull' adapter available to an annihilation argument: that adapter is now an
exact target-membership condition. In particular radial preservation would
supply all four inverse identities, but it has NOT been proved to occur.

No M1 valuation class was excluded by this argument. Both-polar, resonant,
negative-weight and unramified missing strata remain. No C0/E parent was
imported. A0 still requires a genuinely independent restricted primitive or
source-realization contradiction; the nonzero cohomology classes do not
conflict with the rigidity result.

## 8. Finite Luna obligations and classical sources

MR-L1 check Newton integrality with repeated/nonprimitive b and degree mu.
MR-L2 verify that it is R(W), not W, which is proved finite; verify derivative
closure via the Leibniz commutator.
MR-L3 reconstruct the lift (1.2), differentiation of minors and all Fitting
indices; test the nonreduced control and target localization control.
MR-L4 verify finite local freeness, trace discriminant stability and the
finite-etale-over-C^2 conclusion before using R being a domain.
ZM-L1 prove B intersect K=A using a retained source divisor and check both
mu=1 and mu>1 trace-kernel ranks.
DI-L1 check the Keller PBW normal form and the multi-commutator (4.2), including
lower-order terms, factorials and same-total-order terms.
RC-L1 reconstruct the finite source-Euler projection and all four inverse
identities; reject swapping source E for target P D_U+Q D_V.
SCOPE-L1 do not relabel an infinite-order integration operator finite-order,
and do not assert that any required preservation has been proved.

Primary HTML checked: Stacks 032L, finite separable normalization;
07Z6, Fitting presentation/base-change and local-generator criteria;
0BVH, finite locally free trace pairing and etaleness. Equations (1.2),
(1.3), multiplier recovery and the differential stabilizer are proved here.
URLs: https://stacks.math.columbia.edu/tag/032L ;
https://stacks.math.columbia.edu/tag/07Z6 ;
https://stacks.math.columbia.edu/tag/0BVH .
Bavula arXiv:2112.03177 was checked for prior-art context (abstract only in
this continuation); no holonomicity, cyclic-generator or numerical bound
from it is used. Search results do not establish novelty.

## 9. Explicit finite-freeness supplement to A0-13

The incoming independent A0-11 review requests a Cohen--Macaulay proof rather
than compressing finite A-reflexivity into a height-one sentence. The
following supplies that proof for I=p_E and S used in A0-13, independently
of MR/DI:
S is a normal surface, hence Cohen--Macaulay. A coherent rank-one reflexive
S-module I is depth two at every closed point. At a maximal target ideal m,
its two regular parameters are a system of parameters on each finite
normalizer local ring S_q above m; the quotient by m is zero-dimensional.
They are I_q-regular because I_q is maximal Cohen--Macaulay. Regularity at
all these localizations gives depth_A_m I_m=2. Auslander--Buchsbaum over the
regular two-dimensional A_m makes I_m projective/free. Thus I is finite
locally free over A, and Quillen--Suslin makes it free. The same argument
applies to S and to all signed divisorial I_D. This explicitly handles
codimension two and does not use local freeness in codimension one alone.
The trace dual is Hom_A(I,A), so is free of the same rank.

This is an upstream proof supplement, not an independent review or an A0
annihilation claim. No CAS, gate, Lean or independent review was executed.
