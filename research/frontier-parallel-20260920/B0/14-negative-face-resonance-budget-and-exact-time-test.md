# B0 — Negative-face resonance budget and complete rational-time test

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Novelty: **NOVELTY-UNRESOLVED**. The rational differential equation is derived here; no claim is made that rational integration or character projection is new. The source adapter is Theorem 17 of packet 13, also AUTHOR-PROOF. No CAS, gate, Lean, or independent-review run is claimed.

Pre-write main: `675f6a128afd8b57974513572ec2c8ead86aa9d8`. Comparison from our packet-13 commit `1c44267c2ee3cd278fc17aad46082e20726d70df` changes only C0/E files. Packet 13 was remotely verified with blob `a4c716e755fb7e7d776f6be39de002eefed0d385`.

## 0. Contract and scope

CLAIM: every forced negative angular face of the actual canonical RNS potential satisfies the explicit resonance budget below, and its rational-time condition is equivalent to one finite polynomial linear identity. Entire nonresonant families are excluded in arbitrary degrees and with arbitrary higher-angular tails. The resonant families are retained, with exact rational-time controls.

SOURCE: the same centered original polynomial pair as packet 13. All axes, zero coefficients, nonprimitive centers, and colliding/repeated face roots remain. This is not a bounded passport enumeration and not a replacement of the original pair by its face.

CONSUMER: packet 13 forces a negative face AND supplies a rational time for it. Failure of this packet's necessary budget or exact polynomial test therefore contradicts the original polynomial eigenpair. Passing the test does NOT supply the original mate, global finite orbit of S, or a coordinate operation.

FIRST REMAINING GAP: monomial faces and the rational-time-compatible resonant/interpolation strata must still be coupled to the complete higher rows of the actual S and P,Q. No terminal red parent is removed.

## 1. Orientation and the exact shape of the negative face

Write d=gcd(u,v), p=u/d, q=v/d. First suppose p<q. Then the angular weight of packet 13 is a positive multiple of

    w=(q,-p), sigma=q-p>0,
    T=x^p y^q.

The negative face h=in_min,w(S) has the unique form

    h=x^a y^b f(T), a,b>=0, f in C[T], f(0)!=0,
    D=pb-qa>0, w(h)=-D.                                  (1)

Factor out the coordinatewise smallest monomial of the homogeneous face to obtain (1). In particular b>a and b>0. The face is not assumed primitive. Write

    rho=(b-a)/D>0, lambda=(q-p)/D>0,
    f(T)=c product_j (T-alpha_j)^(m_j),                    (2)

where the alpha_j are distinct and nonzero, m_j>=1, and c!=0. The empty product, meaning a monomial h, is allowed.

If the original primitive exponents satisfy p>q, use the explicit source interchange (x,y)=(Y,X) and replace Q by -Q(Y,X), P by P(Y,X). This restores J=1, swaps u,v, and changes beta to -beta without changing r,s or ordinary degree. The fresh potential obeys

    S_new(X,Y)=-S_old(Y,X)-(r+s)XY

up to a constant. The correction XY has angular level one, so the negative face is simply transported with its sign. Thus the argument covers both original orientations; it does not silently compare potentials in different coordinates.

Packet 13 supplies

    R in C[x,y,1/h] with J(h,R)=1.                         (3)

The remainder of this note characterizes (3) for (1).

## 2. Exact character reduction; no unproved genus implication

**Theorem 18.** For h in (1), the following are equivalent:

1. J(h,R)=1 for some R in C(x,y);
2. J(h,R)=1 for some R in C[x,y,1/h];
3. there is B(T) in C(T) satisfying

       T B'+(rho+lambda T f'/f) B=1.                       (4)

Given B, the actual rational time is

    R=-xy B(T)/(D h).                                     (5)

### Proof of the character reduction

The functions T and h are algebraically independent. The field C(x,y) is cyclic of degree D over C(T,h). Indeed, choose integers v,z with pz-qv=1 and put Z=x^v y^z. Then C(x,y)=C(T,Z), and x^a y^b=T^m Z^D for an integer m. Thus

    Z^D=h/(T^m f(T)).

This polynomial is irreducible over C(T,h), for example by its h-adic valuation, and roots of unity give its D automorphisms. This argument remains valid when h is a proper power as a polynomial in x,y: h is the transcendental base variable in C(T,h). No geometric irreducibility of a special fiber is being inferred.

On the generic h-fiber,

    J(h,T)=-D h T/(xy),
    dR=-xy dT/(D h T).                                   (6)

The cyclic group fixes T,h, and xy is a character eigenvector. Averaging an existing rational primitive R into that character gives another primitive of the right side of (6). The character eigenspace is xy*C(T,h), so the averaged primitive is xy*B0(T,h).

The integral-power identity

    (xy)^D=T^(b-a)(f(T)/h)^(q-p)

gives, with h held constant,

    dlog(xy)=(rho/T+lambda f'/f)dT.

Substitution into (6), and B=-D h B0, gives (4) over C(h)(T). The pole and degree argument in section 3 puts B in a fixed finite-dimensional space with defining equations over C. A linear system over C consistent over C(h) is consistent over C, so a solution B in C(T) exists. Equivalently one may specialize a rational solution's h-dependent coefficients at a value where they are all defined.

Conversely, direct differentiation of (5) using the displayed integral-power identity proves J(h,R)=1 whenever (4) holds. Section 3 shows that B has poles only at T=0 and the roots of f. Roots of f already lie on h=0. A pole at T=0 is possible only when rho is a positive integer, and has order at most rho. If a>0, both coordinate axes already lie on h=0. If a=0, then rho=1/p; integrality forces p=1 and the possible T-pole is simple. Multiplication by xy cancels its x denominator. Hence (5) has no finite pole away from h=0 in every case, proving the localization assertion. QED.

The finite cyclic action is used only on this explicit FACE field. No such symmetry of the original complete affine Keller source is claimed.

## 3. All finite poles, the infinity value, and the resonance budget

Set beta_j=lambda*m_j. Call alpha_j resonant exactly when beta_j is a positive integer. Define

    e0 = rho if rho is a positive integer, and 0 otherwise,
    ej = beta_j if beta_j is a positive integer, and 0 otherwise,
    V(T)=T^e0 product_j (T-alpha_j)^ej,
    L=deg V=e0+sum_j ej,
    N_nr=#{j: beta_j is NOT an integer}.                   (7)

V is monic. Do not replace these tests by floors or by numerical rounding.

**Theorem 19.** Every rational solution B of (4) has:

- no pole outside 0 and the alpha_j;
- at 0, either no pole or a pole of order exactly rho, the latter possible only when rho is an integer;
- at alpha_j, either no pole or a pole of order exactly beta_j, the latter possible only when beta_j is an integer;
- a finite nonzero value at infinity,

      B(infinity)=1/(rho+lambda deg f);

- a simple zero at every nonresonant alpha_j, with

      B'(alpha_j)=1/[alpha_j(1+beta_j)].                   (8)

In particular

    B=A/V, deg A<=L,
    N_nr<=L.                                             (9)

### Proof, including every exceptional pole stratum

At a finite ordinary point of the ODE, a pole of order k>0 would make the derivative term's pole strictly worse than every other term, so it is impossible.

At alpha_j!=0, a pole of order k has leading coefficient multiplied by alpha_j*(-k+beta_j). Therefore a pole can survive only when k=beta_j is an integer. If B is regular there, the logarithmic coefficient beta_j/(T-alpha_j) forces B(alpha_j)=0. Writing B=c(T-alpha_j)^v+... with v>=1, equation (4) and its nonzero right side force v=1 and alpha_j(1+beta_j)c=1. This gives (8). It also applies at a resonant root when the chosen solution is regular, but only nonresonant roots are automatically in that branch.

At 0, f(0)!=0, and the leading pole coefficient is multiplied by -k+rho. Thus the only possible pole order is the positive integer rho. If B is regular, B(0)=1/rho.

At infinity, write the leading term as c T^m with m an integer. Since f'/f=(deg f)/T+O(T^-2), the leading coefficient on the left is (m+rho+lambda deg f)c. If m>0 it cannot vanish because all three terms except possibly m are positive and m is positive. If m<0 the left side tends to zero, contrary to the right side one. Thus m=0 and the stated infinity value follows.

The pole restrictions give the denominator V; boundedness at infinity gives deg A<=L. The numerator A must vanish at every nonresonant alpha_j, which is not a zero of V. Those distinct simple required zeros imply N_nr<=L. No squarefree assumption on f was used. QED.

This budget retains zero roots by extracting them into the monomial x^a y^b BEFORE factoring f. It retains collisions by using the actual multiplicities m_j of distinct roots. Resonant poles are retained, not incorrectly required to vanish.

## 4. A complete finite polynomial test, not just the necessary budget

**Theorem 20.** Rational time for h is equivalent to the existence of a polynomial A(T), deg A<=L, satisfying the literal polynomial identity

    T f (V A'-V' A)
      +(rho f+lambda T f') V A
      =f V^2.                                            (10)

This is a finite LINEAR coefficient system for A, with no bound inferred from a truncated expansion. Every solution gives the exact time (5) with B=A/V. Conversely sections 2–3 prove that every rational time produces a solution within this degree bound.

The leading coefficient of A is 1/(rho+lambda deg f) because V is monic; in particular deg A=L. The zero and derivative constraints (8), the full coefficient identity (10), and the actual pole strata can be checked independently. A mere solution of the inequality (9) is insufficient.

A certificate excluding (10) rejects the actual canonical-potential face through packet 13. It does not identify arbitrary local Laurent polynomials with the complete original mate pencil. The only native-to-face map used is the proved lowest-weight map in packet 13.

## 5. Unbounded exclusions with an explicit native consumer

### 5.1 No resonance anywhere

If rho is not an integer and no lambda*m_j is an integer, then L=0. Thus f must be constant. Every nonconstant f in this stratum is excluded, regardless of its degree or the number of higher-angular terms in the full S.

If rho is an integer and no lambda*m_j is an integer, then the number of distinct roots of f is at most rho.

A useful root-free sufficient condition for exclusion is

    deg f>=1 and rho+lambda deg f<=1.                      (11)

Indeed (11) forces 0<rho<1 and 0<lambda*m_j<1 for every root. Then L=0 and N_nr>=1. In terms of the northeast exponent (A_top,B_top) of h, (11) is (B_top-A_top)/D<=1.

### 5.2 Axis-anchored faces in arbitrary primitive directions

For

    h=y^k f(x^p y^q), k>=1, q>p>=1, gcd(p,q)=1,

we have D=pk, rho=1/p, lambda=(q-p)/(pk).

If p>1 and every (q-p)*m_j/(pk) is nonintegral, EVERY nonconstant f is excluded. In particular a squarefree nonconstant f is excluded whenever (q-p)/(pk) is nonintegral.

If p=1 and no (q-1)*m_j/k is integral, f can have at most one distinct root. In the frequently used angular direction (p,q)=(1,2), every face

    h=y^k f(xy^2), k>=2, f squarefree, deg f>=2             (12)

is excluded.

These are all-degree statements about a literal negative face of S. They apply for arbitrary r,s and arbitrary d in H=(x^p y^q)^d; they are not limited to the small q=3 calibration. The source adapter requires that the displayed h really be the lowest angular part of the freshly centered S.

For example, with M=xy^2, the face h=y^2(M^2-1) in

    S=c M^ell+y^2(M^2-1)+(higher angular levels), c!=0,

is impossible for a polynomial Keller eigenpair when it is the minimum face. For ell>=3 its displayed monomials fit the central [0,ell] x [0,2ell] rectangle, so this tests genuine potential-support configurations, not a face discarded merely for leaving the rectangle. No actual Keller pair realizing this S is asserted.

## 6. Exact surviving families: why the budget cannot close B0 by itself

### Monomial control

If f is constant, B=1/rho solves (4), and

    R=-xy/[(b-a)h]

is a rational time. Monomial negative faces remain compatible with this test.

### One nonresonant root can survive

For p=1,q=2, h=y^k(T-alpha), T=xy^2, alpha!=0, k>=2,

    rho=1, lambda=1/k,
    B=(T-alpha)/[(1+1/k)T]

solves (4). The pole at T=0 is exactly the allowed rho=1 resonance. Thus the requirement of TWO roots in (12) is load-bearing.

### All finite face-root exponents resonant

Suppose every beta_j=lambda*m_j is an integer. Put

    G(T)=product_j (T-alpha_j)^beta_j=sum_i g_i T^i,
    H0(T)=sum_i g_i T^i/(rho+i), B=H0/G.                   (13)

All rho+i are nonzero because rho>0. Since T H0'+rho H0=G and G'/G=lambda f'/f, (13) solves (4) exactly. This constructs an entire unbounded rational-time-compatible resonance class.

A primitive, two-root example is

    p=1,q=3, h=y^2((xy^3)^2-1),
    T=xy^3, D=2, rho=1, lambda=1,
    B=(T^2-3)/[3(T^2-1)], R=-xy B/(2h).

Both roots are simple, but both are RESONANT. This h is not a proper polynomial power, and it has an exact rational time. Hence squarefreeness alone is not an obstruction outside the nonresonant arithmetic hypothesis.

Every displayed control is a FACE Hamiltonian with a rational time. None is a polynomial Keller pair, a polynomial mate for the original P, or a counterexample to JC2. The next native recurrence must distinguish their full-source continuations; this packet does not pretend it has done so.

## 7. Finite Luna obligations and dependency scope

1. Reconstruct packet 13's actual-source face producer before using any exclusion here. Both packets remain AUTHOR-PROOF until fresh review.
2. Check the explicit orientation transport S_new=-S_old(Y,X)-(r+s)XY, including beta and Jacobian signs.
3. Check (1), the degree-D cyclic extension, the character of xy, and the integral-power logarithmic identity. A root cover used for a FACE cannot be called an automorphism of the full Keller source.
4. Verify J(h,T)=-D h T/(xy), equation (4), and the sign in the decoder (5) by independent native differentiation.
5. Audit finite ordinary points, T=0, every repeated nonzero root, and infinity separately. Integer resonances must not be rounded or dropped. Include solutions regular at a resonant point.
6. Reconstruct V,L and the polynomial identity (10). Check the coefficient system against direct rational differentiation, and mutate an exponent to a noninteger resonance to verify that the pole branch is rejected.
7. Check the no-resonance exclusions, both p=1 and p>1, and the root-free sufficient condition (11). Test the monomial, one-root, and primitive two-root resonant controls above at their actual scopes.
8. Keep every higher-angular term of S in the source adapter: they are discarded only from the STRICTLY lowest Hamiltonian symbol, by the all-order proof of packet 13. They have not been shown irrelevant to full B0 closure.

No shared PLAN, graph, route ledger, or bibliography was changed. Proposed integrations and literature comparison belong in the final lane handoff. No terminal red node is removed; the necessary negative-face class has been narrowed and now has a complete exact rational-time test.
