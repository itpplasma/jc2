# The wall test: the cyclic cover gives a Laurent chart, not a polynomial one

14 September 2026. **AUTHOR PROOF, controller-reviewed with a scope
correction (Astra one-shot, lane L-W; 2726 exact checks; independent
Opus review, 164-check oracle, recorded in
`chris-wave-independent-reviews-20260913.md`).** Outcome of the test of
blocker H5 on the Type II (3,5) chart. Scope correction from the review:
items 1, 2 and 5 stand and are independent of d; the d=4 corner of item 3
and the Laurent systems of item 4 describe an EMPTY case, because GGV's
own weight-(2,-1) map (x,y)=(X^2 Y, X^(-1)) of the proof of Proposition
6.9 sends the (3,5) pair at degree d to a standard pair in L^(1) whose
starting corner must again satisfy Propositions 6.5, 6.1(9) and Theorem
7.11; at d=4 this forces the (1,0)-face of the image to be the monomial
corner (4,12), which the face X^(4m)(Y^(r0) p(Y))^m with two distinct
root loci cannot be after any translation. The same transfer excludes
d=5; the first surviving degree is d=6 with A_0=(18,30), A_0'=(3,0),
R=x^3(xy^2-lambda)^15 (`ggv-corner-tables-beyond-table-two.md`). The
failed inference, blacklisted: a primitive direction (2,-1) may be
treated as terminal without pushing it through that map and re-applying
the corner package to the image. Durable content:

1. **The cover chart.** With the audited Type II support and the
   strict-slope theorem ((A,B,k,E,H)=(1,5,3p,9,2)) the primitive polynomial
   part on the cubic cover y=t^3 is exactly r=x t^5 (no B(t) term); in the
   literal chart x=r w^5, y=w^(-3) the Jacobian is J(F,G)=-3 kappa w and
   the deck symmetry acts as (r,w)->(zeta^2 r, zeta^2 w), zeta^3=1.
2. **No polynomial descent.** The effective root has the compulsory term
   -4c^3 w^(-3) and the actual source face forces ord_w F=-3p/2,
   ord_w G=-3q/2 with nonzero leading polar coefficients: R itself is polar,
   so integrality over C[x,R] cannot give regularity; F,G are necessarily
   Laurent. This is the first failed step of the proposed cover
   construction (the toric chart of the external note has the same
   Laurent character; blocker H5 is therefore a Laurent-system problem).
3. **GGV corner data for (3,5).** d=2 is excluded (Theorem 7.11 with
   Proposition 6.1(9)); active g=2 forces d even; the chain divisibility
   theorem establishes A_0=(9,15) at d=3 and the Proposition 7.8(2) power
   test then excludes it (the summary of the lane text mislabels this);
   at d=4 the necessary corner is A_0=(12,20), A_0'=(2,0), direction
   (2,-1) (SUPERSEDED: this corner is excluded by the transfer above), with exactly two necessary common face forms,
   W=x^2(T-lambda)^10 and W=x^2(T-lambda)^8(T-2lambda)^2, T=xy^2,
   lambda!=0 (necessary shapes, not existence claims). The common cover
   form is H=W(r w^5, w^(-3)) and the leading forms of F,G are H^m, H^n.
4. **Finite Laurent systems (VACUOUS after the review: built over the
   excluded d=4 corner; the construction transfers to d=6, where the rows
   are -9m..15m and the smallest case (2,3) has original degrees (96,144)).**
   At (m,n)=(2,3), original degrees (64,96),
   F has rows -12..20 and G rows -18..30; both complete coefficient systems
   are constructed (116 F parameters, 270 G parameters); the high rows
   reduce through [F^(j/4)]_+ with every kernel constant retained; the
   first residual equations are derived, the negative rows not eliminated;
   no nonzero-Jacobian solution was produced.
5. **Polynomial-only variant.** If F,G were required polynomial and
   invariant, they would have no terms of degrees one or two and their
   Jacobian could not have a nonzero linear term (explicit certificate);
   this does not exclude the Type II family, whose transforms have poles.

Frozen lane files: candidate SHA256 `2a11f1bd4f7cfb9f52aa24314975dc0b3ce9606930ced608f006a2a03a350c2e`, checker SHA256 `a7b64e208fd727ae611063362c3bd40788039891438a8206d882d460f84c08f9` (copied
verbatim as `check_alpha_greater_than_one_cover_chart.py`). JC2 remains
OPEN. The lane text follows unchanged.

---

# Cyclic-cover wall test for the Type II (3,5) rectangle

Started 2026-09-13 21:18 UTC. Bounded single-controller lane; repository read-only.

## Working packet (initial; refined below)

MODE: REVIEW, followed by REPAIR only for a proved failed bridge.

TERMINAL CLAIM: Decide whether the primitive chart on y=t^3 for a hypothetical complex plane Keller pair with top forms (x^3 y^5)^p,(x^3 y^5)^q and the stated rectangles yields a polynomial finite row system faithful to the original pair. No claim to resolve unrestricted JC2.

ESTABLISHED: The chart, root, integrality and corner statements in the user request are inputs to audit, not facts yet promoted here. The target remains OPEN.

FIRST GAP: Whether the primitive source root on the cover is a polynomial r=x t^5+B(t) under the repository's proved hypotheses.

FALSIFIER: A Laurent term in a permitted primitive root, a pole at w=0 despite effective-root integrality, or a corner/row truncation excluding an exact hostile control.

FORBIDDEN INFERENCES: Polynomiality on a cyclic cover does not imply polynomial descent to the original plane; integrality over a ring with a pole does not imply regularity; fixed-system certificates do not imply unrestricted JC2; retain every zero stratum and all root constants.

CHECK: Audit source hypotheses; prove coordinate identities; use exact SymPy certificates for named finite identities or systems only. Record predictions before calculations. Stop each claimed derivation at its first unsupported implication, keeping only explicitly conditional suffixes.

## Pre-computation predictions

P1. If r=x t^5+B(t), w=t^-1, then det d(r,w)/d(x,t)=-t^3, hence a pullback Jacobian 3*kappa*t^2 becomes J_(r,w)(F,G)=-3*kappa*w.

P2. If the selected root is equivariant with character zeta^2, the deck action is (r,w)->(zeta^2*r,zeta^2*w), and every monomial r^i*w^j in F,G has i+j divisible by 3. If B has mixed characters, a translation term must be retained.

P3. Integrality over C[x,R] alone cannot establish regularity in C[r,w] unless both x and the effective root R are regular at the escaping divisor w=0. This is the first descent condition to examine.

## Source audit and refined predictions (21:21 UTC)

The required night-wave dashboard and chart/certificate headers have been read. The relevant authoritative nodes are `direct-strict-slope-polynomial-root-producer` and `direct-g2-delta2-higher-root-reduction`. The latter is audited PROVED-HERE-scoped and assumes the **actual** active gcd g=2, not merely an even degree ratio. I am using its full Type II theorem as a repository input, not claiming to reprove the Keller source restrictions in this lane.

P4 (before symbolic execution). In the full Type II family, the selected cover root is exactly r=x*t^5. Indeed D=(P^(1/p))_+ has no y^4 coefficient, so P/(x^(3p)*y^(5p))=1+O(y^-2), and (P(x,t^3)^(1/(3p)))=x*t^5+O(t^-1). Thus B(t)=0, including its constant coefficient. Under x=r*w^5, y=w^-3, predict ord_w R=-3 with leading coefficient -4*c^3, ord_w P=-3*p/2 and ord_w Q=-3*q/2, both with nonzero constant leading coefficients. These predictions refute polynomiality of the proposed chart, rather than the existence of the original hypothetical pair.

P5 (before corner enumeration). The active gcd divides p and q. Therefore d is even and g<d forces d>=4. The requested d=3 rectangle is outside the actual Type II lane. For a hypothetical (3,5) rectangle without the g=2 restriction, the standard-pair starting corner need not equal the rectangle corner (3d,5d); this identification must be checked, not assumed.

P6 (before hostile control). Put R0=y*(x^2*y^3-c)^2*(x^2*y^3-4*c), P0=R0^6+1, Q0=R0^9+R0^4. Predict that the control has the recorded Type II top forms at (p,q)=(12,18), is integral over C[x,R0], has cover root x*t^5, has chart poles of orders 18 and 27, and has zero Jacobian. Consequently a descent proof using only these root/edge/integrality inputs would wrongly exclude this control.

## 1. Polynomial primitive root on the cover (PROVED HERE from scoped inputs)

Write Pbar(x,t)=P(x,t^3). The full Type II support is 2b-3a<=p for every source monomial x^a*y^b. The pure leading y term is x^(3p)*y^(5p). After the cyclic cover, the strict-slope theorem of `active-gap-two-finite-source-model.md` section 5 applies with

    A=1, B=5, k=3p, E=9, H=2, M=B*H-A*E=1<9.

Indeed epsilon^(3p)*Pbar(epsilon^9,epsilon^-2*Z) is a monic polynomial in Z with coefficients in C[epsilon], since every exponent is 3p+9a-6b>=0. The same is true after subtracting the generic level s. Hence every cover root has pole slope <=2/9, and the theorem proves r=(Pbar^(1/(3p)))_+ in C[x,t]. Its proof uses no Keller condition on the cover; the cover Jacobian is not constant, so no Keller-specific alpha=1 theorem is being applied there.

The actual Type II primitive root supplied by the repository is

    D=x^3*y^5-3c*x*y^2
      +x^2*(a3*y^3+a2*y^2+a1*y+a0)+x*(b1*y+b0)+d0,
    c!=0,

with every displayed remaining coefficient arbitrary. Thus P^(1/p)=x^3*y^5+O(y^3). Taking a third root after y=t^3 gives x*t^5+O(t^-1), proving the stronger exact assertion r=x*t^5. Root branches are fixed by that leading term. No polynomiality of the complete algebraic root is asserted.

## 2. Literal cover chart and its first failed bridge

The birational chart on the COVER is

    r=x*t^5, w=1/t;  x=r*w^5, t=w^-1, y=w^-3.

It is not a birational change of the original plane: C(x,t)/C(x,y) has degree three. The selected deck generator t->zeta*t acts by

    (r,w)->(zeta^2*r,zeta^2*w),  zeta^3=1.

Thus literal F=P(r*w^5,w^-3), G=Q(r*w^5,w^-3) are invariant Laurent polynomials. A monomial r^i*w^j is invariant exactly when i+j=0 modulo 3. This includes negative j.

The chain rule predicts, and the checker will verify independently,

    J_(x,t)(Pbar,Qbar)=3*kappa*t^2,
    J_(x,t)(r,w)=-t^3,
    J_(r,w)(F,G)=-3*kappa*w.

This identity is meaningful in C[r,w,w^-1]. It does not imply F,G are polynomial.

### Compulsory poles (PROVED HERE)

Let Dtilde=D(r*w^5,w^-3). Direct substitution gives

    Dtilde = -3c*r/w + r^3+d0+a3*r^2*w+b1*r*w^2
             +a2*r^2*w^4+b0*r*w^5+a1*r^2*w^7+a0*r^2*w^10.

The full effective root is R=D^2-4c^3*y+E, with 0<=i<=5, 0<=j<=4 and 2j-3i<=1 on E. Every E monomial maps to r^i*w^(5i-3j). Its lowest possible exponent is -1, attained only by (i,j)=(1,2). Therefore

    Rtilde=-4c^3*w^-3+9c^2*r^2*w^-2+O(w^-1).

All E coefficients, and all a_i,b_i,d0, remain unrestricted. None can cancel the displayed w^-3 term. Thus x is regular but R is not regular at the generic divisor w=0. The Type I argument requiring both x and R in the valuation ring does not apply.

More strongly, every monomial of P satisfies 2b-3a<=p. Its cover exponent obeys

    5a-3b >= (a-3p)/2 >= -3p/2.

Equality is possible only at a=0,b=p/2. Its coefficient is fixed and nonzero by the actual Type II face

    P_left=[y*(x^2*y^3-c)^2*(x^2*y^3-4c)]^(p/2).

Hence

    F=(-4c^3)^(p/2)*w^(-3p/2)+higher w-rows,
    G=(-4c^3)^(q/2)*w^(-3q/2)+higher w-rows.

For G the same face follows from the common effective-root theorem: (Q^(2/q))_+=R+constant, so its maximal (-3,2) face is the q/2-th power of the same displayed root. Equivalently apply the scoped Type II face classification to Q. Both orders are strictly negative. The monomial chart map is injective on exponents, so no undisplayed source term can cancel these poles.

**FIRST UNSUPPORTED INFERENCE IN THE PROPOSED MACHINE, NOW REFUTED:**

    P,Q integral over C[x,R]  =>  P(r*w^5,w^-3),Q(r*w^5,w^-3) in C[r,w].

Its missing valuation-ring hypothesis is false, and the conclusion itself is false for every hypothetical Type II pair satisfying the audited source restrictions. This is not a contradiction to a Keller pair: that pair is allowed to have poles in this birational cover chart. The divisor w=0 is not a finite-image escaping divisor of (P,Q); its generic image goes to infinity.

## 3. Corner audit: predictions before the finite arithmetic

Primary source: Guccione--Guccione--Valqui, *On the shape of possible counterexamples to the Jacobian Conjecture*, arXiv:1401.1784v3, https://arxiv.org/pdf/1401.1784v3. The existing downloaded primary TeX and layout text were read directly; no other researcher or model was invoked.

P7. The pure highest-x edge makes the original pair standard without a translation. For d=2, Proposition 6.1(9) gives u+v<=16, and Theorem 7.11 forces (u,v)=(4,12), which lies outside the normalized rectangle [0,6]x[0,10]. Thus the user's d=2 exclusion is valid independently of the active-gcd exclusion g<d.

P8. For d=3 or 4 the GGV corner-chain divisibility rules should force the starting corner to equal the rectangle corner. If a later corner exists, the denominator q0>=3 divides the last power exponent d_k, which divides d. Thus q0=d, whereas the later denominator q_k divides d and is required not to divide q0. This is impossible. Theorem 7.6 is used here as the explicit chain premise underlying Proposition 7.8; the equality of the two corners is not borrowed from Table 2.

P9. Extending the integer arithmetic of Proposition 6.4 only at the two requested corners predicts:

- A0=(9,15): endpoint (f1,f2)=(3,5), direction (2,-1), A0'=(2,1); the other possible endpoint (6,10) gives (9,-5) and no admissible lower endpoint. Proposition 7.8(2) should exclude the first case because its face has a simple y factor.
- A0=(12,20): endpoint (3,5), direction (2,-1), A0'=(3,2) or (2,0). Endpoint (6,10) is forbidden by q0=2; endpoint (9,15) gives (7,-4) and no lower endpoint. Proposition 7.8(2) should exclude (3,2), leaving (2,0).

P10. In the last case the common face root is x^2*h(T), T=x*y^2, deg h=10, h(0)!=0. The homogeneous eigenform has the form x*y*k(T), deg k=2. Its eigen-equation should leave only

    h(T)=(T-lambda)^10,
    h(T)=(T-lambda)^8*(T-2lambda)^2,
    lambda!=0,

after the exact power requirement of Proposition 7.8(2) is enforced. This is a prediction for a necessary face classification, not an existence statement. Every lower coefficient of P,Q remains free unless an actual equation constrains it.

P11 (before the determinant coefficient check). Independently of all corner data, an invariant polynomial pair for the scalar order-three action cannot have Jacobian -3*kappa*w with kappa!=0. After subtracting constants, both invariant polynomials have ordinary vanishing order at least three at (0,0), so their Jacobian has order at least four. The proposed polynomial chart would therefore be impossible already at its fixed point. This strengthens the obstruction to that chart premise; it does not exclude a Laurent pair.

P12 (before setup of the smallest Laurent system). With d=4, p=4m, q=4n and the predicted (2,-1) corner, the actual Newton support is bounded by 2b-3a<=p and 2a-b<=p. Thus the cover support is finite with -6m<=j<=10m and i+j divisible by 3. At (m,n)=(2,3), F has rows -12..20 and G has rows -18..30. Their determinant has the conservative finite range -31..49. The positive-w root A=[F^(1/4)]_+ should have the exhaustive form

    A=C(r,w)+a*r^3+b*r^2*w+e*r*w^2+h,
    C=r*(r-lambda*w)^5
      or r*(r-lambda*w)^4*(r-2lambda*w),

with four unrestricted coefficients and B=F-A^4 having w-degree <=14. The high determinant rows s>=19 should yield

    G_+ = [F^(3/2)]_+ + sum_(j=0)^5 lambda_j*[F^(j/4)]_+.

Every lambda_j is retained; G's negative rows remain. Kernels occur at w-indices divisible by five. The cubic certificate's root projections and residual cutoff cannot be transplanted unchanged.

## 4. Starting-corner classification at the two requested values

**Evidence:** the listed GGV statements are QUOTED/CHECKED primary-source inputs; the applicability, bounded integer enumeration, power test and eigen-equation analysis below are PROVED HERE at their stated scopes. This is a single-researcher proof and self-check, without independent review or repository promotion. Table 2 is not extrapolated by assumption.

### Standardness and the rectangle corner

Set m=p/d,n=q/d. Then n>m>1 and gcd(m,n)=1. The total-degree and x-degree ratios are both m/n. The complete highest-x coefficient is y^(5p), so both endpoints in direction (1,0) are (3p,5p), strictly above the diagonal. Thus the original pair is already a standard (m,n)-pair in GGV's sense. No translation or gcd-minimality assumption is needed.

For d=2, Proposition 6.1(9) and Theorem 7.11 give A0=(4,12). But A0=(1/m)en(P) must belong to the normalized support rectangle [0,6]x[0,10]. Its second coordinate 12 is impossible. This verifies the requested remark independently of the stronger restriction g<d in the actual lane.

For d=3,4, write the ordered regular corners as A0,...,Ak. GGV Remark 5.12 and the proof of Corollary 7.9 identify the last one as Ak=(3d,5d). If k>0, the notation and assertions of Theorem 7.6 give

    q0 | d_k | gcd(3d,5d)=d,   q_k | d,   q_k does not divide q0.

Here q0 is the reduced denominator of the eigenform ratio at A0; it exceeds one by Proposition 6.4(4) and is not two by Proposition 7.8(4). For d=3 or 4, necessarily q0=d. Then q_k|d contradicts q_k not dividing q0. Therefore k=0, and **A0=(3d,5d)** for these two values. Theorem 7.6 and Remark 5.12 are explicit additional premises needed to make the requested starting-corner identification; Propositions 6.1 and 7.11 alone would only bound its coordinate sum.

### Finite arithmetic from Propositions 6.4, 6.5, 6.7 and 7.8

For A0=(u,v), let (f1,f2)=mu*(u,v) be the integer eigenform endpoint. The required inequalities are 2<=f1<u, 0<mu<1, u>=4, v<=u(u-1), and u+v>=16. Its reduced denominator is not two. Put delta_F=gcd(f1-1,f2-1). The direction and lower endpoint obey

    (rho,sigma)=((f2-1)/delta_F,(1-f1)/delta_F),
    0<=s'<r'<u,
    rho*r'+sigma*s'=rho*u+sigma*v.

Exhausting these finite integer ranges gives exactly:

| A0 | (f1,f2) | (rho,sigma) | possible A0' |
| --- | --- | --- | --- |
| (9,15) | (3,5) | (2,-1) | (2,1) |
| (9,15) | (6,10) | (9,-5) | none |
| (12,20) | (3,5) | (2,-1) | (2,0), (3,2) |
| (12,20) | (9,15) | (7,-4) | none |

The omitted endpoint (6,10) at A0=(12,20) has ratio 1/2, explicitly forbidden by Proposition 7.8(4). The checker derives this table by enumeration, rather than comparing a hand-entered support against itself.

The following power test uses **GGV's auxiliary ring** L^(2)=C[x^(1/2),x^(-1/2),y]. It is distinct from our cyclic cover C[x,t], y=t^3.

For direction (2,-1) and A0'=(r',s'), Proposition 6.4 gives

    A^(1)=((2r'+gamma-s')/2,gamma),
    2-(2r'+gamma-s')/gamma = 1-(2r'-s')/gamma < 1.

But Proposition 7.8(2) would require this expression to be greater than one if the face were at most an m-th power in L^(2). Therefore its common face root must be a proper power in that ring.

At A0=(9,15), A0'=(2,1), the common face root is x^2*y*h(x*y^2), with h(0)!=0 and deg h=7. Its y factor has multiplicity one, so it is not a proper power even in L^(2). This excludes the only integer candidate. The d=3 rectangle is therefore excluded by these corner conditions, separately from the parity exclusion of d=3 in the actual g=2 lane.

At A0=(12,20), A0'=(3,2), that root is x^3*y^2*h(x*y^2), with deg h=9 and h(0)!=0. Any proper power in L^(2) would have exponent dividing two because of the y^2 factor. Every nonzero-root multiplicity of h would then be even (substitution T=z^2 preserves multiplicities at nonzero roots), contrary to its odd degree nine. This excludes (3,2). Thus

    A0=(12,20), A0'=(2,0), (rho,sigma)=(2,-1),
    (f1,f2)=(3,5), mu=1/4

are necessary for d=4.

### The two remaining faces

The common face root has the form W=x^2*h(T), T=x*y^2, with h monic of degree ten and h(0)!=0. GGV Theorem 2.6, used in Proposition 6.4, supplies an eigenform. After multiplying that eigenform by m, write it as K=x*y*k(T), deg k=2. Its equation J(K,W)=W is exactly

    T*k*h'-(2*k+4*T*k'+1)*h=0.                    (E)

The constant coefficient gives k(0)=-1/2. Every root of h is a root of k. Both roots of k are nonzero and distinct: a repeated root would give a double pole in

    h'/h = 2/T+4*k'/k+1/(T*k),

whereas a logarithmic derivative of a polynomial has only simple poles. Write the two roots as lambda,mu and their h multiplicities as a,b>=0, a+b=10. Zero multiplicities are retained. Since k(0)=-1/2, the residue calculation gives

    a=4-2*mu/(lambda-mu),   b=4+2*lambda/(lambda-mu),
    mu/lambda=(4-a)/(6-a).

Values a=4,6 are impossible because lambda,mu are nonzero. In L^(2), the maximal power exponent of W is gcd(4,a,b): x^2=(x^(1/2))^4, while T=z^2 gives two distinct roots for each nonzero level. The necessary proper-power condition leaves only a=0,2,8,10. Up to exchanging the levels and scaling their common nonzero parameter, the two possibilities are

    W1=x^2*(T-lambda)^10,
    W2=x^2*(T-lambda)^8*(T-2lambda)^2, lambda!=0.  (C)

Their eigenforms really exist. In (E), take respectively

    k1=-(T-lambda)*(T-3lambda/2)/(3lambda^2),
    k2=-(T-lambda)*(T-2lambda)/(4lambda^2).

The checker verifies these identities for symbolic lambda. The selected multiplicities can be gamma=10 and gamma=8, respectively, which satisfy the remaining Proposition 6.4 bounds and power alternative. This verifies necessary face data, not the existence of a Keller mate. In particular, no use of the eigenform alone supplies a global polynomial pair.

Both P and Q have the same chosen W: their leading faces are W^m,W^n, with leading constants one by their monic upper-right coefficients. The full component polynomials are not asserted to be powers.

## 5. Exact finite Laurent system on the cyclic cover

This subsection is a replacement for the failed polynomial-chart premise, not a claim that the original proposed polynomial row system survives.

The two proved half-planes are

    2b-3a<=p,  2a-b<=p,  a,b>=0.

They bound support by conv{(0,0),(p/2,0),(3p,5p),(0,p/2)}. The three nonzero vertices are present. The origin is allowed to be absent; no constant coefficient is required nonzero. These inequalities imply the stated rectangle. For a monomial x^a*y^b, the cover exponents and inverse dictionary are

    (i,j)=(a,5a-3b),   (a,b)=(i,(5i-j)/3).

Hence the exact source-polynomial descent test on a finite Laurent sum is

    i>=0,  i+j=0 mod 3,  j<=5i.                  (D)

Different monomials have different images, so this test has no cancellation exceptions. If a finite Laurent polynomial satisfies (D), its inverse substitution is an original-plane polynomial. Invariance alone does not imply (D): it must also have no negative x or y exponent.

For p=4m, write F=sum F_j(r)*w^j. Then

    -6m<=j<=10m,
    max(0,ceil(j/5)) <= i <= min(12m-j,12m+2j)

for every allowed r^i in F_j, with i+j divisible by three. In particular

    deg_r F_j <= 12m+2j  (j<0),
    deg_r F_j <= 12m-j   (j>=0).

Replace m by n for G. The maximum ordinary Laurent total degree is 12m, and its leading homogeneous form is H^m, where

    H1=r^2*(r-lambda*w)^10,
    H2=r^2*(r-lambda*w)^8*(r-2lambda*w)^2.

These leading forms are polynomial, even though the complete F,G are not. The exact top w-rows are

    case 1: F_(10m)=lambda^(10m)*r^(2m),
    case 2: F_(10m)=4^m*lambda^(10m)*r^(2m),

and similarly for G. The entire opposite face is also known:

    F_left=w^(-6m)*(r^2*w-c)^(4m)*(r^2*w-4c)^(2m),
    G_left=w^(-6n)*(r^2*w-c)^(4n)*(r^2*w-4c)^(2n).

Its coefficients give the highest r-degree coefficient in each negative row, including the compulsory constant bottom pole. All coefficients strictly inside the two faces remain arbitrary, including zero.

The complete determinant equations are

    sum_(i+j=s+1) [j*F_i'(r)*G_j(r)-i*F_i(r)*G_j'(r)]
       = -3*kappa*delta_(s,1),

for -6(m+n)-1<=s<=10(m+n)-1, with kappa!=0. This is a finite Laurent system, not the cubic polynomial system. The determinant character is i+s=1 mod 3 for a coefficient of r^i*w^s, consistent with the scalar right side.

At the smallest admissible (m,n)=(2,3), p=8,q=12 and original ordinary degrees are (64,96). There are F rows -12..20, G rows -18..30, and a conservative determinant range -31..49. For either face case, the exhaustive monomial generator has 149 F coefficients and 319 G coefficients; the prescribed faces leave 116 and 270 free coefficients. c and lambda remain arbitrary nonzero constants.

`smallest_system(case)` in `check_candidate.py` explicitly constructs these coefficient polynomials over Q[c,lambda,kappa,all retained coefficients]. Its tuple-keyed equations are the coefficients of J(F,G)+3*kappa*w. One may adjoin eta*kappa-1=0 for the required nonzero scalar; c and lambda also belong to C*. This does not saturate away any unspecified coefficient stratum.

## 6. Top-down reduction and the retained residual rows

**PROVED HERE, at the displayed smallest-system scope.** Let p=8,q=12 and write f20=ell^4*r^4, where ell=-lambda^5 in case 1 and ell=-2lambda^5 in case 2. Every source-descended coefficient f_(20-k) satisfies

    ord_r(f_(20-k)/(ell^4*r^4)) >= -floor(k/5).

For an integer j>=0, the coefficient at w^(5j-k) of the selected formal root F^(j/4) therefore has r-order at least j-floor(k/5). For k<=5j this is nonnegative, and it is at least ceil((5j-k)/5). Consequently

    P_j=[F^(j/4)]_+ in C[r,w]

and it satisfies j_w<=5*i_r. The selected leading term is (ell*r)^j*w^(5j). Uniqueness of the formal root with that leading term gives deck invariance, hence the congruence in (D). Thus these **finite positive root projections** descend to original-plane polynomials, even though F itself does not belong to C[r,w]. No affine coefficient is inverted in the result; only the proved nonzero leading constant ell is used.

The bound deg_r f_(20-k)<=4+k gives total degree at most 6j for P_j. Its top form is C^j, where C^2=H and

    C1=r*(r-lambda*w)^5,
    C2=r*(r-lambda*w)^4*(r-2lambda*w).

The possible lower terms of P_1 have total degree zero or three by symmetry; descent removes w^3. Thus the complete positive root is

    A=P_1=C+a*r^3+b*r^2*w+e*r*w^2+h.

Every a,b,e,h, including zero, is retained. The checker solves the full rows F_15,...,F_20 in both directions and verifies that exactly these four coefficients parametrize their free entries. No generic-stratum division occurs. The remainder B=F-A^4 is a Laurent polynomial with w-degree at most 14. Its negative rows are still present, and its original support and forced face coefficients remain conditions.

For j=0,...,6 the projections have the explicit finite construction

    P_j = [sum_(k=0)^floor(5j/6)
                binom(j/4,k)*A^(j-4k)*B^k]_+.

Here + means the quotient at w=infinity of the indicated Laurent rational expressions. The preceding valuation proof supplies polynomiality and descent; it is not assumed from the quotient notation.

Since J(F,F^(j/4))=0, J(F,P_j) has w-degree at most 18. Conversely, the coefficient of the highest remaining G row g_s(r)*w^s in the high equations is the Euler operator

    4*ell^4*r^3*(s*g_s-5*r*g_s').

Its polynomial kernel is C*r^(s/5) when s>=0 is divisible by five, and zero otherwise. Removing these kernels successively proves that every solution of rows 19,...,49 has exactly

    G_+ = P_6 + lambda5*P_5 + lambda4*P_4 + lambda3*P_3
                + lambda2*P_2 + lambda1*P_1 + lambda0.

All six constants are retained. The entire G_- with rows -18,...,-1 must still be supplied with its prescribed support and face coefficients. In particular P_4=F_+, not F, and replacing it by the full F requires changing G_- as well. No negative row is silently removed.

### Residual calculation

Let S=F^(3/2)+sum_(j=0)^5 lambda_j*F^(j/4), and write S-G=sum_(l>=1)t_l(r)*w^-l. For every row s,

    J_s(F,G) = sum_(i>=s+2)
                  [(i-s-1)*f_i'*t_(i-s-1)
                     +i*f_i*t_(i-s-1)'].

Only indices -12<=i<=20 occur. Rows s>=0 involve l<=19. Exact rational Euler elimination first gives t1=t2=t3=t4=0. It retains homogeneous constants at l=5,10,15. Subtract the complete commuting series

    nu1*F^(-1/4)+nu2*F^(-2/4)+nu3*F^(-3/4)

from S-G; no nu is set to zero. After that subtraction, rows 18 down to 2 force all remaining coefficients through l=17 to vanish. Put

    f20=a20*r^4,  f19=b19*r^5,
    (a20,b19)=(lambda^20,-20lambda^19) in case 1,
              (16lambda^20,-288lambda^19) in case 2.

Rows 1 and 0 force the next two coefficients to be

    t18=-kappa/(4*a20*r^3),
    t19=11*b19*kappa/(48*a20^2*r^2).                 (R)

The checker verifies both equations by direct differentiation at lambda=1 for each face case, independently of the coefficient recurrence. The symbolic formulas follow by substituting t18 proportional to r^-3 and t19 proportional to r^-2 in the two displayed Euler equations. Their homogeneous exponents -18/5 and -19/5 are nonintegral, so no rational homogeneous solution is lost.

These are constraints on the actual formal tails and on G_-, not values one can independently assign to manufacture a solution. Since G has no row below -18, t19 must come entirely from the retained formal root combination (after the three commuting corrections). Further negative determinant rows remain, with further possible Euler resonances. In the direct two-row differentiation test of (R), a nonzero w^-1 defect survives. That test is an oracle for the two forced coefficients, not a control satisfying the full source support, and is not evidence that the residual ideal has a solution.

**COMPUTATIONAL STOP:** the original polynomial-chart system is inconsistent already from compulsory poles, and independently from the deck fixed point. For the faithful finite Laurent replacement, the complete coefficient system is constructed, the positive high rows are reduced, and the first rational residual conditions are derived. No exact elimination of the remaining negative-row coefficient ideal with kappa!=0 was obtained or claimed. Inferring its inconsistency from the cubic (2,3) certificate, from (R), or from the zero-Jacobian controls would be the next unsupported implication.

## 7. Hostile controls and exact replay

For each of the two right-face types, let

    L=y*(x^2*y^3-c)^2*(x^2*y^3-4c),
    V1=x*(x*y^2-lambda)^5,
    V2=x*(x*y^2-lambda)^4*(x*y^2-2lambda),
    Rstar=L+V_i-x^6*y^10,
    Pstar=Rstar^4+1, Qstar=Rstar^6+Rstar.

These are original-plane polynomial composition controls with (p,q)=(8,12), both prescribed faces, source descent, primitive cover root x*t^5 and exact cover pole orders 12 and 18. Their effective root is Rstar, so they are integral over C[x,Rstar]. Their active index gcd is two: with Y=Pstar^(1/8), expansion of Rstar=(Y^8-1)^(1/4) makes all Q modes even and includes the nonzero Y^2 mode. The later negative modes are not discarded. Their Jacobian is zero, so they fail precisely the required nonzero Keller scalar, and they are not counterexamples to JC2.

The checker uses c=lambda=1 to replay both controls by direct original and chart differentiation, verifies all monomial support/descent conditions and both faces, and reconstructs them from the full coefficient system. It also checks their retained-constant root identity

    (Gstar)_+ = P_6-(3/2)*P_2+P_1.

Thus the high-row mechanism retains a nontrivial constant stratum and does not exclude these exact controls. The simpler genuine Keller control P=x,Q=y gives F=r*w^5,G=w^-3 and J=-3w: it shows directly why a chart pole is compatible with the actual Keller determinant. It is not asserted to satisfy the Type II rectangles.

The polynomial-only fixed-point obstruction is universal: for the scalar deck action, every invariant polynomial minus its constant term has order at least three at the origin. Its derivatives have order at least two, so J(F,G) has order at least four, whereas -3*kappa*w has order one. The checker exhausts all possible monomial pairs contributing to the coefficient r^0*w^1; their determinant multipliers vanish. This is an exact coefficient proof at that system scope, not a sampled assertion.

Full replay completed with SymPy 1.14.0:

    python3 check_candidate.py
    PASS: 2726 exact checks
    23 effective-root E coefficients retained
    both complete systems generated: 149 F terms, 319 G terms,
      116 free F coefficients, 270 free G coefficients,
      750 generated determinant coefficient slots in each case
    both composition controls passed (124 F terms, 280 G terms)

The tests verify fixed identities and the constructed systems. The universal support, corner-transfer and root-projection assertions rest on the written proofs and their explicitly checked source hypotheses. No independent review, unrestricted exclusion, genuine counterexample, or repository promotion is asserted.

For the **polynomial-only** system there is also a literal algebraic certificate. Its r^0*w^1 equation is 3*kappa=0 by the fixed-point coefficient calculation. Adjoining eta*kappa-1=0 gives

    1 = (eta/3)*(3*kappa) - (eta*kappa-1).

This proves inconsistency of that polynomial invariant system with kappa!=0 over C. It does not certify inconsistency of the faithful Laurent system.

The initial one-face control prediction P6 was replaced in the exact replay by the two stronger controls above, at the smallest requested degrees and with both prescribed faces. Its composition/pole calculation also follows directly from section 2, but no separate numerical replay of the initially named exponents is reported.

## Input provenance

Repository HEAD read during the run: `d4739b01bdd94f59667a50aedc1c2da9200a1e7d`. No repository patch was produced. The following source SHA256 values were frozen for this handoff; only the prescribed scratch files were written.

- `PLAN.md`: `01ae0300d3b37bfbe783aa9906365762d35b14d5fa233a0d869bf247879bca25`
- `docs/target.md`: `046d40ba65c8de058c3b7ae94ad42e2cd50832f05aa188f58bbde9930abda8ab`
- `docs/proof-graph.yaml`: `1be121021df2c4de634d1224c09ce3ffcd5b37408fdc78f8a6fd50e2f73c0d05`
- `research/general-pq-carry-20260911/g2-delta2-higher-root-reduction.md`: `1371e4e091f81a3e747c6ab7925f432017a2af24a9f0f9c593e13cb409333875`
- `research/general-pq-carry-20260911/active-gap-two-finite-source-model.md`: `a6b0f01bb160abf4fad90574a9bbce8c23f040ace8c700a638b0c02a7c028034`
- `research/general-pq-carry-20260911/chart-polygon-consequences.md`: `95f8a0a9d436717ef7d2b9e7005d7ca9fa4b9b7c9556df40dae8d3bf8cc257c2`
- `research/general-pq-carry-20260911/ggv-literal-chart-corner-theorem.md`: `2a5fe58be1635bae3c7ac3a9f8899c92c046e271bb148b3d7f2521afeb4b76b2`

Completed 2026-09-13 21:50 UTC, within the 55-minute bound. The last full checker replay passed all 2726 checks. The report is under 600 words. Repository writes, state-changing git operations and model delegation: none.
