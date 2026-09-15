# R8-5: explicit toric normalization, branch divisor and full inverse degree

**Hypotheses/status.** Let k be algebraically closed of characteristic zero, and let H(z,T),K(z,T) have precisely the normalized full-contact hypotheses of `r8-h9-contact-discriminant-jet-gpt-6-astra-pro-20260916.md`: primitive weights (-a,b), weights mD,nD, highest monomials z^(mE)T^(mW), z^(nE)T^(nW), D=bW-aE>0, coprime 1<m<n, and J(H,K)=C T^p, C!=0. All new results are **AUTHOR PROOF, unreviewed**. This note gives the normalization of the WHOLE contact map. It does not identify it with the normalization of a Keller pair having only these contact initial forms.

## Working packet

TERMINAL CLAIM: exclude every marked contact completion in R8-5.
ESTABLISHED: D1--D2, including the exact binomial-defect jet; V1's full-source inequality Z>jE>=E and its no-common-zero identity. Base main 4a7add61; continuation of b4d81b2790ee374b024cb09f5865f5155d430348.
FIRST GAP: whether contact inversion of an actual marked completion can have the finite ramification computed below.
FALSIFIER: a wrong normalization ring, a missing branch divisor, or an algebraic inverse degree smaller than N after an etale pullback meeting the origin.
FORBIDDEN: integral closure = original polynomial ring; raw primitive discriminant = branch divisor; unramified sheets = disconnected global inverse; existence of an algebraic inverse = H9 exclusion.
CHECK: check_r8_h9_contact_normalization_gpt_6_astra_pro.py, with its hypotheses and predictions before execution; no Groebner basis.

Set

    g=gcd(E,W), A=E/g, B=W/g, Z=(p+1)E-W,
    e=Z/g>1, N=mnDE/b, Delta(X,Y)=Y^m-X^n.

## 1. The normalization is a coefficient-independent toric algebra

**Theorem N1.** The integral closure of k[H,K] in k(z,T) is EXACTLY

    B_contact = k[z^i T^j : i,j>=0, E*j>=W*i].           (1)

It is the cyclic quotient k[u,v]^(mu_A) for the action

    (u,v) -> (zeta^B u,zeta v),       zeta^A=1,          (2)

under the rational substitution

    z=u/v^B,               T=v^A.                     (3)

The finite contact normalization map has degree N and is finite locally free. Its fibre over X=Y=0 has exactly ONE underlying point. The proof uses normality and smoothness off the vertex, not a singularity classification.

**Proof, polynomial lift.** Substitute (3) into H,K and write the results as Hhat,Khat. A monomial z^i T^j in H has

    A*j-B*i = D(mE-i)/(bg)>=0,

because i<=mE. Thus the lift is polynomial, and likewise for K. Moreover

    Hhat(u,0)=u^(mE),        Khat(u,0)=u^(nE),
    J_uv(Hhat,Khat)=A C v^(e-1).                        (4)

The positive weights (D,bg) in (u,v) give degrees mDE,nDE. Every monomial is invariant under (2). The original Euler identity

    nD K H_z-mD H K_z=bC T^(p+1)

implies H,K have no common zero with T!=0. Equation (4) then shows Hhat,Khat have no common zero other than (0,0): when v=0 the first two equations force u=0.

**Proof, finiteness and rank.** Put R=k[u,v] and A_target=k[Hhat,Khat], a polynomial algebra by the nonzero Jacobian. Since the common zero locus is the origin, R/(Hhat,Khat) is finite-dimensional. A homogeneous basis of this quotient generates R over A_target by induction on positive weighted degree. The two polynomials form a regular sequence: a common factor would give a common curve, whereas their common zero locus is a point. The Koszul Hilbert-series identity is therefore

    HS(R/(Hhat,Khat)) =
       (1-t^(mDE))(1-t^(nDE))/((1-t^D)(1-t^(bg))).        (5)

The lift of a homogeneous quotient basis gives a surjection from a graded free A_target-module. Equation (5) makes its Hilbert series equal to that of R, so the kernel is zero. Consequently R is free of rank

    M=mnDE^2/(bg).                                     (6)

This proves finiteness without assuming an unproved normalization presentation.

**Proof, invariant ring and integral closure.** The fixed field of (2) is k(z,T): v^A=T and u=zv^B, so its degree in k(u,v) is A. An invariant monomial u^i v^k has Bi+k divisible by A; it becomes z^i T^j with j=(Bi+k)/A and Aj-Bi=k>=0. This proves (1). The invariant ring is normal: any invariant fraction integral over it is integral over R, hence belongs to R and then to its invariant ring. It is finite over A_target as a submodule of the finite module R. Its fraction field is k(z,T). Thus it is the required integral closure. Taking field degrees in (6) gives [k(z,T):k(H,K)]=M/A=N.

Averaging over mu_A is an A_target-linear idempotent on the free module R. Hence B_contact is projective, i.e. finite locally free, of rank N. It inherits a strictly positive grading with degree-zero part k. Its finite-dimensional quotient by (H,K) is therefore graded local: every positive-degree element is nilpotent. This proves uniqueness of the point over the origin. QED.

The same argument proves normality and smoothness off the vertex directly. On v!=0 the cyclic quotient is obtained by adjoining v with v^A=T, whose derivative is a unit. On u!=0 choose k0 with B*k0=1 modulo A: u^A and v/u^k0 are invariant coordinates, and the cover is again an A-th-root extension of a unit. Thus the quotient is etale locally a smooth surface off the vertex. No singularity classification at the vertex is needed.

## 2. There is exactly one ramified divisor

**Theorem N2.** The finite map Spec(B_contact) -> A^2_(X,Y) has branch locus EXACTLY Delta=0. There is exactly one ramified prime over its generic point: the escape prime of D2, with

    ramification index e=Z/g,       residue degree g.   (7)

Every other prime over every finite target divisor is unramified. Thus the ramified part of the generic fibre over Delta has total degree eg=Z, and the remaining N-Z sheets are unramified. In particular

    N-Z = D*((mn-m-n)E+1)/b > 0.                        (8)

**Proof.** The finite cover R -> A_target has Jacobian (4), so its only critical divisor is v=0; its image is Delta=0 because (X,Y)=(u^(mE),u^(nE)) and gcd(m,n)=1. The map R -> B_contact is etale away from the origin by the explicit unit-root charts at the end of N1. At the generic point v=0, u is a unit, so this cyclic quotient has ramification index one. Its image is one irreducible prime in B_contact. Its valuation on the original field is v(z)=-B, v(T)=A, exactly the primitive valuation of D2. That proposition gives (7). All other codimension-one points come from v!=0, where both maps from R are etale. There is no other ramified prime.

For completeness this is also an exact branch-LOCUS assertion, not only a codimension-one statement. Above the open target Delta!=0 one has v!=0, so R -> B_contact is finite etale and surjective there, and R -> A_target is etale by (4). Etaleness descends along that finite etale cover. Conversely the generic Delta point is ramified by e>1; closedness of the non-etale locus of a finite map includes its entire closure Delta=0. Formula (8) follows from bZ=D((m+n)E-1). QED.

The branch curve is not inferred from a discriminant of an arbitrary primitive element. Such a discriminant can contain extra collision factors, as the control in section 4 demonstrates.

## 3. An etale source pullback meeting the vertex keeps the FULL degree

**Theorem N3.** Let P,Q in k[x,y] have J(P,Q)=kappa!=0. Suppose some source point a satisfies P(a)=Q(a)=0. For ANY algebraic solution U,V of

    H(U,V)=P,                  K(U,V)=Q,               (9)

the field generated by that solution has degree EXACTLY

    [k(x,y)(U,V):k(x,y)] = N=mnDE/b.                   (10)

The normalization of this field over the source plane is ramified, with index e, above every irreducible component of Q^m-P^n=0. There is no small-degree branch selected by choosing one formal germ.

**Proof.** The Keller condition makes f=(P,Q) etale. The algebra

    C_source=B_contact tensor_(k[X,Y]) k[x,y]

is finite locally free of rank N by N1. It is normal because it is etale over B_contact: etale base change preserves normality (Stacks Project, Proposition 41.19.7, tag 025P; the hypotheses are Noetherian local rings and an etale local map). A Noetherian normal ring is a finite product of normal domains, so distinct irreducible components are disjoint. Each nonzero factor of C_source is projective of positive rank over the connected source plane, and hence is surjective over it. However the fibre over a has exactly one underlying point, by N1 and P(a)=Q(a)=0. All components would have to meet that point, so there is only one. Thus C_source is an integral domain. Its generic fibre is the degree-N field in (10); every solution (9) is an embedding of this field into an algebraic closure, not a smaller field factor.

The divisor Q^m-P^n is reduced. Indeed at the generic point of any of its components, P,Q cannot both vanish: a common divisorial zero would make the Jacobian vanish there. Therefore d(Delta) is nonzero there, and the invertible source Jacobian preserves that property. This proves squarefreeness. At each such generic point the etale base change preserves the indices of N2. The inverse field contains the entire base-changed normalization, by integrality just proved, so its escape primes cannot be discarded. Each component of the reduced pullback has a prime of index e above it. QED.

The origin-attainment premise is explicit. An arbitrary Keller pair can be translated in the target to attain (0,0) at a chosen source point. Such constant shifts do not change a positive-weight contact INITIAL form, but all original target-dependent marks must be transported; the shifted pair is not silently declared to satisfy unshifted mark equations.

## 4. Algebraic factorization exists; the obstruction must control it

Every algebraically independent P,Q has SOME finite algebraic solution (9). To see this, tensor the finite separable extension k(z,T)/k(H,K) with the field k(x,y), using H->P,K->Q. This nonzero finite etale field algebra is a product of fields. Any factor supplies U,V. Thus existence of whole algebraic contact coordinates is NOT a missing theorem and cannot be the sought contradiction. N3 determines their full degree when the source is etale and meets the vertex.

Here is an exact hostile control. Take any a>=1 and

    H=T^2*((z*T^a)^2+1),
    K=T^3*((z*T^a)^3+(3/2)*z*T^a),
    J(H,K)=-3*T^(a+4).

Choose algebraic r,V satisfying

    r^3-3*x*r+2*y=0,       V^2=x-r^2,
    U=r/V^(a+1).                                       (11)

Then H(U,V)=x, K(U,V)=y: the IDENTITY polynomial Keller pair has a whole contact factorization in a degree-six extension. The cubic is irreducible over k(x,y), since it is the defining equation for the degree-three rational function y=(3xr-r^3)/2 over k(x). Over k(x,r), x-r^2 is nonsquare (order one at that irreducible divisor), giving the second degree two. This is genuine two-variable algebraic inversion, consistent with A1 and inconsistent with any proposed blanket algebraic exclusion.

The radial coordinate satisfies

    V^6+3*x*V^4+4*(y^2-x^3)=0.                         (12)

Its primitive-polynomial discriminant has factors y^4*(y^2-x^3)^3, up to a nonzero constant, although N2 says the normalization branch is ONLY y^2=x^3. At r=0,V=1, the normalized map (r^2+V^2,r^3+(3/2)rV^2) has y=0 and Jacobian -3. This explicitly tests the extra collision factor y=0.

A second exact normalization control uses the (2,3,E=2,W=1) contact: with s=u^2,r=uv,t=v^2, its normalization is r^2=s*t, and

    X=s^2+r,       Y=s^3+(3/2)s*r+(3/8)t.

Elimination gives s^4-6Xs^2+8Ys-3X^2=0, whose discriminant is a nonzero constant times (Y^2-X^3)^2. Here N=4, e=3, g=1 and cyclic quotient index A=2; the missing sheet is unramified, not absent.

## 5. Exact checker, calibrations and first gap

The new checker passed 172 exact audits in 0.295 seconds. It builds the lifts by substitution, differentiates their complete Jacobians, checks every cyclic character and semigroup boundary in its finite regressions, reproduces the positive-weight CI ranks, and derives both eliminations and primitive discriminants. Both quadratic contact roots, both minimum-z orientations, g>1, b=1, a>b and zero rows are retained. All predictions held. The earlier 157 D1--D2 checks and 1977 hostile-control checks are separate replays, not independent review.

At the literal d=4 contact (m,n,E,W,p)=(3,10,2,1,2), the invariants are (A,N,e,g)=(2,12,5,1). Both contact roots in the (3,4,3,1,1) family give (3,9,5,1). H5 uses its own transported contact p; its original p_atlas=0 is never substituted for it. No additional H5 or B16 family is declared excluded.

FIRST GAP: the contact inverse of an actual marked completion may have exactly the normal finite cover constructed here. Nothing in the current two-endpoint argument rules out that cover, its degree N, or its branch divisor. The next needed assertion must impose a restriction on this generated extension (or its marked Rees deformation), not merely produce an algebraic factorization, which is automatic. The separate Z<=0 and slope<=1 H9 gaps remain. Universal R8-5 and JC2 are not proved; independent controller review and integration gate remain pending.

Primary background: https://stacks.math.columbia.edu/tag/025P (normality under etale maps). Finiteness, the toric presentation, rank, unique vertex and ramification are proved above; no classification theorem is used to infer them.
