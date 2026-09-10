# Signed-weight strip and marked diagonal resonance

10 September 2026. Input main: `2af76efc2afc0b57ccb71775ba80d6bea960f0f4`.

**Status: AUTHOR PROOF, independent review pending. Unrestricted JC2 is NOT proved.** The pointwise all-degree result below removes a strip of previously allowed support and bounds every normalized pole. It does not prove the required resonance regularity, a polynomial degree reduction, or the original inverse-residual radical certificate. This is a research addendum; `PLAN.md` remains the sole live dashboard.

## 1. An all-degree signed-weight strip

Assume the aligned two-line hypotheses supplied by the existing packet: P,Q are complex polynomials, [P,Q]=c != 0, their ordinary top forms are (x^alpha y^beta)^p and (x^alpha y^beta)^q, their supports lie in the rectangles [0,alpha*p] x [0,beta*p] and [0,alpha*q] x [0,beta*q], and their leading y coefficients are x^(alpha*p) and x^(alpha*q). Here 0<alpha<beta, gcd(alpha,beta)=1, and p,q are positive. No coprimality of p,q is assumed.

**Theorem.** Every support point (i,j) satisfies

    j-i <= (beta-alpha)*p       for P,
    j-i <= (beta-alpha)*q       for Q.                         (1)

### 1.1 Rational leading slices for signed weights

Use the integer weight (-r,s), where 0<r<s and gcd(r,s)=1. Its weight sum is sigma=s-r>0. Suppose the highest form of P is H^e, where H is a primitive polynomial (not a proper power) of positive weight N. Scalars can be absorbed into H.

The usual binomial expansion supplies T=P^(1/e), with highest form H, in the completion of C[x,y,H^-1] in decreasing weight. We only use finitely many leading subtractions. If a homogeneous rational R of weight M satisfies [H,R]=0, then

    R^N/H^M is constant.                                      (2)

Indeed the Euler field E=-r*x*d/dx+s*y*d/dy gives E(H)=NH and E(R)=MR. The bracket identity makes dR proportional to dH; applying E gives dR=(MR/(NH))dH. Both partial derivatives of R^N/H^M therefore vanish. Unique factorization and the gcd-one multiplicity vector of H imply N divides M and R is a constant multiple of H^(M/N). This proves the needed centralizer statement without extending the constants to C(x).

Starting with Q, subtract the corresponding constant multiple of T^(M/N) whenever the remainder has weight M>sigma-eN. The leading bracket must vanish at each such step. Each subtraction strictly decreases an integer weight and preserves [P,remainder]=c. The process cannot pass below sigma-eN, since then its bracket would have strictly negative weight. Thus at its finite stopping point the leading remainder R0 has weight sigma-eN and

    [H^e,R0]=c.

Consequently S=H^e R0 is rational homogeneous of weight sigma and satisfies

    [S,H]=-(c/e)H.                                           (3)

No truncated pair has been declared a Keller pair, and no rational subtraction has been declared a polynomial automorphism.

### 1.2 The signed rational-slice obstruction

Suppose the largest-y monomial of H is x^A y^D, where D>A>=1. Put N=sD-rA>0. On the temporary cover x=z^r, Y=z^s y, write

    H=z^-N f(Y),       S=z^(r-s) a(Y),

where f is a polynomial of degree D and a is rational. Original polynomiality of H and N>0 imply f(0)=0: a Y^0 term would require a negative x exponent. Equation (3), including the Jacobian factor r*z^(r-1), becomes

    N a' - (s-r)(f'/f)a = -(r*c/e).                          (4)

At a finite pole of a of order k<0, let e0>=0 be the multiplicity of f there. The leading polar coefficient in the left side is multiplied by

    N*k-(s-r)*e0 < 0.

It cannot cancel. Hence a is polynomial. A nonzero constant a cannot solve (4). If L=deg a>=1, the coefficient at infinity is N*L-(s-r)D. Crucially,

    0 < (s-r)D < sD-rA=N,                                   (5)

because D>A. Therefore this coefficient is nonzero for every L>=1, and (4) forces L=1. Every root of f must be a root of a; otherwise (f'/f)a has a pole. Since f(0)=0, all roots of f are zero. Thus f is a monomial and so is H.

This argument is specific to s>r. At s=r, the logarithmic term in (4) vanishes. At s<r, finite-pole cancellation can occur. Neither case is silently included.

### 1.3 First-transition proof of (1)

For weights (-1,theta) and theta sufficiently large, the pure leading y rows expose just the two northeast corners. If some point violates (1), then its y exponent is smaller than the corresponding corner's, and its crossing value

    theta=(alpha*p-i)/(beta*p-j)

(or its Q counterpart) exceeds 1. Decrease theta from a sufficiently large value and take the first crossing. The corner is still on each exposed face at this crossing. The highest Jacobian equation makes both leading forms powers of a common primitive polynomial H; if one were a monomial, so would be the other. Hence a genuine crossing requires a nonmonomial H.

After clearing denominators the weight is (-r,s) with s>r. The largest-y corner of H is (A,D)=(alpha*p/e,beta*p/e), with integers D>A>=1. Sections 1.1-1.2 rule out this nonmonomial H. Thus no crossing above 1 exists, proving (1). The same argument treats P and Q simultaneously.

## 2. What the strip proves about the actual resonance poles

Write Delta=beta-alpha, n=beta*p, m=beta*q, d=gcd(p,q), and g=beta*d. Let f1=[y^(n-1)]P. The strip and rectangle force

    f1=a*x^(alpha*p-1)+b*x^(alpha*p).

A constant translation of y removes b. This is a genuine determinant-one polynomial source transformation and preserves the hypotheses. After this translation, with kappa=a/n, the existing ramified shift is exactly

    x=z^beta,   h=z^alpha,   k=kappa*z^-Delta.                (6)

Define w=z^Delta*t=xy+kappa and

    Ahat(x,w)=x^(Delta*p) P(x,(w-kappa)/x),
    Bhat(x,w)=x^(Delta*q) Q(x,(w-kappa)/x).                  (7)

Both are polynomials, monic of w-degrees n,m. Ahat is depressed. If A(z,t)=t^n+sum u_j(z)t^(n-j) is the original normalization, then

    Ahat(x,w)=w^n+sum uhat_j(x)w^(n-j),
    uhat_j(x)=z^(Delta*j)u_j(z) in C[x],   deg_x uhat_j<=j.  (8)

Likewise, for the resonance coefficients of (A^(g/n))_+,

    dhat_j(x)=z^(Delta*j)d_j(z) in C[x],   deg_x dhat_j<=j.  (9)

The scaling relation follows term by term from the monic binomial root, and its coefficient degree bound follows from weighted homogeneity. Its deck invariance is also explicit: Delta*j+alpha*j=beta*j.

In particular

    ord_z k >= -Delta,
    ord_z d_j >= -Delta*j.                                  (10)

These are bounds, NOT regularity. In the centered chart, the exact additional divisibilities required for the old regularity suffix are

    kappa=0,
    x^ceil(Delta*j/beta) divides dhat_j(x),  2<=j<g.          (11)

Equation (11) has NOT been established.

## 3. Retaining full original polynomial descent

It is not enough to know Ahat,Bhat are polynomials. Original descent in (7) is recorded exactly as follows. Expand Ahat=sum a_r(w)x^r, with 0<=r<=n. Then

    deg_w a_r <= n-r,
    (w-kappa)^max(Delta*p-r,0) divides a_r(w).               (12)

For Bhat replace (p,n,a_r) by (q,m,b_r). These constraints are necessary and sufficient for the inverse expressions in (7) to be polynomials with the stipulated rectangles and strip. To see sufficiency, a term x^r(w-kappa)^j reconstructs as x^(r+j-Delta*p)y^j. The lower divisibility makes its x exponent nonnegative; the upper degree bound makes it at most alpha*p. Conversely each original support monomial gives exactly these inequalities. The monic w^n term recovers the stated unique ordinary top corner.

The FULL original Jacobian equation is equivalent to

    x(Ahat_x Bhat_w-Ahat_w Bhat_x)
      +Delta(q Ahat_w Bhat-p Ahat Bhat_w)
       =c*x^(Delta*(p+q)).                                  (13)

All derivatives here hold the other displayed variable fixed. This is derived directly using [x,w]_(x,y)=x; no lower mixed row is discarded. The transformation (x,y)->(x,xy+kappa) has Jacobian x and is not a polynomial automorphism. In particular, (13) is not a new unit-Jacobian pair to which the old theorem may be reapplied indiscriminately.

## 4. A smaller marked leading resonance locus

At x=0, equation (13) gives

    q Ahat_0' Bhat_0-p Ahat_0 Bhat_0'=0.

Monicity and unique factorization imply

    Ahat_0=D0^(p/d),       Bhat_0=D0^(q/d),

where D0 is monic depressed of degree g=beta*d. The ORIGINAL descent condition (12), not just polynomiality on a cover, yields

    (w-kappa)^(Delta*d) divides D0.

Thus the diagonal leading resonance has the explicit form

    D0(w)=(w-kappa)^(Delta*d) E(w),
    E monic, deg E=alpha*d,
    [w^(alpha*d-1)]E=Delta*d*kappa.                          (14)

For example alpha=1,beta=3,d=1 gives D0=(w-kappa)^2(w+2*kappa). Before further equations, the family (14) has alpha*d free parameters, versus beta*d-1 in the unconstrained marked common-root initial variety. This is a restriction of the **diagonal leading locus**, not a finiteness theorem for the entire deformed algebra and not a deletion of the lower-slope pole strata.

## 5. Sharp controls and the first failed finishing step

For any nonzero c0, set

    H=y^Delta(xy+c0)^alpha,      P=H^p,      Q=H^q.

These are original polynomials with the required corners, pure leading y rows, rectangles, strip, deck characters, and original descent jets. Their shift has

    kappa=alpha*c0/beta != 0.

They saturate (10). Their bracket is ZERO, so they are not Keller counterexamples. They show concretely why the strip, descent jets and marked initial locus do not by themselves imply (11).

There is also an exact rational unit-bracket control. Put

    R=-(xy+c0)^(1-alpha)/(Delta*y^Delta).

Direct differentiation gives [H,R]=1, and therefore

    [ H^p, H^q+R/(p H^(p-1)) ]=1.

The second component is not an original polynomial; its denominator must not be discarded. Thus even the scalar forcing has a rational accommodation, not an automatic contradiction.

The most tempting finishing step would translate xy by a nonzero constant. It does not lift to a polynomial source automorphism: an automorphism would send xy to a product of two nonunits, while xy+c0 is irreducible for c0!=0. This only refutes that particular lift, not every possible degree-decreasing transformation.

**The open producer is still substantive:** impose ALL of (12), ALL of (13), the full Magnus compatibility, and the remaining support constraints to prove (11), or construct a different admissible polynomial degree reduction. Poles with smaller slope can remain even when D0=w^g. No nilpotence certificate for every degree cutoff has been produced here.

## 6. Provenance and evidence

Inputs from this repository: `research/two-line-compatibility-20260910/outer-face-elimination.md`, `research/pole-local-resonance-20260910/boundary-and-ramification.md`, and `research/two-line-compatibility-20260910/noncoprime-resonance-algebra.md`. Their already stated scope/review limitations remain unchanged. This note proves its own signed centralizer, rational-slice and first-transition steps.

Primary background: Guccione--Guccione--Valqui, *A system of polynomial equations related to the Jacobian Conjecture*, arXiv:1406.0886v3, Section 1, https://arxiv.org/html/1406.0886v3. Related prior work requiring a fuller novelty comparison: the same authors, *The two-dimensional Jacobian conjecture and the lower side of the Newton polygon*, arXiv:1605.09430, https://arxiv.org/abs/1605.09430. No historical novelty claim or external proof/code reuse is made.

`python check.py` passed 7303 exact assertions in two separate processes with byte-identical JSON output. The checker SHA-256 is `f42cefe8f18a5c7b0756844e5b613684949daa4749aed8f60c141fee71468d8e`. The tests check signed chain rules, the rational-slice inequalities, selected inconsistent linear-slice models, the exact log-Jacobian identity, both directions of original polynomial descent, deck/pole rescaling, marked-root examples, and the sharp controls. Many assertions are elementary parameter-grid arithmetic. This count is not a measure of mathematical significance, an exhaustive search, independent review, formal verification, or a proof of JC2.
