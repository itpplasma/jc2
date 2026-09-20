# E-GENERIC 05: the pole line bundle, a source Picard class, and a ramification-only consumer

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
Pre-write/dependency snapshot: `45ecd6a0f16987a17cfbb1cf60d3b07bb05dcdf9`. Its PLAN changes and E symmetry scope were read. They do not alter note 04, committed at `1301534c0c05c21ef4069a14b618a2baed319dfa`, blob `c3a9532cd62911192fdb225d78e9eeebf82353af`.
No CAS, gate, independent review or Lean execution is claimed. This file does not promote a canonical red parent.

## 1. A different, weaker sufficient target

Let k=C(t) be relatively algebraically closed in the ORIGINAL rational field L=C(x,y). Let C/k be its smooth projective geometrically integral curve, U an affine open with O(U)*=k*, and assume g(C)>=2. Suppose q is a nonconstant regular function on U with dq nowhere zero there. Put

    E=the full pole divisor of q, mu=deg E=deg(q),
    K_q=div(dq), R_q=K_q+2E.                            (1.1)

R_q is the COMPLETE ramification divisor of q:C->P1. At a finite point q=alpha+unit*z^e its coefficient is e-1; at a pole of order m its coefficient is m-1. Both E and K_q are supported on the full boundary S=C minus U by the hypotheses.

The actual reduced polynomial Keller source satisfies precisely these hypotheses: take t=P, U=Spec((C[P] minus {0})^(-1)C[x,y]), q=Q. The original coframe gives Omega_(U/k)=O(U)dQ, and the irreducible-fiber UFD calculation gives O(U)*=k*. The source and target reduction are those of note 04; no auxiliary localization is substituted.

**Theorem PI (polarized isotriviality obstruction).** The pair

    (C, O_C(E))

cannot become a constant complex polarized curve after any finite separable extension of k. Constancy means an isomorphism C_K~=C0_K which takes O(E)_K to a line bundle L0 defined on C0 over C. The support of E is NOT required to become constant.

**Theorem PC (connection consumer).** There cannot simultaneously exist a regular semilinear lift V of d/dt on all of C and a regular V-connection on O_C(E). A V-connection is an additive operator on sections satisfying

    nabla(f s)=V(f)s+f nabla(s).                          (1.2)

It is only a connection in the horizontal V direction, not a full absolute connection on a positive-degree line bundle.

**Corollary RC (ramification-only consumer).** There is no regular lift V on all of C preserving the support of R_q. Unramified finite omissions and simple poles of q need not be preserved. This includes the case when the whole ramification support is ONE closed k-orbit; the two-orbit theorem alone did not cover that case.

None of these statements constructs V or proves a source-induced vanishing. They replace the full pointed-lift sufficient hypothesis by strictly fewer conditions. The main new class is the pole-line-bundle obstruction computed below.

## 2. One explicit original-source divisor has infinite order

Define

    D=(2g-2)E-mu K_q.                                  (2.1)

It has degree zero. Its coefficient at a q-pole a of order m is

    (2g-2)m+mu(m+1)>0,

so D is nonzero. It is supported on the original boundary, since dq is an affine coframe. If nD=div(f) for n>0, f has no zero or pole on U. Thus f is an actual unit of O(U), hence belongs to k*, whose divisor on C is zero. Therefore

    [D] has infinite order in Pic(C).                    (2.2)

This is where both original-source units and the nowhere-zero affine differential enter. Without the coframe, K_q can have an interior zero and this unit argument cannot be used. It is not enough that q be regular or that the compact generic curve be isotrivial.

## 3. Polarized isotriviality makes the same class torsion

Assume the constant polarized presentation in PI exists. Enlarge the coefficient extension to finite Galois K/k. As proved in note 04, genus at least two makes Aut(C0) finite and constant; the descent cocycle has finite image H in Aut_C(C0). Rationality of the ORIGINAL L implies

    C(C0)^H subset C(x,y),    C0/H~=P1.                  (3.1)

The proof is the restriction of the associated rational map from A2 to a suitable line and Riemann--Hurwitz, not a rationality claim about an arbitrary base change.

The constant line-bundle class [L0] is H-invariant: this follows by transporting the actual descent of O(E). The canonical class is also H-invariant. Consequently the degree-zero class

    T0=L0^(2g-2) tensor omega_C0^(-mu)                   (3.2)

is H-invariant.

Here is the elementary norm argument, including the distinction between invariant classes and linearized bundles. Represent T0 by a divisor A0 on the complex curve C0. If pi:C0->Y=C0/H, then

    pi^* pi_* A0 = sum_(h in H) h A0.

At each complex point this identity counts its stabilizer as the ramification multiplicity, so it also holds at quotient branch points. Since deg A0=0 and Y=P1, pi_* A0 is principal. H-invariance of the CLASS makes the right side linearly equivalent to |H| A0. Thus T0^|H| is trivial. No choice of H-linearization of L0 is needed.

After transfer back to C_K, this says |H| D_K is principal. Choose a rational function f with that divisor and take its field norm from K(C) to L. Geometric integrality gives [K(C):L]=[K:k], and the coefficient extension splits points without changing their valuations. Therefore

    div_C Norm(f) = |H| [K:k] D.                         (3.3)

This is a nonzero positive multiple of D. It contradicts (2.2), proving PI. All norm and divisor statements are on the same actual field extension. The finite-field norm is not being used to assert descent of an unrelated local primitive.

## 4. A regular horizontal connection gives the polarized constant presentation

Suppose V and nabla as in PC exist. Apply note 04's unpointed compact-flow and algebraization argument to V. After a finite extension K0/k, the curve becomes C0 over K0. The transported V is the coefficientwise extension of d/dt: its difference from that extension is a global K0-linear vector field on C0, which is zero because H0(T_C0)=0.

Spread this presentation and O(E) over an open smooth base curve T with field K0. Shrink T to remove the finitely many coefficient poles of the connection and the zeros/poles of the extended base derivation. The connection is a fiber-linear horizontal differential operator on the line bundle over C0 times T. Locally its coefficients are holomorphic; compactness of C0 and a finite trivializing cover give a common time disk on which its linear ordinary differential equations integrate. Transition compatibility in (1.2) glues these maps. Hence the line bundles on neighboring compact fibers are holomorphically isomorphic. These isomorphisms are algebraic by the projective coherent-sheaf comparison theorem.

For clarity, algebraization of the line-bundle CLASS does not require a finite automorphism group of a line bundle. Choose one complex fiber L0. The family N=L tensor L0^(-1) has degree zero on every C0-fiber. A degree-zero line bundle has a nonzero section if and only if it is trivial. Proper flat cohomology gives upper semicontinuity of h0(N_b). Its closed locus h0>=1 contains the analytic disk, hence is all of the irreducible algebraic base curve. Thus h0(N_generic)>=1 and N_generic is trivial. We obtain

    O(E)_K0 ~= (L0)_K0.

One can check the semicontinuity step directly from the finite complex of finite projective modules supplied by Stacks 30.22.1--2: on an affine base, dimensions of its cohomology are upper semicontinuous by matrix ranks. The line bundle is flat over this base because the family is smooth and the sheaf is locally free.

Thus (C,O(E)) is constant after a finite extension, contradicting PI. This proves PC. No extension of V or nabla at an exceptional finite t was used.

## 5. A complete two-stage obstruction, with an exact residue formula

The two existence requirements in PC are distinct.

First, let

    E_empty=sum_(q-poles a)(m_a+1)a,
    Z_empty=sum_(finite omitted b)(e_b-1)b.              (5.1)

Note 04 with M empty proves that the full system

    h in L(E_empty),
    h=delta(alpha_b) mod z_b^(e_b-1) for every b          (5.2)

is equivalent to existence of a regular lift V=D0+hDq on all of C. In genus at least two h is unique if it exists. A zero-length e=1 factor is recorded rather than silently discarded. Equation (5.2) must not be replaced by an incomplete basis or by regularity only on the affine source.

Second, conditional on this V, compute the obstruction tau_E(V) to a V-connection on O(E). Regard 1 as the canonical rational section of O(E). A rational V-connection is specified by

    nabla(1)=a*1, a in L.

Near a pole a0 of q of order m, z^(-m) is a regular generator of O(E), and

    nabla(z^(-m))=(a-m V(z)/z) z^(-m).                   (5.3)

Thus a regular connection exists if and only if there is a rational function a, regular away from the q-poles, having the prescribed simple principal part

    pp_a0(a)=pp_a0(m V(z)/z)                            (5.4)

at EVERY q-pole. This is a full principal-parts problem for O(S_inf), not pointwise choice of unrelated connections. Since V is regular, the prescribed pole order is at most one.

The exact sequence O->O(S_inf)->principal parts defines tau_E(V) in H1(C,O). Curve duality gives

    <tau_E(V), omega>
      =sum_(a in S_inf) Tr_(kappa(a)/k)
                       Res_a(m_a V(z_a) omega/z_a),      (5.5)

for every omega in H0(C,omega_C). Vanishing of (5.5) on a COMPLETE basis of that g-dimensional space is equivalent to existence of a in (5.4). A nonzero value is a full obstruction, not a subspace test. Solutions a, if present, differ by a scalar in k.

Formula (5.5) is independent of the local parameter: changing z to z times a unit adds m V(unit)/unit, a regular function, and does not change the principal part. If q=v z^(-m), then

    h/q=V(v)/v-m V(z)/z,

so the same pairing has the useful intrinsic form

    <tau_E(V),omega>
      =-sum_(a in S_inf) Tr Res_a(h omega/q).            (5.6)

All omitted poles and all conjugate points are retained. Their multiplicities occur in (5.5), not as an arbitrary extra factor multiplying an already computed residue.

The class and formula are invariant under replacing q by c(t)q+d(t), c nonzero. The pole divisor is unchanged. In (5.6) the difference contributes no residue at a q-pole: coefficient derivatives supply regular scalar terms, and translation changes h/q by terms regular enough there. This is a curve-level invariance; it is not permission to apply a nonpolynomial target change to the source without tracking it.

Theorem PC says that for every actual reduced high-genus Keller source, either (5.2) is obstructed or its unique solution has tau_E(V) nonzero. It does NOT prove which alternative occurs, and it does NOT prove that the source forces either vanishing condition.

## 6. Ramification motion and why only its support need be fixed

A regular V induces a regular horizontal connection on the canonical bundle by Lie differentiation:

    L_V(f dg)=V(f)dg+f d(V(g)),
    L_V(dq)=dh=(Dq h)dq.                               (6.1)

This is well defined for relative differentials: V extends delta on the base, and relative differentials of base scalars vanish.

If V preserves the support of an effective divisor D0, its action on rational functions preserves the invertible sheaf O(D0), providing a regular V-connection with nabla(1)=0. Apply this to R_q. The identity

    O(E)^2 ~= O(R_q) tensor omega_C^(-1)                 (6.2)

then equips O(E)^2 with a regular V-connection. In characteristic zero a connection on the square gives one on O(E): in a local generator e, set the connection coefficient on e to one half of that on e^2. The transformation formula under e'=u e verifies compatibility. This contradicts PC and proves RC.

There is an explicit formula, not just an existence argument. When V is regular and tangent to Supp R_q, take

    a=-(1/2)Dq h.                                       (6.3)

At finite ramification points, tangency gives h=delta(alpha)+O(z^e), so Dq h is regular. At a multiple q-pole, tangency makes Dq h regular. At a simple q-pole, V may move the point; direct differentiation gives

    pp(-(1/2)Dq h)=pp(V(z)/z),

exactly the requirement (5.4) with m=1. Thus (6.3) supplies the regular polar-line-bundle connection. It is also regular at every unramified finite point. This is why e=1 omissions and m=1 poles may move in RC.

More generally, write tau_R(V) for the principal-parts class of the moving ramification divisor. The connection on the canonical bundle gives the exact identity

    tau_R(V)=2 tau_E(V).                                (6.4)

It can be checked entirely by residues. At a finite ramification point, the simple-pole coefficient of Dq h is (e-1)V(z)(0); at a q-pole it is -(m+1)V(z)(0). The global residue theorem applied to (Dq h)omega gives

    sum_fin (e-1)V(z)(0)omega(0)
      -sum_inf (m+1)V(z)(0)omega(0)=0,

with traces before splitting. Adding the pole-ramification contributions (m-1)V(z)(0)omega(0) yields exactly twice (5.5). This is a motion identity for the actual divisors, not an assertion that either side vanishes.

## 7. Original polynomial adapters and finite certificates

On the Keller source, every holomorphic differential omega=f dq has f in the original B because dq is an affine coframe. Its exact valuation bounds are

    v_b(f)>=1-e_b at finite omitted b,
    v_a(f)>=m_a+1 at q-poles a,
    f regular on every point of U.                      (7.1)

Clear only a nonzero P-denominator to represent f by an original polynomial. Likewise the h in (5.2), and an a satisfying (5.4), are regular on U, hence belong to B. Their numerators are original polynomials after recording P-denominators; multiplying the vector field by a denominator would change V(P)=1 and is NOT allowed.

A complete finite certificate consists of: the actual curve and full boundary; a certified basis of L(E_empty) and all finite jets in (5.2); then a certified complete basis f_i dq of H0(omega_C), i=1,...,g, with (7.1); and all residues in (5.6). It must retain the coefficient extension, every conjugate, every e and m, and all exceptional base denominators. No general normalization/Riemann--Roch engine or actual computation on an unknown Keller survivor is claimed.

For RC use note 04's full partial-jet criterion with M=Supp R_q. That support contains precisely finite e>=2 points and infinite m>=2 points. It need not contain extra unramified missing points or simple q-poles. Once this h exists, (6.3) is an explicit source-derived connection coefficient. The missing universal step is still existence of that h (or of the weaker pair (5.2),(5.5)), not construction of its consumer.

## 8. Controls and a materially different failure test

The localized y^2=q^n+t control, odd n>=5, remains compatible: the full lift exists, E=2 infinity is preserved, and its polarization is constant after the splitting extension. The ring has the nonconstant unit y, so (2.2) is false. Its t=0 pole is retained; the theorem does not extend it.

The y^2=q^n+q+t control has nonzero FULL obstruction. No inference from that fact to failure of every weaker condition is needed here. Its direct non-affine calculation and residue witness remain mandatory for any proposed universal full-vanishing theorem.

Ramification-only lifting is strictly weaker than full boundary preservation. On a constant genus-two curve y^2=x^5-1 take q=1/(x-t). The coefficientwise delta is regular on the whole curve and preserves the COMPLETE ramification divisor of q, which is the fixed ramification divisor of x. Its simple poles at x=t move. Here h=delta(q)=q^2 and a=-(1/2)Dq h=-q satisfy (5.4). The pole line bundle is the fixed hyperelliptic class, although its pole divisor moves. The full logarithmic lift fails by uniqueness and movement of the poles. This is not a Keller plane: the rational-total-field and original-unit hypotheses are not supplied.

A separate all-odd-degree ORIGINAL polynomial-plane control is developed in note 06. It has irreducible fibers, rational total field, constant generic units, and a regular UNPOINTED compact lift, but a nonzero polar-line-bundle class. It has retained affine critical points and is not Keller. It prevents the unjustified replacement of the two conditions in PC by unpointed regularity alone.

## 9. Open implication and review obligations

The new sufficient producer target is

    actual reduced high-genus polynomial Keller source
      => regular unpointed lift with tau_E(V)=0,

or, more concretely but more strongly,

    actual source => a regular lift tangent only to Supp R_q.

Neither producer is proved here. The paper supplies a source-global contradiction once either is given. It does not complete lane E or JC2. It removes the need to preserve every omitted point from this alternative sufficient route, and it handles a single ramification orbit without claiming that one arbitrary preserved point is enough.

Luna must independently check: the support and positive pole coefficient in (2.1); the invariant-CLASS norm argument without assuming a linearization; coefficient-field norm descent; the connection-to-constant-polarization bridge with its proper flat hypotheses; all signs and residue fields in (5.3)--(5.6); the square-root connection and explicit coefficient (6.3); the full ramification coefficients e-1 and m-1 in (6.4); and the source-polynomial provenance (7.1). Basis completeness and whole-curve regularity cannot be replaced by a finite guessed matrix.

## 10. Primary inputs and execution boundary

Classical sources checked during this continuation:

* Stacks 109.5.1, tag 0DSP, and 109.7, tag 0DST: Isom spaces for proper curve families and finite-type automorphism schemes; used with the explicit genus/tangent calculation and note 04's source argument.
* Stacks 29.23.2--3, tag 054H: constructible images for finite-presentation morphisms. This supplies the algebraic generic-isomorphism step, not a Keller vanishing theorem.
* Stacks 30.22.1--2, tag 07VJ: proper morphism over a Noetherian affine base and a coherent base-flat sheaf give a finite perfect cohomology complex compatible with base change. The smooth family and invertible sheaf above meet these hypotheses; upper semicontinuity follows from its matrix ranks.
* Stacks 31.18.2, 31.18.6--7, tag 0BCX: norms of invertible sheaves and finite morphisms. The divisor proof needed here is also written in Section 3.
* Stacks 53.5.2, tag 0B5B: curve Riemann--Roch/duality and canonical degree.
* Serre, Geometrie algebrique et geometrie analytique, Ann. Inst. Fourier 6 (1956), 1--42, DOI 10.5802/aif.59. The primary archive record states the projective coherent-sheaf equivalence and cohomology comparison used for line-bundle isomorphisms. Read depth in this continuation: primary archive abstract/metadata; the direct full-PDF request failed, so no full-paper reading is asserted.

Primary URLs: https://stacks.math.columbia.edu/tag/054H ; https://stacks.math.columbia.edu/tag/07VJ ; https://stacks.math.columbia.edu/tag/0BCX ; https://stacks.math.columbia.edu/tag/0B5B ; https://www.numdam.org/item/AIF_1956__6__1_0/ . The standard norm, connection and residue deductions above are independently written. Novelty remains unresolved. Shared bibliography updates are proposed only through the lane integration note. There is no CAS, gate, Lean, independent review or background-worker receipt for this author packet.
