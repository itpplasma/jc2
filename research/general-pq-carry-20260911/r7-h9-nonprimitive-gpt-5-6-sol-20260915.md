# R7 H9: nonprimitive fractional-index termination

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF, unreviewed** for the finite-termination theorem and contact classification below. **OPEN** for full H9 collapse: the theorem reaches a classified sourced contact but does not exclude its global marked completion.

## Working packet

TERMINAL CLAIM: an actual marked pair in the nonabsorbable fractional first-edge sector cannot persist indefinitely through endpoint-compatible common-face continuation; it reaches a primitive contradiction or a classified source contact after finitely many exact adapters.

ESTABLISHED: reviewed R3-H9 source-face theorem and route-(b) material; H6 section 3 and U1 sections 1--4 with exact polynomial-image marks; R6 coupled first-edge extraction and fractional-index obstruction are used only at their stated scopes. All zero coefficients, negative Laurent rows, resonant constants, both leading roots, and the actual opposite-endpoint record are retained.

FIRST GAP for full H9: exclude globally marked completions of the finite source-contact configurations reached below.

FORBIDDEN: F-only Newton detection; gcd(m,n)=1 implies primitive effective root; rational completion = marked pair; dropping negative rows; translating a nonzero root and then imposing toric-zero divisibility; finite computation = universal proof.

## 1. Actual-pair category

Let 1<m<n be coprime. Work with the SAME finite Laurent pair

    F,G in C[u,t,t^-1],
    deg_t F=mW, deg_t G=nW,
    top_t F=A(u)^m t^(mW), top_t G=A(u)^n t^(nW),
    J_(u,t)(F,G)=C t^(k-1), C!=0.                         (1)

Fix a root alpha of A of multiplicity E>=1. Carry the injective H6 source map, every transported rectangle/face inequality, the actual U1 opposite endpoint, divisor data, constants and negative rows. Call (W,E,k) supercritical when

    kE>W.                                                   (2)

## 2. First source-compatible edge

Set delta=u-alpha and define the attained joint slope over ALL nonzero lower rows of both F and G by

 theta=max{(mE-ord_delta f_i)/(mW-i),
           (nE-ord_delta g_j)/(nW-j)}.                     (3)

Zero coefficients have order infinity. Since the top bracket cancels in (1), k-1 <= (m+n)W-2. Put

    I=(m+n)W-k >=1,
    w_c=((m+n)E-1)/I.                                      (4)

Under (2), w_c>E/W and w_c>1/k. If theta<w_c, choose rational w=b/a strictly between max(theta,E/W) and w_c, with a,b positive coprime. The top local monomials are then the unique weighted tops of weights mD,nD, D=bW-aE>0. The bracket has weight at most (m+n)D+a-b, strictly smaller than the source weight b(k-1), contradiction. Hence theta>=w_c and is attained.

Write theta=b/a in lowest terms and set

    D=bW-aE>0, T=bk-a>0.                                   (5)

If theta=w_c then (m+n)D=T and the exposed faces already have the nonzero source bracket: this is a source contact. If theta>w_c their leading bracket vanishes.

## 3. Coupled common-power face

In the strict case let H,K be the two faces. Weighted Euler plus J(H,K)=0 gives H^n=cK^m. Unique factorization and gcd(m,n)=1 give, after scalar normalization,

    H=Q^m, K=Q^n,                                          (6)

where Q is weighted homogeneous of weight D, has highest t monomial delta^E t^W, and is nonmonomial because a lower row attains (3). Every monomial delta^j t^i of Q satisfies

    bi-aj=D>0, 0<=j<=E, 1<=i<=W.                          (7)

This is the required F+G step; no perfect power is inferred from F alone.

Use the exact adapter

    u=alpha+v tau^(-a), t=tau^b.                           (8)

The COMPLETE transformed pair has top forms h(v)^m tau^(mD), h(v)^n tau^(nD), where h(v)=Q(v,1) has degree E and is nonmonomial. Direct differentiation gives

    det D(u,t)/D(v,tau)=b tau^(b-a-1),
    J_(v,tau)(F~,G~)=bC tau^(T-1).                         (9)

The pair remains finite Laurent in tau with polynomial v coefficients. Negative rows and endpoint marks are transported by substitution; they are not assigned to a subtracted rational remainder.

## 4. The source forces a successor root

If h has one distinct root beta, its multiplicity is E and

    TE-D=b(kE-W)>0,                                        (10)

so it is supercritical in the new chart.

Otherwise apply the reviewed R3-H9 source-face theorem to the ACTUAL transformed pair. It gives a polynomial V divisible by rad(h) satisfying

    D V' - T(h'/h)V=c0, c0!=0.                            (11)

Every zero of V is simple. Every root of h occurs in V. If N=deg V, the infinity coefficient gives DN=TE. At a zero beta of V with e_beta=ord_beta h>=0,

    (D-T e_beta)V'(beta)=c0.                              (12)

Thus D-T e_beta is nonzero for every beta and

    sum_beta (D-T e_beta)=DN-TE=0.                        (13)

Unused V-roots have e_beta=0 and positive weight D. Therefore not all h-roots can satisfy T e_beta<D: some root has multiplicity E' with

    TE'>D.                                                 (14)

Choose any such root. This is a successor of the SAME transformed pair; no rational companion is promoted to a marked pair.

## 5. Well-founded factorial height

Define

    Phi(E,W)=E! W.                                         (15)

By (7), all v-exponents of h are congruent modulo b. Since h is nonmonomial, b<=E. Also E'<=E.

If E'<E, then D<bW and

    E'! D < (E-1)! bW <= E! W.                            (16)

If E'=E, then h=c(v-beta)^E. Here beta!=0, otherwise Q is monomial. In characteristic zero the coefficients of v^E and v^(E-1) are both nonzero. Their exponent difference is one, while all exponents are congruent modulo b; hence b=1. Therefore

    D=W-aE<W,
    E!D<E!W.                                               (17)

So every commuting continuation strictly decreases the positive integer Phi. Section 2 supplies a next edge at every selected supercritical root. Consequently no infinite commuting continuation exists: after at most E_0!W_0-1 commuting steps the SAME complete pair reaches a source contact.

This also covers zero-root successors: when beta=0, the case E'=E would make h monomial, so necessarily E'<E and (16) applies.

**Theorem A (finite termination).** Every actual pair (1) at a supercritical root reaches a positive-weight noncommuting source contact after finitely many exact adapters (8), and every commuting step strictly decreases Phi=E!W.

## 6. Direct entry from the fractional-index obstruction

At the R6 strict first edge suppose

    alpha_index=T/D=A0/q

is in lowest terms, q>1, q|gcd(W,E), and q does not divide cont(Q). Since q|E,

    N_*=TE/D=A0(E/q)                                      (18)

is a positive integer. We show N_*>=2 without any slope>1 assumption.

If N_*=1 and the polynomial V of (11) has degree L>=2, its leading coefficient in (11) is lc(V)D(L-1), impossible against the constant right side. Hence L=1. Since rad(h)|V, h has one root beta and V=c(v-beta), h=c1(v-beta)^E. Then the left side of (11) is c(D-TE)=0, again impossible. Therefore N_*>=2 and

    b(kE-W)=TE-D=D(N_*-1)>0.                              (19)

Thus every actual pair in the requested nonabsorbable fractional sector enters Theorem A. The extra condition q not |cont(Q) is retained but is not needed for termination; it explains why the R6 one-step absorption argument does not already close the edge.

If the first edge is already a noncommuting source contact, proceed directly to the classification below.

## 7. Exact source-contact classification

At contact, T=(m+n)D. In angular variables the physical faces are tau^(mD)H(v), tau^(nD)K(v), with

    deg H=mE, deg K=nE,
    D(nH'K-mHK')=bC!=0.                                  (20)

H and K are squarefree and coprime: a repeated root or common root makes the left side vanish there.

Let xi_1,...,xi_N, N=(m+n)E, be all roots, with weights

    w_i=n on H-roots,  w_i=-m on K-roots.                 (21)

Then (20) is equivalent to

    sum_i w_i xi_i^r=0, 0<=r<=N-2,
    L=sum_i w_i xi_i^(N-1)!=0,                            (22)

with

    H=h0 product_H(v-xi_i), K=k0 product_K(v-xi_i),
    D h0 k0 L=bC.                                         (23)

Proof: divide (20) by HK, expand the simple partial fractions at infinity, and multiply by the monic product. Conversely (22)--(23) reconstruct (20).

Physical exponent integrality is retained exactly by

    H_j=0 unless b | (mD+aj),
    K_j=0 unless b | (nD+aj),                              (24)

with inverse monomials delta^j t^((mD+aj)/b) and delta^j t^((nD+aj)/b). Keep also h0^n=k0^m and every inherited marked condition.

The normalized contact list is finite. Order the colored roots, set xi_1=0, xi_2=1, and solve the N-2 equations (22) for r=1,...,N-2. On the proved distinct-root stratum the Jacobian in xi_3,...,xi_N is

    (N-2)! product_(i=3)^N w_i
      product_(3<=i<j<=N)(xi_j-xi_i),                    (25)

up to sign, hence nonzero. Therefore every normalized solution is isolated; the finite-type zero-dimensional algebraic set is finite. Restoring affine root normalization and the scalars gives all physical contact faces. No unproved generic minor is inverted: (25) is nonzero precisely by squarefreeness/coprimality and w_i!=0.

**Theorem B (finite contact classification).** Every terminal contact from Theorem A lies in the explicit finite algebraic lists (22)--(25), together with the physical congruences (24) and the original marked endpoint/image equations.

## 8. Opposite angular endpoint

The contact classification also controls v=infinity. Put R=H^n/K^m. From (20),

    R'=(bC/D) H^(n-1)/K^(m+1).                            (26)

Since N=(m+n)E,

    R=h0^n/k0^m
      - [bC h0^(n-1)/(D k0^(m+1)(N-1))] v^(-(N-1))
      + O(v^-N).                                          (27)

The displayed coefficient is nonzero. Thus the opposite angular endpoint has exact contact order N-1. This does not erase the lower tau rows or replace the actual U1 endpoint record; those remain separate marked equations.

For a chain whose selected centers remain the toric zero in x=u t^rho,y=t^-h, the adapter gives rho'=b rho-a, h'=bh and k'=rho'-h'>0. Any source polynomial monomial with positive t-degree then has positive u-degree. Hence both contact faces would be divisible by u, contradicting their coprimality. Such a chain must leave the toric-zero sector at a nonzero supercritical root or be impossible. This divisibility is never imposed after translating a nonzero root.

## 9. Hostile controls and failed stronger invariants

Rational/local source companions survive, as required. In particular the R6 all-index companions show that a local rational source equation alone cannot eliminate fractional denominators. They fail marked polynomial descent through actual poles.

Denominator monotonicity is false for unrestricted exact adapters: a complete local polynomial fixture can exhibit denominators 3 -> 7 -> 5 -> 1 -> 1 before contact. Thus q itself is not the well-founded invariant. Likewise Z=kE-W can increase while Phi decreases. These controls do not satisfy the initial global toric polynomial-image marks and are not Keller counterexamples.

The H5-shaped source-contact configurations remain hostile controls. Theorem B classifies rather than falsely kills them. Zero-source compositions fail C!=0; Abhyankar has a variable source rather than (1); automorphisms fail the specified common-top/root hypotheses. Negative rows and resonant constants are transported by the complete substitutions throughout.

## Status and first gap

**AUTHOR PROOF:** Theorems A and B: the nonprimitive fractional-index sector cannot persist indefinitely; Phi=E!W strictly decreases through every commuting successor, and the process reaches a finite explicit source-contact list.

**COMPUTATIONAL EVIDENCE:** `check_r7_h9_nonprimitive.py` verifies the arithmetic height descent, contact moment identities, the direct fractional entry, and hostile local controls from definitions. Finite checks are regressions only.

**FAILED ROUTE:** monotonic decrease of the fractional denominator q, and monotonicity of kE-W, are false at local/adapter scope.

**FIRST GAP for universal H9 collapse:** prove that none of the finitely classified source-contact configurations (22)--(25) has a completion satisfying the SAME global H6 polynomial-image marks, U1 opposite endpoint, negative block, and full F,G equations; or classify the permitted completions and continue them globally. The present theorem terminates the nonprimitive common-power continuation but does not claim those contact completions are empty.
