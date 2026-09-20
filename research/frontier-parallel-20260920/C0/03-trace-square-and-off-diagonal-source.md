# C0: trace-square saturation and the actual off-diagonal source

20 September 2026. **AUTHOR-PROOF, dependent on author packet 02; fresh independent Luna review required.** No CAS, gate or Lean execution is claimed. Authoring route: GPT-6 Astra Pro.

Frozen upstream C0 packet 02: commit `a9a62c0438e5736c318b19b1ee633c160c79ae9a`, blob `444113d39f2a532242f9415acef31b7a68aa64b0`. Pre-write main: `33a38cdbc37166321b371a668c277231a94923b1`. The comparison added D0/E-SPECIAL reviews and shared graph/ledger integration, without changing the two C0 packets or their mathematical source notes. No Path-E conclusion is consumed.

## 1. Statement: polynomial multiplication changes the answer

Use the exact notation of packet 02: the original polynomial Keller source S=C[x,y], target R=C[P,Q], field degree mu, one finite normalization, complete exact missing image D=(d), and T=Tr(S) subset R[1/d]. All tensor products below are over R unless specified otherwise.

Define the R-span of products, without pretending T is a ring:

    T*T = {finite sums of a_i b_i : a_i,b_i in T}.

**Theorem P1 (trace-square saturation).** For every polynomial Keller map,

    T*T = R[1/d].                                      (P1)

Only TWO trace factors are required in each summand. The scalar trace image T itself can be strictly smaller than the target localization.

Now form the literal same-map fiber product

    Z=U x_Y U,
    C=Gamma(Z,O)=S tensor_R S
     = C[x,y,x',y']/(P(x,y)-P(x',y'),Q(x,y)-Q(x',y')).

Its diagonal is open and closed, and write Z_off for its complete off-diagonal complement. No connected component, orbit of ordered sheets or infinity branch of this fiber product is discarded. Let C_off=Gamma(Z_off,O).

**Theorem P2 (off-diagonal trace and cohomology).** If mu>1, the field-algebra trace of the actual generically finite map Z_off->Y has image

    Tr_off(C_off)=R[1/d].                              (P2)

Here trace means the sum over ALL generic field factors of C_off. In particular it induces a surjection

    H^2_dR(Z_off) -> H^2_dR(Y minus D).                 (P3)

Combining packet 02 with (P3) gives

    dim H^2_dR(Z_off) >= sum_(p finite) (r_p-1),         (P4)

where r_p counts every analytic branch of the complete reduced D at p. Whenever the actual nonproper curve has a finite multibranch point, the right side is positive.

This is a source-labelled cohomology requirement on a precisely defined algebraic surface derived from the ORIGINAL source. It is NOT a claim that Z_off is A2, or that its second cohomology should vanish. Proving the needed polynomial-realization contradiction is still open; Sections 6--7 isolate it.

## 2. A two-dimensional localization lemma

Fix an analytic local target ring O=C{u,v} and distinct irreducible curve germs f_1,...,f_s through the origin. Put f=product f_i and

    H=sum_i O[1/f_i],

with H=O when s=0. Then

    H*H=O[1/f].                                        (2.1)

For s<=2 this is immediate. For three distinct branches a,b,c, and any positive exponents i,j,k, the ideal (a^i,b^j) is maximal-ideal-primary: a and b have no common height-one prime in the regular local surface. Hence for some M>=1 there are A,B in O with

    c^M=A a^i+B b^j.

Therefore

    1/(a^i b^j c^k)
      = A/(b^j c^(k+M)) + B/(a^i c^(k+M)).             (2.2)

A numerator can be carried through the same identity. Applying (2.2) to any three factors of a denominator, and retaining the others, reduces the number of distinct denominator factors in each summand. Induction reduces every element of O[1/f] to a sum of fractions with at most two branch factors. Each is a product of two elements of H, proving (2.1).

No transverse-intersection or ordinary-node assumption was used. In particular tangent branches and singular irreducible branches remain in the calculation. Higher powers of a denominator are allowed and explicitly retained; the statement is not a bounded-jet truncation.

## 3. Proof of P1 on the actual source

By packet 02, T/R is the minimal intersection-homology module of D. At a fixed finite target point, factor its reduced analytic equation into its COMPLETE irreducible analytic branches f_1,...,f_s. The normalization of each individual branch germ is a disk and maps homeomorphically onto that unibranch germ. Consequently its constant perverse sheaf is its intersection complex. Equivalently, the local intersection module of f_i is all O[1/f_i]/O.

The minimal module of the whole germ is the direct sum of these branch intersection modules embedded in local cohomology. Taking its inverse image above O gives the exact analytic-local formula

    T_an = sum_i O[1/f_i].                             (3.1)

This does not identify different branches globally; it is the local decomposition of the SAME globally defined module T. The all-branch quotient formula in packet 02 is another way to verify it.

Apply (2.1) to (3.1). It shows that the image of the multiplication map T tensor_R T -> R[1/d], after every analytic local base change, is all of the target localization. Flat base change preserves this image, and faithful flatness detects the vanishing of its cokernel. Membership in an R-module is local on Spec(R), so its global image is R[1/d]. This proves (P1).

The argument supplies global polynomial pairs producing any prescribed numerator/denominator trace sum, because T was defined as the actual trace image of S. It supplies existence, not a degree bound for those polynomial preimages.

## 4. A polynomial diagonal separator on the literal fiber product

There is an explicit separator, with no projective extension or branch selection. Put xi=x-x', eta=y-y', and define polynomial divided differences

    A_P=(P(x,y)-P(x',y))/(x-x'),
    B_P=(P(x',y)-P(x',y'))/(y-y'),

and A_Q,B_Q in the same way. The displayed quotients are POLYNOMIALS, including at xi=0 or eta=0. Put

    M=[[A_P,B_P],[A_Q,B_Q]], b=det(M).

In C the equations of the fiber product give M*(xi,eta)^t=0. Multiplication by adj(M) gives b*xi=b*eta=0. On the diagonal b=J(P,Q)=kappa, so b-kappa belongs to (xi,eta). Consequently

    b*(b-kappa)=0,
    e=b/kappa satisfies e^2=e,
    e*xi=e*eta=0.                                    (4.1)

The multiplication map C->S sends e to one. The map S->eC, s |-> e(s tensor 1), is inverse to the multiplication map restricted to eC: because e*xi=e*eta=0, both coordinate copies agree on eC. Therefore

    C = eC direct_product (1-e)C,
    eC ~= S,
    C_off=(1-e)C.                                    (4.2)

For a geometric point with unequal coordinate pairs, the nonzero difference vector lies in the kernel of M, hence b=0; thus (1-e) selects precisely the off-diagonal locus. This also follows from the etale diagonal being open and closed. The explicit algebra proves the splitting without relying on geometric points or assuming a favorable compactification.

The construction depends only on the original polynomial pair. Different telescoping conventions give the same idempotent because it is the unique diagonal projector. Over a generic target point it is one on pairs (i,i) and zero on every ordered pair (i,j) with i!=j. Simultaneous sheet transport preserves it; it does not select one preferred sheet.

## 5. Trace identity, all ordered sheets, and proof of P2--P4

At the generic point C_K=L tensor_K L is a finite product of separable fields. Its trace on a pure tensor is

    Tr_total(a tensor b)=Tr(a)*Tr(b).

The diagonal summand has trace Tr(ab). Hence the exact OFF-DIAGONAL formula is

    Tr_off((1-e)*(a tensor b))
       = Tr(a)*Tr(b)-Tr(ab).                           (5.1)

All generic factors occur on both sides. In sheet notation this is the sum over every ordered pair of distinct sheets; it remains valid under every simultaneous monodromy permutation. It is not a relation obtained by killing a selected meridian.

Set b=1. Since Tr(1)=mu,

    Tr_off((1-e)*(a tensor 1))=(mu-1)*Tr(a).            (5.2)

For mu>1 this puts T inside Tr_off(C_off). Formula (5.1) then puts every product Tr(a)Tr(b) in the off-diagonal trace image. By (P1) this image contains R[1/d]. Conversely it is contained there, since Z_off is finite etale over Y minus D. Thus equality (P2) follows.

The source Z_off is smooth affine: each projection Z->U is a base change of the etale F, and an open-and-closed component of a smooth affine scheme is smooth affine. Its morphism to Y is etale, so the target frame dU,dV is a basis for its differentials. The derivations on C are the diagonal Leibniz lifts

    nabla_U(a tensor b)=D_U(a) tensor b+a tensor D_U(b),

and similarly for V. They respect the balanced tensor relations. Every derivation kills an idempotent, so they preserve C_off. Trace commutes with these derivatives.

Equation (P2) therefore gives a surjection of the top coefficient spaces of the two de Rham complexes. Every target top form has a source top-form preimage, and an exact source form traces to an exact target form. Right exactness of the top-degree quotient proves (P3).

Packet 02 proves that, for the actual polynomial Keller source,

    H^2_dR(Y minus D) ~= direct_sum_p C^(r_p-1).

This proves (P4), including all finite singularities and their full branch count. These are actual algebraic de Rham groups, not numerical classes attached to an anonymous cover.

## 6. What has changed in the C0 mechanism

A single scalar polynomial trace has zero target H^2 class. Packet 02 proves this globally. Nevertheless products of TWO traces span the entire target localization. The missing point classes are therefore not absent from the algebraic data: they reappear exactly through the off-diagonal term of the same-map tensor square.

The relation

    Tr(a)*Tr(b) = Tr(ab)
      + Tr_off((1-e)*(a tensor b))                    (6.1)

keeps diagonal, cross-sheet and source-polynomial terms on ONE derived object. It prevents the earlier invalid step of treating Tr(S) as an algebra. At a node the one-axis poles lie in T, while their mixed product is an off-diagonal, not a diagonal, trace contribution.

The finite-cycle input in the repository supplies an actual finite multibranch point for a hypothetical noninvertible Keller source. Read source: `frontier-survivor-gluing-20260919/04-finite-cycle-and-stabilizer-rigidity.md`, with its scoped review 134. Its primary Chau ingredient was checked in the author text `arXiv:math/0408048v1`, Introduction, Corollary 3, Section 2(ii) and the final remark of Section 3: the exceptional set equals the nonproper set for a Keller map and cannot be simply connected; no line component is allowed. The published journal date is 2003, while the arXiv version is posted 3 August 2004. The complete finite-cycle consumer also retains the repository's disconnected-curve adapter; this packet does not replace it by an argument about one selected component.

Thus, conditional only on the already scoped finite-cycle adapter and author packet 02, a hypothetical noninvertible polynomial Keller map must have

    H^2_dR(Z_off) != 0.                                (6.2)

This is a universal polynomial-realization requirement for its literal off-diagonal fiber product. It is not yet a contradiction: Z_off is not the original plane U, and H^2(U)=0 says nothing automatic about H^2(Z_off).

There is also an exact scalar consumer. Since T contains one,

    T is a subring of R[1/d]  <=>  T=R[1/d],

by (P1). By packet 02 this is equivalent to the absence of finite multibranch points of D. With the complete finite-cycle consumer, a polynomial Keller map with multiplicatively closed trace image is therefore an automorphism. Multiplicative closure itself is NOT proved; it is a precisely isolated possible closer, not a new assumption attached to all polynomial sources.

## 7. A proposed contraction fails at an exact nonproper limit

The most tempting way to annihilate (6.2) is to contract an off-diagonal pair onto the diagonal. The polynomial deformation makes its failure explicit.

Introduce h and w=(xi,eta), put z=(x,y), and define the polynomial pair

    G_h(z,w)=(F(z+h*w)-F(z))/h,

where the difference is divided as a polynomial, so h=0 is included. Let W be its zero scheme. Its Jacobian in w is

    partial G_h/partial w = JF(z+h*w),

with determinant kappa even at h=0. Thus W->A^3_(z,h) is etale. The locus w=0 is an open-and-closed diagonal component; the divided-difference idempotent construction above applies again.

At h=0, G_0=JF(z)w and the only solution is w=0. Hence h has no zero on the off-diagonal component W_off and is a unit there. Over h!=0 the coordinate change

    (z,w,h) |-> (z,z+h*w,h)

identifies W_off with Z_off times G_m. Therefore the off-diagonal part does NOT reach the diagonal at h=0. It escapes the family at infinity. The apparent polynomial contraction supplies no homotopy killing H^2(Z_off).

This failure is not blamed on a chosen local chart. It is an exact global statement for the same polynomial equations. In particular the total Euler characteristic of this deformation cannot resolve the problem: the factor G_m has Euler characteristic zero. No properness, absence of escaping components, or extension at h=0 may be inserted into this argument.

## 8. First remaining gap and controls

The new object is not merely a passport: (4.1), (5.1) and (P2) are actual polynomial/trace identities, and (P3) is a surjective source-labelled transport theorem. The next polynomial-realization condition must rule out its nonzero trace-visible H^2 on Z_off, or force multiplication closure of T, using a feature of the complete original polynomial source which the proof has not already consumed.

Possible formulations of the EXACT unproved step are:

    actual polynomial Keller equations and their full retained/infinity data
      -> the map H^2_dR(Z_off)->H^2_dR(Y minus D) is zero;

or the stronger assertion H^2_dR(Z_off)=0. Either would contradict the proven surjectivity when D has the required multibranch point. Neither follows from smoothness, affine complete-intersection equations, the diagonal projector, or the displayed deformation. We do not assert either.

Controls:

* Automorphism: mu=1 and Z_off is empty; (P2) is deliberately restricted to mu>1. D is empty and (P1) reduces to R*R=R.
* Opposite cyclic node factors: mixed poles are cross-sheet contributions. They survive (P1)--(6.1), rather than incorrectly becoming diagonal traces.
* Localized cusp and quartic two-section sources: their nonconstant units / nonzero H^1 invalidate the polynomial-plane kernel-class conclusion of packet 02; the tensor diagonal and trace identity, being more general etale algebra, do not exclude them.
* Kulikov: H^2 of the original source is already nonzero. Its control is not forced into the polynomial-plane trace-minimality theorem. Nothing here uses factoriality, units or simple connectivity as a replacement for A2.
* The abstract S_(2e) control acts on all ordered sheet pairs and preserves equality versus inequality of the labels. The diagonal projector and (5.1) do not force its cyclic-kernel image to be abelian or intransitive.
* Singular finite endpoints are included through all analytic factors in (3.1); infinity is neither removed nor declared harmless. Section 7 displays the precise place where a naive infinity omission would create a false proof.

## 9. Finite Luna obligations

P-L1: check packet 02 first, especially its minimal-module identification and the direction of its point quotient. This packet is not independently valid merely because its tensor identities are elementary.

P-L2: prove the complete-branch local formula (3.1), including singular unibranch factors, and the two-factor reduction (2.2). Reject any proof that assumes transverse branches or silently bounds denominator orders.

P-L3: check faithful-flat descent of the multiplication IMAGE, not just of individual chosen products. No finite generation of T over R is assumed.

P-L4: symbolically verify the divided-difference relations b*xi=b*eta=0, b(b-kappa)=0 and the exact decomposition eC=S. This is an all-degree algebraic proof obligation; bounded examples alone are insufficient.

P-L5: check generic finite-algebra trace on ALL off-diagonal components, the coefficient mu-1 in (5.2), and the surjective top-degree de Rham map. Keep mu distinct from the number of missing components.

P-L6: check the deformation at h=0, the claim h is a unit on W_off, and the precise escape-to-infinity defect. This is the negative control against promoting (P3) to a contradiction.

Proposed evidence classification: AUTHOR-PROOF, with dependencies on C0 packet 02 and the separately scoped finite-cycle consumer only for positivity. C0, the R25 same-map infinity relation, and the original-source SC-4 contradiction remain OPEN. No shared dashboard was edited and no nonzero class on Z_off was relabelled as a class on U=A2.
