# R8-5 continuation: rational contact exclusion on EVERY H6 cover

**Hypotheses and status.** Work over an algebraically closed characteristic-zero field k. The complete sourced contact polynomials H(z,T),K(z,T) have EXACTLY the hypotheses of the companion `r8-h9-valuative-contact-gpt-6-astra-pro-20260916.md`: primitive weight (-a,b), positive weights mD,nD, highest monomials z^(mE)T^(mW),z^(nE)T^(nW), positive integer D,E,W, coprime 1<m<n, and J(H,K)=C T^p with C!=0. Let h>=1 be ANY integer. All results are **AUTHOR PROOF, unreviewed**. The new theorem excludes whole rational contact factorizations over k(x,y^(1/h)), including arbitrary mixed radial corrections. It does not identify contact initial forms with a factorization of the whole pair.

## Packet

TERMINAL CLAIM: exclude every globally marked completion of a terminal source contact.
ESTABLISHED: V1--V4 in the companion note, proved there from homogeneity, the full source and valuations; no unreviewed R7 theorem is assumed.
FIRST GAP: general algebraic contact conjugacy or a genuinely deformed whole pair need not have rational coordinates in ANY H6 cyclic field.
FALSIFIER: a polynomial Keller pair with the factorization (1) below; a missed b=1 shift; a cover-polynomial mistaken for a descended polynomial.
FORBIDDEN: replace deck invariance by regularity; forget regularity at y=0; use the translated polar endpoint as AS(c;E_-); apply strict-gap primitive exclusions at slopes outside their reviewed scope.
CHECK: check_r8_h9_cyclic_contact_gpt_6_astra_pro.py; imports the companion checker and differentiates every contact/cover source from definitions. No Groebner basis.

Continuation of 56d9a15db075bea0bdb8aae32a7f2de8132a700b, with main 1910a598 reconciled. The R7 JC2 bridge review now available supplies a translated constant endpoint but expressly leaves AS(c;E_-) unproved. The proof below is independent of that datum and is stronger than the previous triangular theorem on its factorization class.

## 1. An admissible depression, including the unit normal

**Lemma C1.** Without changing the contact hypotheses, E,W,D or its source C T^p, we may arrange that the z^(N-1) coefficient of H is zero, where N=mE>=2. The contact coordinate is changed only by z_old=z-eta T^-a when b=1; for b>=2 no change is required.

*Proof.* Every two exponents of H satisfy b times their T-exponent difference = a times their z-exponent difference. Hence their z exponents are congruent modulo b. For b>=2, z^(N-1) is absent already.

For b=1 write

    H=T^(mD) f(z T^a),       K=T^(nD) g(z T^a),
    deg f=mE=N, deg g=nE.

Take eta=f_(N-1)/(N f_N), allowing eta=0. Replacing f(X),g(X) by f(X-eta),g(X-eta) depresses f. The resulting H and K remain POLYNOMIAL: each monomial is z^r T^(mD+ar), or z^r T^(nD+ar), with r>=0. The coordinate change has determinant one, so its complete source is unchanged. In a whole factorization the new U is U_old+eta V^-a. No component-zero stratum is discarded. QED.

This is a Laurent change of contact coordinates, NOT an untracked polynomial source automorphism. Its legitimacy follows from the displayed polynomial exponents, not from an assumption about descent.

## 2. Uniform cyclic-cover theorem

**Theorem C2.** There are no P,Q in k[x,y], kappa in k*, and U,V in k(x,s), for ANY h>=1, such that

    J_xy(P,Q)=kappa,        y=s^h,
    P(x,s^h)=H(U(x,s),V(x,s)),
    Q(x,s^h)=K(U(x,s),V(x,s)).                           (1)

U,V may be arbitrary rational functions of BOTH variables. They need not be birational coordinates, separated or triangular, and no top-degree agreement between P,Q and H,K is assumed.

*Proof, regularity on the cylinder.* Put A=k[x,s,s^-1]. The whole evaluated pair has Jacobian h kappa s^(h-1), a unit of A. Lemma V3 implies U,V in A and V is a unit, so

    V=c s^q,       c!=0, q in Z.

At the divisor s=0 the evaluated pair is polynomial and therefore regular. Lemma V2 gives q>=0. If q=0, the source is zero, impossible. Thus q>=1. The exact source identity becomes

    C c^(p+1) q s^(q(p+1)-1) U_x = h kappa s^(h-1).

Characteristic zero and U in A give the FORCED normal form

    U=alpha(s) x+B(s),
    alpha(s)=A0 s^(h-q(p+1)),
    A0=h kappa/(C c^(p+1) q)!=0,
    B(s) in k[s,s^-1].                                  (2)

This proves triangularity on the cylinder rather than assuming it. All finite positive and negative shear terms remain.

*Proof, recover the rational source shift from one coefficient ratio.* Apply C1. If b=1 this adds eta c^-a s^-aq to B, so (2) persists. Denote the depressed contacts again H,K. Let N=mE. The coefficient p_N(y)=[x^N]P is nonzero: it is the unique contribution from H's highest z term. Since H has no z^(N-1) term,

    [x^(N-1)]P(x,s^h) = N (B(s)/alpha(s)) p_N(s^h).

Consequently

    chi(y)=p_(N-1)(y)/(N p_N(y)) in k(y),
    B(s)/alpha(s)=chi(s^h).                             (3)

The zero p_(N-1) case is retained. The only denominator divided out is the NONZERO highest coefficient, not a generic pivot. We do NOT claim chi polynomial. Substitute x=X-chi(y). Both shifted polynomials lie in k(y)[X], and their values are exactly

    H(alpha(s)X,c s^q),       K(alpha(s)X,c s^q).        (4)

*Proof, incompatible exponents.* Lemma V1 applied to the DEPRESSED pair supplies a component with nonzero z^0 coefficient gamma T^j, j>=1, and

    Z=(p+1)E-W > jE.                                    (5)

The corresponding constant-X coefficient of (4) is gamma c^j s^(qj). By (3)--(4) it belongs to k(s^h). Invariance under s -> zeta s for every zeta^h=1 therefore gives

    h divides qj,       qj>=h.                          (6)

On the other hand the unchanged, nonzero highest-x coefficient of P(x,s^h) is

    const * alpha(s)^(mE) * (c s^q)^(mW)
      = const * s^(m(hE-qZ)).                           (7)

It is a polynomial in s, so hE-qZ>=0. But (5)--(6) imply

    qZ > qj E >= hE,

a contradiction. This proves C2 for every h, every positive normal and every retained coefficient stratum. QED.

The proof uses both components exactly where required: one supplies the depressed coefficient ratio; whichever has angular order zero supplies the deck exponent. It never assumes that the same component has both roles.

## 3. Literal H6 and d=4/H5 applications

For x=u t^rho, y=t^-h put s=t^-1. Then

    k(u,t)=k(x,s),       u=x s^rho.

Therefore C2 excludes any whole factorization F=H(U,V), G=K(U,V) with U,V rational on the H6 cover, whenever the SAME F,G descend to a polynomial Keller pair. The source translation x=1+u t^rho in the reviewed bridge merely replaces x by x-1 in the last equality. It does not alter the theorem or require restoring an old H5 polygon.

This removes ALL of the previous restrictions L=L(u,t), radial coordinate V(u)t, and matching top degrees in the triangular theorem. Rational mixed radial corrections cannot evade the result; the unit argument FORCES the radial form and the two independent descent consequences contradict it.

The d=4 chart is literally h=1,rho=4,p_atlas=2. Its example contact (m,n,E,W,p)=(3,10,2,1,2) is covered. H5 is literally h=1,rho=2,p_atlas=0; any later sourced contact with its own transported p is covered IF a whole rational factorization is actually supplied. The theorem does not identify p_contact with p_atlas. Original H5's reviewed exclusion and the general source-window thresholds from the first R8 note are unchanged. No additional H5 family is claimed excluded solely by C2.

## First gap

The completed theorem is C2, NOT universal adapted collapse. R7 terminates with contact INITIAL FORMS, not an equality (1) for the complete pair. Proving a whole rational factorization on the existing H6 field would now exclude that pair, but no such producer is supplied by termination, the constant polar endpoint, or residual-window constancy. General algebraic factorizations outside every field k(x,y^(1/h)) and genuinely new deformation rows remain. The new R7 review also preserves the independent subcritical-state and slope<=1 gaps; neither is silently promoted here.

## Controls and replay

C1 is tested with both b>=2 and b=1, including a=10>b and both angular-order-zero orientations after depression. C2 is tested by direct substitution for covers of several orders, arbitrary finite shear terms and both exact R7 contact roots (the latter in the companion V1 test). The cover-polynomial control from V4 fails deck invariance; its q=h variant is deck invariant but has poles. These are two different hypotheses, and both are enforced. The full old suite supplies the completion, finite-row, (32,48), extreme-row, composition, automorphism and Abhyankar controls from definitions. No algebraic leading root, zero coefficient or mu_3 stratum is omitted.

Run python3 research/general-pq-carry-20260911/check_r8_h9_cyclic_contact_gpt_6_astra_pro.py. All finite checks are regressions for the all-h proof. Independent review and the repository-wide integration gate remain pending.

### Execution record

The first cyclic-checker run caught a transcription error in its expected highest coefficient exponent: it used m(h-qZ) instead of the already stated equation (7), m(hE-qZ). The expectation was repaired, not the polynomial fixture or theorem. All subsequent predictions held. Final continuation replay: 584 exact audits, 3.498 s, including the 173 valuative checks. The self-contained earlier R8 suite separately passed 1393 audits in 5.425 s: 1977 audits and 8.923 s combined. These are author-run checks, not independent referee approval. The rational-plane companion and checker were already committed at 56d9a15.

Before publication, main advanced to 4a7add6104d021c2f2f3b0e903f66d15096b56c9. Its additional T9 files are disjoint from this lane and are preserved by the publication merge. No H9 dependency changed.
