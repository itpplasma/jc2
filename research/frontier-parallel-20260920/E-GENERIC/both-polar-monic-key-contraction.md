# Both-polar monic-key contraction on the original polynomial plane

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.** Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**. Monic division and characteristic-pair methods are classical; no historical-priority claim is made for this source-filtered formulation.

Continuation source: `0b29f37d47a931aa0812acb6a8a42151d15ba253`. Pre-write main: `c35affeabd3b0a832988218fcc54fcff23fc28bc`. The intervening source/instruction changes were read at `2dbc314378aad99caf6fd7eb84ff129325e554b6`; subsequent changes add other frontier work and an E-Hamiltonian review, not a dependency of this self-contained argument. The current PLAN explicitly permits a different argument for the no-regular-affine-direction sector.

No CAS, repository gate, Lean run, independent-model consultation or review is claimed. This note does not relabel the retired highest-form-only both-polar assertion as proved. It uses a COMPLETE monic normal form and an explicit nonconstant transverse-residue hypothesis; Section 7 gives an exact countercontrol when that hypothesis fails.

## 1. Quantified original-source theorem

Let S=C[x,y] and L=C(x,y). Let v be a discrete divisorial valuation of L, trivial on C, with

    v(x)=-m*l, v(y)=-n*l,
    m,n,l positive integers, gcd(m,n)=1.

The genuinely both-polar no-affine-direction case has m,n>=2. Then m!=n and EVERY nonconstant affine-linear form in x,y has negative valuation: its two possible polar terms have different values and cannot cancel.

Fix a LITERAL source polynomial

    K(x,y)=y^m-lambda*x^n
             + sum_(m*i+n*j<m*n, 0<=j<m) k_ij x^i y^j,
    lambda in C*, k_ij in C.                            (1.1)

The finite sum can contain arbitrary lower terms and a constant. In particular, the theorem is not restricted to a homogeneous binomial or to K=y^m-lambda*x^n-gamma. It is essential that K is monic in the ORIGINAL y-coordinate, not only in a formal or birationally substituted coordinate.

Assume

    sigma=v(K)>-m*n*l.                                  (1.2)

Choose integers r,s with m*r+n*s=-1, set rho=x^r y^s, so v(rho)=l, and put

    h=gcd(l,abs(sigma)), with gcd(l,0)=l,
    T=K^(l/h) rho^(-sigma/h), v(T)=0.                   (1.3)

Assume the ACTUAL residue T0=res_v(T) is nonconstant, hence transcendental over C. Changing the Bezout choice changes T0 only by a nonzero constant, because the leading relation is y_0^m=lambda*x_0^n. Thus nonconstancy is independent of that choice.

Let S_v={F in S:v(F)>=0}.

**Theorem MK.** Every F in S has a unique finite expansion

    F=sum_(a>=0,i>=0,0<=j<m) c_aij K^a x^i y^j,          (1.4)

and its valuation is EXACTLY

    v(F)=min_(c_aij!=0) {a*sigma-l*(m*i+n*j)}.           (1.5)

Consequently:

* if sigma<0, S_v=C;
* if sigma=0, S_v=C[K];
* if sigma>0, every F in S_v has constant image in S/(K):

      S_v subset C+K S.                                (1.6)

In the positive case, for EVERY P,Q in S_v,

    K divides J_(x,y)(P,Q).                            (1.7)

More strongly, the polynomial map (P,Q) contracts the entire curve K=0 to a point, so it cannot be quasi-finite. Thus no polynomial Keller pair can have both coordinates regular at v under (1.1)--(1.3). This applies to an actual missing prime once these exact source conditions are supplied.

There is no degree cap on P,Q or on their complete normal forms. No genus, smoothness of K=0, irreducibility of K, boundary normalization, or generic-lift existence is assumed. The proof is an original-source obstruction, not a claim that every both-polar valuation has this monic-key form.

## 2. Completeness and uniqueness of the monic normal form

Introduce independent symbols X,Z,Y. The algebra

    C[X,Z,Y]/(K(X,Y)-Z)

is C[x,y] after eliminating Z. Since K is monic of y-degree m and its remaining y-exponents are less than m, this quotient is a free C[X,Z]-module with basis

    1,Y,...,Y^(m-1).

The elementary monic-division algorithm proves both existence and uniqueness. The embedding of C[X,Z] is injective because x and K(x,y) are algebraically independent. Equivalently, a nonzero polynomial in K over C(x) cannot vanish because K is nonconstant in the transcendental y.

This proves the full finite expansion (1.4), including all powers of K and all lower source coefficients. It is not the leading homogeneous part of F, a truncation at finite valuation depth, or a guessed basis of a normalization order.

## 3. Least-valued normal-form terms cannot cancel

Choose a uniformizer u of the valuation and write leading coefficients in its residue field:

    x=u^(-m*l)(x0+...), y=u^(-n*l)(y0+...),
    K=u^sigma(k0+...), x0*y0*k0!=0.

Every lower term in (1.1) has value greater than -m*n*l. By (1.2), the leading terms y^m and lambda*x^n therefore cancel, giving

    y0^m=lambda*x0^n.                                   (3.1)

This is the only leading torus relation used. Higher coefficients of K remain part of its ACTUAL value sigma and k0.

Consider two terms K^a x^i y^j and K^b x^p y^q from (1.4) with the same value. Equality says

    (a-b)*sigma=l*(m*(i-p)+n*(j-q)).                    (3.2)

Since h=gcd(l,abs(sigma)), a-b is a multiple of l/h; write a-b=t*l/h. The ratio of their leading coefficients is

    (k0^(l/h)/rho0^(sigma/h))^t
          * x0^(i-p) y0^(j-q) rho0^(t*sigma/h),
    rho0=x0^r y0^s.

The first factor is T0^t. The exponents in the second factor have weighted sum zero, by (3.2) and m*r+n*s=-1. Since gcd(m,n)=1, such an integer exponent pair is a multiple of (n,-m); by (3.1) its leading value is a nonzero complex constant. Hence the ratio is a nonzero complex constant times T0^t.

Different terms with the same exponent a cannot have the same value: (3.2) then gives m(i-p)+n(j-q)=0, so j-q is a multiple of m. Both j,q lie in {0,...,m-1}; thus j=q and i=p. Therefore, among distinct tied terms, the powers T0^t are distinct.

Factoring the tied term with smallest a leaves a nonzero polynomial in T0 with complex coefficients and distinct exponents. Transcendence of T0 makes this polynomial nonzero. Thus the least-valued terms in the COMPLETE finite normal form cannot cancel. This proves (1.5).

The same argument shows, when v is normalized on L, that gcd(l,abs(sigma))=1: every polynomial value from (1.5), and hence every value of a rational function, is a multiple of that gcd. Normalization forces the gcd to be one. This optional arithmetic consequence is not needed to infer contraction.

## 4. The source ring modulo the actual key

If sigma<0, every nonconstant normal-form monomial has negative value, so (1.5) leaves only constants in S_v.

If sigma=0, a term is regular precisely when i=j=0. The surviving polynomials are exactly C[K]. No nonzero polynomial in the residue of K can cancel to higher value, because in this case T0 is that residue and is transcendental.

If sigma>0, the terms with a=0 and (i,j)!=(0,0) all have strictly negative value. They therefore cannot occur in a regular F. Its entire a=0 part is a scalar. All other terms have a factor K, giving

    F=c_F+K A_F, c_F in C, A_F in S.                    (4.1)

No localization by x or y occurs here. In particular (4.1) is an equality in the ORIGINAL polynomial ring, including its affine points and the whole curve K=0.

For P=c_P+K A and Q=c_Q+K B, direct Leibniz expansion gives

    J(P,Q)=K[A J(K,B)+B J(A,K)+K J(A,B)].                (4.2)

The nonconstant polynomial K cannot divide a nonzero constant. Moreover P and Q are simultaneously constant on the entire nonempty one-dimensional hypersurface K=0. Consequently (P,Q) has a positive-dimensional fiber even without invoking the Jacobian identity. This is the source-global contradiction that was missing from a highest-form-only argument.

## 5. Adapter to the actual finite normalization

For any polynomial Keller pair, the target coordinates P,Q are regular at every prime of their actual finite normalization. Thus at a missing prime they belong to S_v.

If that prime has data (1.1)--(1.3), Section 4 contradicts either algebraic independence (sigma<=0) or the original constant Jacobian and quasi-finiteness (sigma>0). This excludes the prime. No whole-boundary normality theorem is needed; the argument works at one normalized divisorial valuation while respecting the unchanged original source.

In particular, for m,n>=2 it treats a stated part of the sector in which NO affine-linear source direction is regular. It does not first assume the missing regular-direction theorem of the mixed-sign lane.

The source adapter is finite and falsifiable: supply the literal polynomial K with its monic degree and strict weighted support, the actual values of x,y,K, a Bezout rho and the residue T0; then verify nonconstancy in the ACTUAL residue field. A rational key, a monic relation only after a nonpolynomial change, or a constant T0 does not meet the theorem.

## 6. Regular source volume does not replace the complete-ring argument

At this scope one can independently compute the source volume. The monic leading term in (1.1) gives

    v(K_y)=-n*l*(m-1).

All other nonzero terms in K_y have greater value, so this leading term cannot cancel. Since dx wedge dK=K_y dx wedge dy, the nonconstant-residue condition gives

    v(dx wedge dK)=-m*l+sigma-1,
    v(dx wedge dy)=sigma-1+l*(m*n-m-n).                 (6.1)

For the first equality, the leading wedge coefficient is proportional to the derivative of T0; it is nonzero by the same leading relation and characteristic zero. Explicitly dlog(x0)=-m*dlog(rho0), and the coefficient -m*l*x0*k0'-sigma*x0'*k0 equals -m*h*x0*k0*T0'/T0.

For m,n>=2 coprime, m*n-m-n>=1. Thus when sigma>0 the source volume can have nonnegative order, consistent with the usual necessary finite-boundary condition. A putative Keller normal index from volume alone would be

    e=sigma+l*(m*n-m-n)>0.                              (6.2)

The exclusion does NOT come from declaring this positive order impossible. It comes from the literal polynomial contraction (4.1)--(4.2).

## 7. Exact controls: visibility versus a deeper constant residue

These controls use rational expressions in independent u,w to define actual valuations on C(x,y); they are not polynomial Keller pairs and no normalizer/source hypothesis is asserted for them.

Take m=2,n=3,l=1, lambda=1 and K=y^2-x^3-gamma, with any gamma in C.

### Visible control

Set

    x=u^-2,
    y=u^-3+(gamma/2)u^3+(w/2)u^5.

Then K=w u^2+O(u^6), rho=x/y=u+O(u^7), and

    sigma=2, res(K/rho^2)=w.

The valuation is normalized because v(x)=-2 and v(y)=-3 generate Z; its residue field contains w. The regular polynomial xK has value zero and residue w, and it is indeed zero modulo K. In contrast x^2K-x has value -2: its leading coefficient is w-1, which cannot cancel identically. The source volume has value two by (6.1), illustrating why volume regularity alone does not exclude this control.

### Constant-residue countercontrol to an overstrong extension

Now set

    x=u^-2,
    y=u^-3+(gamma/2)u^3+(1/2)u^5+(w/2)u^7.

These are EXACT rational functions, not a finite truncation asserted to solve an equation. They give

    K=u^2+w u^4+O(u^6), rho=x/y=u+O(u^7),
    res(K/rho^2)=1.

The original source polynomial

    G=x(xK-1)

has G=w+O(u^2), hence is regular, but G mod K=-x is NONCONSTANT. In its complete monic normal form the two value-minus-two terms x^2K and -x now cancel. Therefore the implication S_v subset C+KS is false when T0 is constant. The rational chart supplies a normalized valuation of the original field with the required distinct negative x,y values; the image has transcendence degree two since w can be recovered after adjoining u, which is algebraic over C(x).

This defeats the temptation to drop the visible-residue premise, to apply only a highest-form calculation, or to replace an unresolved later key by a finite cancellation prefix. It leaves a precise deeper-key problem, not a universal both-polar proof.

The original localized hyperelliptic and exact-Jacobian-one controls remain compatible: none supplies a polynomial Keller pair regular at an original-plane valuation meeting all the present premises. Their source localizations cannot be inserted into the monic original-ring conclusion (4.1).

## 8. What is genuinely different from the retired both-polar closer

The retired blanket claim attempted to exclude arbitrary both-polar missing primes from weighted initial forms. Here the conclusion is explicitly conditional on ONE literal primitive monic key and a nonconstant transverse residue, and the proof reconstructs EVERY source polynomial in a free module before deciding regularity. The countercontrol proves that a further constant-residue layer invalidates the deduction.

This is neither a polynomial-in-q subspace test nor a claimed source Riemann--Roch basis. It is a complete normal form for C[x,y] itself. It bypasses the E jet construction by forcing a forbidden positive-dimensional original-source fiber.

Unresolved cases include several characteristic layers, nonprimitive monic leading forms, nonmonic source keys, constant T0, and any source for which no such key is constructed. Those may not be silently declared absent. The unrestricted E lift/nonconstant-moduli bridge and JC2 remain open.

## 9. Finite Luna obligations and evidence

Independently verify the monic free-module isomorphism; the tie equation (3.2) and its conversion into DISTINCT powers of T0; the bounded y-exponent argument; all three signs of sigma; the polynomial divisibility (4.2) and actual curve contraction; the strict weighted-leading premise in (6.1); and both rational controls, especially the cancellation in G. Confirm that no normalized boundary ring or polynomial target degree is being substituted for the source valuation.

Suggested canonical addition ONLY after fresh review: an actual both-polar missing prime cannot admit the primitive monic-key frame (1.1)--(1.3). Record its complement as deeper/nonmonic/nonprimitive key data, not as an eliminated full both-polar node.

The proof imports no specialized external theorem. Monic division, the valuation axioms and the original Jacobian chain rule are proved or expanded where used. The object-based prior-art search in this continuation did not establish a precise novelty comparison; no historical novelty is claimed. Existing characteristic-pair/approximate-root literature in the repository remains the required comparison before publication. No computational, review or Lean receipt is manufactured.