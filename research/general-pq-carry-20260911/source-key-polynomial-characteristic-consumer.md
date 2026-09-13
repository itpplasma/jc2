# A polynomial source key and the two-characteristic-pair exclusion

13 September 2026. Polynomial key and applicability: PROVED HERE,
independently audited. External exclusion: QUOTED/CHECKED.
Review base: ac0e98056e782a35b36ec6c7e045ff5173bf9703.
This is not a claim of historically new two-characteristic-pair mathematics.
Original JC2 remains OPEN; unrestricted chart coverage is separately proved.

## Packet

TERMINAL CLAIM: exclude every genuine polynomial Keller pair in the literal
source class below with coprime primitive powers p,q.

ESTABLISHED INPUT: the literal monic source chart and the complete finite
Magnus extraction; the stated source rectangle and signed strip. The
unrestricted minimal-source front end is separately proved in
`unrestricted-minimal-source-front-end.md`; it supplies these hypotheses
for a globally minimal counterexample, not a coprimality assumption.

FIRST GAP ADDRESSED: a formal gcd list does not identify a polynomial
approximate-root algorithm. Produce the actual first key polynomial, with
nonnegative target exponents, and identify the published theorem's case.

FALSIFIER: an uncancellable commuting term above the first forced scalar
degree; a scalar cross term of a subtraction reaching that same degree; or
an unmet hypothesis of the published two-characteristic-pair exclusion.

FORBIDDEN INFERENCES: replace noncoprime p,q by their reduced ratio while
keeping the same source Magnus lattice; infer a polynomial key from a
formal list of degrees; delete negative Magnus modes; multiply P by a
source monomial; promote this family theorem to unrestricted JC2 alone.

CHECK: exact descending numerical-semigroup reduction, including every
lower Magnus mode, and primary-source theorem correspondence.

## 1. Exact source assumptions and expansion

Let P,Q belong to C[x,y], with J_xy(P,Q)=kappa in C*, and let

    1 <= alpha < beta, gcd(alpha,beta)=1,
    q>p>=2, gcd(p,q)=1, Delta=beta-alpha.

The leading y terms are

    |P|=x^(alpha*p)y^(beta*p),
    |Q|=x^(alpha*q)y^(beta*q).

Assume the rectangle and signed-strip inclusions

    supp(P) subset {0<=i<=alpha*p, 0<=j<=beta*p,
                    j-i<=p*Delta},
    supp(Q) subset {0<=i<=alpha*q, 0<=j<=beta*q,
                    j-i<=q*Delta}.

In addition, the recorded chart is literally

    x=z^beta, y=z^(-alpha)t-kappa0*z^(-beta),
    A=P(x,y), B=Q(x,y),

with A monic and depressed of t degree beta*p. No nonconstant multiple of
P is being substituted for the first coordinate.

Put Y=P^(1/p), choosing the y-infinity formal root with leading monomial
x^alpha*y^beta. This belongs to C[x,x^(-1)]((y^(-1))). Complete source
covariance and the full Keller equation give

    Q=S(Y)+F,
    S(Y)=sum_(r=1-p)^q a_r*Y^r, a_r in C, a_q=1,
    |F|=c*x^(1-alpha*p)y^(1-beta*p),
    c=-kappa/(p*Delta) !=0.                         (1)

Here |.| means the leading y term; every later term of F has strictly
smaller y degree. Every allowed a_r is retained, including negative r.
An optional scalar-packet term a_(-p)/P can also be retained by subtracting
it from F; it lies below the displayed leading degree and changes no
argument below. Thus choosing the actual pre-scalar part in (1) does not
delete a stratum.

For completeness, the literal monic chart gives a root Z=A^(1/(beta*p))
and coefficients B=sum b_i(z)Z^i. Holding Z fixed yields b_i'=0 for
i>1-beta*p. The actual deck character makes those constant coefficients
zero unless beta divides i. At the first exceptional index,

    b_(1-beta*p)=-kappa/(p*Delta)*z^Delta.

Since Z=z^alpha*y+lower y terms, its leading contribution becomes exactly
the term in (1). Its sign also follows independently from

    J(x^(alpha*p)y^(beta*p),
      c*x^(1-alpha*p)y^(1-beta*p))=-c*p*Delta=kappa.

Only (1) is used in the key-polynomial construction. No later scalar row
is assigned zero and no x=0 specialization is needed.

## 2. A finite target-polynomial reduction

Set

    k=p*q-p-q, c_semigroup=k+1=(p-1)(q-1).

Because q>p>=2 are coprime, k>=1. Every integer r>=k+1 has a unique
representation

    r=p*i+q*j, i>=0, 0<=j<p.                         (2)

To verify this directly, choose the unique j in [0,p-1] for which
r-q*j is divisible by p. If i=(r-q*j)/p were negative, it would be at
most -1 and r<=q*(p-1)-p=k, a contradiction. Uniqueness follows modulo p.

Use independent target variables U,V and start H(U,V)=V^p-U^q. On
substitution U=Y^p,V=S(Y), its leading Y powers cancel, so

    deg_Y H(Y^p,S(Y)) <= p*q-1.

As long as the highest Laurent power of this substitution is b*Y^r with
r>=k+1, use (2) and replace

    H(U,V) by H(U,V)-b*U^i*V^j.                      (3)

The leading Y term of Y^(p*i)S(Y)^j is Y^r with coefficient one. Each
step therefore strictly lowers r. This is a finite descent in integers,
not an infinite formal cancellation. Every removed r is less than p*q;
every subtraction is a polynomial target monomial, with j<p and i>=0.
All coefficients b lie in C. The resulting H has

    H(U,V)=V^p-U^q-sum b_(i,j) U^i V^j,
    p*i+q*j<p*q, 0<=j<p, i>=0,
    deg_Y H(Y^p,S(Y)) <= k.                           (4)

Thus H is monic of V degree p, with no x-dependent or rational target
coefficients. Vanishing coefficients simply skip a reduction; no
genericity or saturation is used. Negative Laurent powers in S cause no
problem because only its finitely many highest powers are eliminated.

## 3. The Keller scalar survives every subtraction

Define the actual polynomial K=H(P,Q) in C[P,Q] subset C[x,y]. Expanding
Q=S(Y)+F, the commuting part H(Y^p,S(Y)) has y degree at most beta*k.
The term linear in F from V^p has leading term

    p*S(Y)^(p-1)*F,
    |p*S(Y)^(p-1)*F|
       =-kappa/Delta*x^(alpha*k+1)y^(beta*k+1).       (5)

Every contribution containing F^ell with ell>=2 has smaller y degree,
since replacing one S by F decreases degree by

    beta*q-(1-beta*p)=beta*(p+q)-1>0.

A subtracted monomial U^i V^j of root weight r=p*i+q*j<p*q has no
F contribution if j=0. If j>0, its highest possible F contribution has
y degree

    beta*(p*i+q*(j-1))+(1-beta*p)
       = beta*(r-p-q)+1
       < beta*k+1.                                  (6)

The same strict inequality holds for its higher F powers. Thus no
subtraction in (3), and no later coefficient of F, can cancel (5).
Consequently

    |K|=-kappa/Delta*x^(alpha*k+1)y^(beta*k+1),
    deg_y K=beta*k+1.                                (7)

This establishes an actual first key polynomial, not merely a formal
candidate degree. The sign and nonzero coefficient are universal.

At every intermediate step before (7), the next leading term, if it is
above beta*k+1, comes from a highest Y^r with r>=k+1. Its y degree is
beta*r and its leading x power is alpha*r, so its leading coefficient
is cancelled by exactly the constant-coefficient standard monomial (3).
Hence this is the initial stage of the polynomial key algorithm itself.

## 4. Exact characteristic count and published consumer

The key algorithm has

    n=deg_y P=beta*p,
    m_0=deg_y Q=beta*q,
    d_(-1)=n, d_0=gcd(n,m_0)=beta, a_0=p.

It starts from Q^p-P^q and uses standard monomials P^i Q^j with j<p.
Sections 2-3 prove that its first degree not divisible by d_0 is exactly
m_1=beta*k+1, and therefore

    d_1=gcd(n,m_0,m_1)=1, a_1=beta.

So there is exactly one new key after Q before the gcd reaches one.
Moreover its leading term is a nonzero constant times

    (xy/P)*Q^(p-1).

This is the case called kappa=1 (two characteristic pairs) in the final
paragraphs of section 8.2 of Makar-Limanov's published paper. The relevant
primary result is the two-characteristic-pair exclusion in section 8,
pp. 464-465, using the strict upper-face estimate in section 7.2, p. 462.
Its source parameters correspond as follows:

    published (f,g,m,n,a,b,a_0,b_0)
       = (P,Q,alpha*p,beta*p,alpha,beta,p,q).

The rectangle/strip above is the required trapezoid; n>m>0,
deg_y Q>deg_y P and deg_y P does not divide deg_y Q. Nonzero constants
can normalize the Jacobian and leading coefficients without changing any
support exponent. Target translations can add the origin if necessary;
(1)-(7) apply again unchanged in scope to the translated pair. The
publication records the needed polygon similarity as a consequence of
the Keller identity in this normalization.

The actual-source attachment theorem in
`zero-endpoint-source-consequences.md` supplies an escaping divisor with
finite nonconstant target image at these hypotheses. Hence any such pair
would indeed be a counterexample, as required by the published consumer;
this is not inferred merely from its component degrees.

The published upper/lower estimates become the contradictory inequalities

    rho < Delta*p/[beta*(p+q)-1],
    rho >= Delta*p/[beta*(p+q)-1].                    (8)

Here the source-to-key bridge, rather than a bare gcd list, supplies the
second estimate's exact two-characteristic-pair hypothesis. Accordingly
the source family of section 1 is excluded, by this published consumer.

Primary source: L. G. Makar-Limanov, *On the Newton polyhedron of a
Jacobian pair*, Izvestiya: Mathematics 85:3 (2021), 457-467,
[DOI 10.1070/IM9067](https://doi.org/10.1070/IM9067).
[Publisher full text](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&paperid=9067&what=fullteng),
[author version](https://arxiv.org/html/2106.06869).
The exclusion is prior art; the contribution of this packet is exact
applicability to the repository's actual primitive source powers.

## 5. Quantifier control and sharp warning

The hypothesis is gcd(p,q)=1 for the ACTUAL powers of the primitive
source monomial x^alpha*y^beta, not merely the reduced ratio p:q.
For a formal control, take actual powers p=4,q=6 and a pre-scalar part

    S(Y)=Y^6+c*Y^5, c!=0.

Then the first reduced relation Q^2-P^3 has commuting leading term
2*c*Y^11. Its y degree 11*beta lowers the preceding gcd 2*beta to beta
before the Keller scalar appears. This is precisely the extra key that
the coprime argument forbids. The control is not claimed to be a Keller
pair; it proves that reducing the ratio 4:6 to 2:3 does not preserve the
argument's hypothesis. All analogous noncoprime zero strata remain open
unless separately closed.

The theorem does not require Delta=1 or 2, a fixed degree pair, a one-digit
root, endpoint primitivity beyond the actual source gcd, or regularity of
an infinite Magnus packet. It supersedes the coprime-only Delta=1 exclusion
and the coprime Delta=2 numerical consumer; their arguments remain valid
at their stated scopes.

## 6. The same consumer after a proved Magnus-lattice restriction

More generally retain the ORIGINAL primitive source alpha,beta and actual
powers p,q, with p not dividing q, and put d=gcd(p,q), u=p/d, v=q/d.
Thus v>u>=2. Suppose every nonzero
pre-scalar Magnus index r in (1) is divisible by d. This is an explicit
extra hypothesis, not something obtained by reducing a ratio.

Set a=alpha*d, b=beta*d and W=P^(1/u). The complete expansion then has

    Q=sum_(j=1-u)^v c_j*W^j+F, c_j in C, c_v=1,
    |F|=-kappa/[u*(b-a)]*x^(1-a*u)*y^(1-b*u).

All lower coefficients remain in F; its leading term is unchanged. The
same polynomial conductor construction, now using coprime u,v, produces
an actual key of y degree b*(u*v-u-v)+1. The initial gcd is b and this
next degree is coprime to b. The published two-characteristic consumer
therefore gives the same contradiction, with a,b,u,v in place of
alpha,beta,p,q.

No coprimality of a,b is required HERE. Upstream gcd(alpha,beta)=1 was
used to produce the ORIGINAL Magnus lattice; the additional divisibility
hypothesis now supplies the smaller one explicitly. Neither the polynomial
key proof nor the published section-8 consumer assumes gcd(a,b)=1.
The original source pair and its field are unchanged, and its rectangle
and strip are exactly those with effective parameters a,b,u,v. Translating
P only shifts original Magnus indices by multiples of p, preserving their
d-divisibility if target constants are used in the external normalization.

Consequently a source pair cannot have all its pre-scalar Magnus indices
in d*Z. This does not exclude arbitrary noncoprime p,q: the 4:6 control in
section 5 has an extra index outside that sublattice. A proof that the
full source equations force such a restriction would now close that class.

## 7. Repository support and provenance

The finite source extraction is `research/general-pq-carry-20260911/
finite-magnus-transverse-packet.md`, sections 1-2, SHA256
ee1513e760290398d5e6bd3dd3f8634b0118ccd4d70d531db4176dc33a8e6f48.
Its wider statements retain their earlier AUTHOR PROOF scope; section 1
above reconstructs the exact extraction and scalar sign independently
reviewed for this consumer.

The literal chart application is `research/general-pq-carry-20260911/
signed-strip-keller-chart-application.md`, SHA256
15e199a64f99a3ea13384a22b7541da1b9674e1b4abc95c34c9c1b209c9ab8a3.
Its header is AUTHOR PROOF, independent review pending. It is not an
unrestricted front-end theorem and is not treated as one.

The separate unrestricted coverage theorem is
`unrestricted-minimal-source-front-end.md`; main commit 6b0d55e records
its independent audit, including arbitrary gcd(p,q).

The publication's theorem and hypotheses were read directly, including
sections 1, 3, 7.2, 8.1 and 8.2. The polynomial semigroup construction
above does not import the publication's cited no-negative-power theorem
as an unverified intermediate prerequisite: all its own target powers
are proved nonnegative in (2).

Independent audit of the complete coprime construction and external match:
PASS on candidate SHA256
`d01c43d215c9f1e8d888abbcf8e06f79de3f531375e36845289d5c1517366ee2`;
review SHA256
`6c2634e338827fa7fed1411896c0fcf1c87b507bff874cd2d9ab2cc05b596eee`.
The audit includes the full extraction, all negative and zero-mode strata,
nonnegative target exponents, scalar stability, actual algorithm and exact
published hypothesis match. Formal expansion controls are supplementary,
not a substitute for this universal proof and source audit.

The effective-lattice extension in section 6 has a separate independent
PASS audit, SHA256
`817b457f37a9252050693f29556340d88c56e1012a573f6a2a71f69808ffcb7b`,
on its frozen extension packet SHA256
`fb5b27f30edf66b1d42d6344368da273cf2664c01cae31673536115929d4e862`.
It checks explicitly that the published consumer requires coprime u,v,
not coprime effective source exponents a,b.

The scoped prior-art inventory is
`prior-art-audit-unrestricted-front-end-20260913.md`. The source-specific
proof above does not turn that inventory into a novelty certificate.
