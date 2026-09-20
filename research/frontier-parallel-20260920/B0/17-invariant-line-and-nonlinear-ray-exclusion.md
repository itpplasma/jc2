# B0 — Invariant-line consumer and nonlinear-ray fixed-point exclusion

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Novelty: **DERIVED-CLASSICAL-CONSUMER** for the invariant-line theorem; **NOVELTY-UNRESOLVED** for the explicit two-stage residue exclusion. No CAS, gate, Lean, or independent review was executed by the author. B0 remains open.

Pre-write main: `6dc1768b3c82dfe867629cdd474149c468f621a0`. The continuation refreshed and compared main through `0b29f37d47a931aa0812acb6a8a42151d15ba253`, `b3543966b38486504e53e605f72135169e770931`, and `34f558c8cebfa23686dc34422cb7aed25b4bd343`. The concurrent B0 packet 15 and its fresh Luna review 16 were read; neither is a mathematical premise of this proof. Their files are preserved. The latest changed PLAN B0 slice was reread.

## 0. Contract, classical input, and source scope

Keep a literal polynomial pair P,Q in C[x,y] with J(P,Q)=1. Let r,s be positive integers, C=r+s, and suppose the polynomial vector field X satisfies

    X(P)=rP, X(Q)=sQ.                                     (1)

For its canonical potential the convention is

    dS=rP dQ-sQ dP-C x dy,
    X=C x partial_x-J(S,-)
     =(Cx+S_y)partial_x-S_x partial_y.                    (2)

The source is centered at the image of its origin when invoking the RNS consequences. Centering is the explicit invertible target translation used in packets 07 and 13; no unproved source normalization is inserted.

One classical theorem is imported at its exact primary scope:

**Gwozdziewicz, Injectivity on one line, arXiv:alg-geom/9305008v1, 19 May 1993, Theorem 1.1, page 1.** Over an algebraically closed characteristic-zero field, a polynomial plane map with nonzero constant Jacobian is a polynomial automorphism when its restriction to one affine source line is injective.

Primary PDF: https://arxiv.org/pdf/alg-geom/9305008 . The statement and both pages of the proof were read, including page images. Only this theorem's statement is imported; its proof is not reproduced here. The source theorem concerns an ACTUAL affine line in the polynomial source, not a divisor at infinity, a formal branch, or a curve on an unrelated surface.

The source adaptation proved below is the implication from (1) plus invariance of a line to injectivity on that line. It does not assert that every Euler field has an invariant line.

## 1. An invariant affine source line forces invertibility

**Theorem 21.** If a polynomial vector field satisfying (1) leaves an affine source line invariant, then (P,Q) is a polynomial automorphism.

Proof. Parameterize the line as z(t)=z0+t v with v!=0. Invariance gives a polynomial D(t) such that X restricted to the line is D(t) d/dt. Put

    p(t)=P(z(t)), q(t)=Q(z(t)).

The invertible source Jacobian implies (p'(t),q'(t))!=0 at every finite t. Restriction of (1) gives

    D p'=r p, D q'=s q.                                   (3)

At least one of p,q is nonconstant. Neither can be a nonzero constant, since its eigenvalue is nonzero. Comparing degrees in the equation of a nonconstant component gives deg D=1. This also excludes D identically zero and a nonzero constant D: neither can satisfy that nonconstant polynomial eigen-equation.

Write D=alpha(t-t0), alpha!=0. Coefficient comparison after shifting t0 to zero shows that each nonzero component is a scalar multiple of a SINGLE positive integral power of t-t0. At least one of those powers is one; otherwise both derivatives vanish at t0. Thus one component is an affine linear polynomial with nonzero slope. The map t -> (p(t),q(t)) is injective. Apply Gwozdziewicz's theorem to the same affine source line. QED.

No coprimality, ordering r<s, or nonresonance of the eigenvalues is needed for Theorem 21. A component may vanish identically along the line; that case is retained and the other component is necessarily linear.

### Explicit coordinate-curve version

The same conclusion holds if a supplied polynomial source automorphism Theta maps a coordinate line onto an X-invariant curve. Conjugate the vector field and compose F=(P,Q) with Theta. Theorem 21's proof is unchanged for any nonzero constant Jacobian, so it applies to F composed with Theta on the coordinate line. If H is the polynomial inverse of F composed with Theta, the ORIGINAL inverse is Theta composed with H: F composed with Theta composed with H is the identity, and Theta composed with H composed with F is the identity. This is the corrected transport direction, not composition of H with Theta^{-1}. It uses the supplied polynomial source automorphism and its inverse for conjugation; an arbitrary rational curve is NOT silently rectified.

For example, the graph y=f(x), f polynomial, is explicitly rectified by (x,y)->(x,y+f(x)). From (2), it is invariant exactly when

    d/dx S(x,f(x))=-C x f'(x),

or, equivalently,

    S(x,f(x))=C(integral f(x) dx-x f(x))+constant.           (4)

Thus a literal identity (4) is a valid invertibility consumer with a lawful source transport, not a formal-flow claim.

## 2. Native consequences and the concurrent angular-module family

For any literal RNS Keller pair, invertibility is impossible directly from its support. If Theta=(a,b) were its polynomial inverse, a,b are nonconstant and the unique northeast corner gives

    deg P(a,b)=r(u deg a+v deg b)>=r(u+v)>1,

contrary to P(a,b)=x. This argument requires only the given rectangle-minus-corner hypothesis; no imported degree-divisibility theorem is needed.

Consequently the canonical RNS field X has NO invariant affine line and no invariant coordinate curve with a supplied polynomial rectification.

For the two original axes, (2) yields

    y=0 invariant iff S(x,0) is constant,
    x=0 invariant iff S(0,y) is constant.

Therefore both S(x,0) and S(0,y) must be nonconstant. Centering removes linear terms of S, so S must contain a pure x-power AND a pure y-power of degrees at least two.

More generally, for every b in C, S(x,b) is nonconstant in x; and for every a in C, S(a,y)+C a y is nonconstant in y. These are necessary conditions, not a claim that such an invariant line must exist.

In particular the entire class

    S=constant+xy R(x,y), R arbitrary polynomial,          (5)

is excluded from RNS. This excludes the WHOLE family in the concurrent packet
`15-astra-finite-angular-module-classification.md`,

    S=-sxy+a(xy)N+Phi(N), N=x^m y^n, m,n>=1,

not just its finite-orbit subfamily: every nonconstant power of N is divisible by xy. The result does not question that packet's reviewed finite-orbit classification or its control. It supplies a different, stronger exclusion consumer for the actual RNS application. The source adapter is exactly (5), and no arbitrary RNS potential is asserted to satisfy it.

## 3. All nonlinear terms on one positive monomial ray are impossible, even with a full quadratic part

The preceding axis test leaves potentials with both pure-axis quadratic terms. A genuinely global fixed-point calculation excludes these too when all higher terms are powers of one positive monomial.

**Theorem 22.** Let m,n>=1 and N=x^m y^n. Let Phi be a nonconstant polynomial such that Phi(N)-Phi(0) has no terms of total source degree at most two. Thus if m=n=1, require Phi'(0)=0; when m+n>=3 no additional condition is needed. Let

    S=(a/2)x^2+bxy+(c/2)y^2+Phi(N),
    X=C x partial_x-J(S,-), C=r+s,
    r,s positive integers.                               (6)

There is NO polynomial pair P,Q with J(P,Q)=1 and X(P)=rP, X(Q)=sQ.

All coefficients a,b,c are arbitrary complex numbers. Proper powers of N, arbitrary degree Phi, missing intermediate coefficients, and repeated critical roots are retained. The degree-two part of Phi(xy), when present, is first absorbed into b; Phi constant is the separate purely quadratic exception, not covered by the theorem.

### 3.1 Necessary finite eigenvalues and an infinite top orbit

The field vanishes at the origin. Under a purported eigenpair, (1) makes P(0)=Q(0)=0. Differentiating there shows its linear part

    L=[[C+b,c],[-a,-b]]

is similar to diag(r,s). In particular

    ac-b(C+b)=rs.                                        (7)

At EVERY finite zero of X, the same differentiation argument gives

    det(DX)=rs.                                          (8)

Let k=deg Phi, let zeta be its nonzero top coefficient, and put A=km, B=kn. Then A,B>0 and A+B>2. The leading derivation is

    delta=-J(zeta x^A y^B,-).

If A>=B, then for every j>=0,

    delta^j x=zeta^j product_(i=0)^(j-1)(B+i(A-B))
                 x^(1+j(A-1)) y^(j(B-1)),                 (9)

which is nonzero. If A<B, use y instead; the coefficient product is
`product_(i=0)^(j-1)(-A+i(A-B))`, again nonzero. Since delta raises ordinary degree by A+B-2>0, the same iterates are the nonzero highest-degree parts of X^j x or X^j y. Their degrees strictly increase. Thus X is NOT locally finite on C[x,y].

If ac=0, one original axis is invariant. Theorem 21 would make the eigenpair a polynomial automorphism. Every source polynomial would then be a polynomial in P,Q, hence a finite sum of X-eigenmonomials; X would be locally finite. This contradicts (9). The case ac=0 is therefore closed.

### 3.2 Retain all nonlinear terms in one scalar polynomial

Assume ac!=0. Define the actual polynomial

    theta=x^(m-1)y^(n-1) Phi'(x^m y^n).

Then the full, untruncated field is

    Xx=(C+b+n theta)x+c y,
    Xy=-a x-(b+m theta)y.

Set

    M(t)=[[C+b+n t,c],[-a,-b-m t]],
    D(t)=det M(t)=rs-[mC+(m+n)b]t-mn t^2.                 (10)

Every nonzero finite zero z=(x,y) has x,y nonzero: on y=0, the second component is -a x; on x=0, the first is c y. At such a zero t=theta(z) is a root of D. No root of D is zero by (7).

For every root t_j of D, M(t_j) has rank one and its kernel has a unique nonzero slope

    v_j=y/x=-(C+b+n t_j)/c.                               (11)

This slope is nonzero because ac!=0 and D(t_j)=0. Along that direction define the exact polynomial

    theta_j(x)=v_j^(n-1) x^(m+n-2) Phi'(v_j^n x^(m+n)),
    F_j(x)=theta_j(x)-t_j.                                (12)

It has degree

    d=(m+n)k-2>=1,

nonzero leading coefficient, and F_j(0)=-t_j!=0. This remains true when m=n=1 because Phi'(0)=0. Thus all roots of F_j are finite and nonzero, and EACH gives an actual finite zero (x,v_j x) of the original polynomial field X. No independent local jets are chosen.

### 3.3 Exact determinant at those fixed points

At a zero z on direction j, differentiate X(z)=M(theta(z))z. With A0=diag(n,-m),

    DX=M(t_j)+(A0 z)(gradient theta)^T.

Since M(t_j) has rank one and kernel C z,

    adj(M(t_j)) A0 z=D'(t_j) z.

One proof writes adj(M)=z w^T; then both sides have coefficient w^T A0 z, which is also tr(adj(M)A0)=D'(t_j). The rank-one determinant identity now gives

    det DX(z)=D'(t_j)(x theta_x+y theta_y)
             =D'(t_j) x F_j'(x).                         (13)

If D has a repeated root, D'(t_j)=0, and (12) supplies an actual finite zero contradicting (8). Hence D has two distinct roots t_1,t_2.

Equations (8) and (13) also force all d roots of each F_j to be simple, and

    x F_j'(x)=rs/D'(t_j)                                 (14)

at every one. Repeated roots have therefore been excluded by a proved contradiction, not removed by a genericity assumption.

### 3.4 Two complete one-variable residue sums contradict each other

For the polynomial F_j with d simple nonzero roots, partial fractions of
`1/(x F_j(x))` give

    sum_(F_j(x)=0) 1/[x F_j'(x)]=1/t_j.                   (15)

Indeed, the residue at zero is 1/F_j(0)=-1/t_j, and there is no x^-1 term at infinity because d>=1. Substituting (14) into (15) yields

    d D'(t_j)/rs=1/t_j,
    1/[t_j D'(t_j)]=d/rs.                                (16)

Next apply the SAME elementary partial-fraction argument to the quadratic D(t). Since D(0)=rs and its two roots are simple and nonzero,

    sum_(j=1)^2 1/[t_j D'(t_j)]=-1/(rs).                  (17)

But summing (16) makes the left side 2d/(rs). Thus 2d=-1, impossible for the positive integer d. This closes ac!=0 and proves Theorem 22. QED.

This is not the refuted claim that a general two-variable reciprocal-determinant sum vanishes. We explicitly reduced the complete fixed-point source to the actual polynomials F_1,F_2 and D, and kept the residues at zero and infinity in BOTH computations. The nonlinear coefficients of Phi are retained in (12). No missing boundary contribution is asserted to be zero without its explicit degree calculation.

## 4. Exact RNS consequence and remaining gap

For a centered RNS potential, packet 13 proves that its ordinary top homogeneous part is a power of the primitive M=x^p y^q, with p,q>0. If every monomial of total degree at least three in S were a power of M, then

    S=S_2+Phi(M)+constant

would satisfy Theorem 22. Hence an actual RNS potential necessarily has an off-central NONLINEAR monomial:

    [x^i y^j]S!=0, i+j>=3, pj-qi!=0.                     (18)

Thus quadratic transverse corrections alone cannot complete a central nonlinear potential. This restriction is in addition to the negative-angular face and its exact time test from packets 13–14, and the two nonconstant axis restrictions from section 2.

No theorem here forces an arbitrary potential into (6). The first remaining gap is the complete polynomial continuation when S has genuinely independent nonlinear directions, nonconstant axis restrictions, and a rational-time-compatible negative face. There is still no proof that the full spectral annihilator of S vanishes. The terminal B0 parent remains open.

## 5. Controls and finite Luna obligations

1. Independently verify the imported one-line theorem's exact field and source hypotheses at its primary statement. Check the polynomial line restriction (3), including a zero component and repeated/equal eigenvalues. No formal branch may replace the affine line.
2. Verify the graph identity (4), its explicit polynomial source change and inverse, and the two axis criteria. Check that the whole concurrent packet-15 family is of form (5), including a constant term in Phi.
3. Reconstruct (7) and (8) by differentiating at actual finite zeros without presuming surjectivity of the Keller map.
4. Check (9) for A>B, A=B, A<B and cases A=1 or B=1. The degree increase uses A+B>2. Purely quadratic potentials remain outside Theorem 22.
5. Derive (10)–(13) directly from the original vector field. In particular verify the signs, kernel slope, rank-one determinant, and the full theta_j polynomial rather than only its top monomial.
6. Retain D's double-root stratum and every multiple-root F_j stratum until (8),(13) exclude them. Check the case m=n=1 after absorbing Phi's linear term into b.
7. Replay both complete partial fractions (15),(17), including their opposite signs. The contradiction is 2d=-1, not an inferred sign property of complex fixed points.
8. Quadratic control: P=x,Q=y,S=-sxy has invariant axes and is an automorphism. It does not satisfy the nonlinear hypothesis of Theorem 22.
9. One-axis nonlinear control: P=x,Q=y+x^k is an automorphism with a canonical potential containing a pure x^(k+1) term. It violates m,n>0 in (6), as required. Do not extend the theorem to m=0 or n=0.
10. Full quadratic mixed control for the new fixed-point mechanism: choose m=1,n=2,r=2,s=3,a=1,b=0,c=6,Phi(T)=T. Then D(t)=6-5t-2t^2 and d=1. The source parametrization (12) supplies the actual finite zeros, and (16)–(17) would require 2=-1. This vector field is not a Keller eigenpair.

The finite items are review specifications, not execution receipts. Neither a CAS/gate PASS nor an independent mathematical review is claimed by this author packet.

## 6. Proposed bibliography addition, not a shared-file edit

The canonical literature file and a repository search for the title were consulted; the search returned no matches, which is not proof of absence. Proposed record for coordinator integration:

    id: GWO93-LINE
    author: Janusz Gwozdziewicz
    title: Injectivity on one line
    version: arXiv:alg-geom/9305008v1, 19 May 1993
    location: Theorem 1.1, page 1; proof page 2
    url: https://arxiv.org/abs/alg-geom/9305008
    read_depth: primary statement and full two-page proof, including images
    status: QUOTED-CHECKED (source theorem only)
    applicability: an actual affine source line with injective restriction
    does_not_give: existence of an invariant line or unrestricted RNS closure

The author derivation of the invariant-line adapter and Theorem 22 still require fresh Luna review. The primary theorem does not certify them automatically. Broader dynamical-system searches found related Darboux-integrability literature, not an identified theorem supplying Theorem 22; novelty therefore remains unresolved. Shared PLAN, graph, route ledger, and literature registries were not edited.
