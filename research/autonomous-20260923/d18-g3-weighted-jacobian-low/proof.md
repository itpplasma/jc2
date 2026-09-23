# A weighted Keller constraint in the d=18 chart

Status: AUTHOR-PROOF; independent review pending. The algebraic lemma proves
one half of G3; the primary-source corollary below proves all of G3.
Neither result supplies the remaining G1' upper-corner bridge or excludes
the (72,108) cell.

## Exact implication and carrier

Work in the original polynomial ring C[f,u], with J=P_f Q_u-P_u Q_f
in C*, and suppose the common TD/T chart has

    L=f^3 u+f^(-2) beta(f), deg beta<=4,
    P=sum_{j=0}^{18} b_j(f)L^j, maxexp_f b_j<=2,
    Q=sum_{j=0}^{27} c_j(f)L^j, maxexp_f c_j<=3,
    deg_u(P,Q)=(18,27), deg(P,Q)=(72,108).

The coefficients b_j,c_j are finite Laurent polynomials. The bounds are
the E1 pole bounds p1=2,q1=3 on the same marked chart, not an assumption
that ordinary degrees determine Q's E1 pole. They are part of the common
TD chart contract (TD proof section 2, Step 1 explicitly uses q1=3).

Then

    [f^2] b_17=0, [f^3] c_26=0, [f^2] c_26=0.

Write beta4=[f^4]beta. The weight w(f)=1,w(u)=-1 leading forms are

    in_w(P)=b f^36(fu+beta4)^18,
    in_w(Q)=c f^54(fu+beta4)^27,  b,c nonzero.

Thus the algebraic lemma reduces the reviewed G3 criterion to beta4=0.
The separate primary-source corollary below establishes that equality.
The consumer is Cor D's missing successor-window bridge, not JC2 directly.
The original information beyond the J=0 Morrow control is the constant
nonzero Jacobian, used to annihilate all positive weighted bracket parts.

## Proof

First use total degree, for which L has top term f^3u of degree 4;
its remaining part has degree at most 2. In P, degrees 74 and 73 can
only come from the f^2 and f^1 terms of b18 times (f^3u)^18.
Their absence implies maxexp b18<=0. Degree 72 is then uniquely
b f^54u^18, with b=[f^0]b18 nonzero. Terms j<=17 have degree<=70.

Likewise Q's potential degrees 111,110,109 occur successively only
from [f^3]c27,[f^2]c27,[f^1]c27 times (f^3u)^27.
For degree109 a beta factor from the degree111 summand could contribute,
but its coefficient has already vanished. Terms j<=26 have degree<=107.
Thus maxexp c27<=0, and degree108 is uniquely c f^81u^27 with c nonzero.

Put T=fu, S=T+beta4. Under w, both f^3u and beta4 f^2 have weight2,
and every other term of L has smaller weight. Consequently

    in_w(P)=f^36 H(T), H=S^17(b S+a), a=[f^2]b17.

Indeed j18 has maximum weight36, j17 maximum36, and j<=16 maximum34.
The coefficient of T18 is b, so this leading form cannot cancel.
For Q the maximum possible weight is55, uniquely supplied by j26 and
[f^3]c26. If z=[f^3]c26 is nonzero, then in_w(Q)=z f^55 S^26.
All j<=25 have weight<=53; j27 has weight<=54.

For any H,K in C[T] and integers r,s, direct differentiation gives

    J(f^r H(fu),f^s K(fu))=f^(r+s)(r H K'-s H' K).

This calculation takes place in C[f,f^-1,u]; its embedding is injective,
so it also tests identities in the original polynomial ring. Derivatives
lower weight by w(f) and w(u), whose sum is zero. Therefore the component
of weight r+s in J(P,Q) is precisely the bracket of their leading forms;
all lower components of P or Q give smaller weight, despite negative
weights being allowed.

If z is nonzero, the coefficient of T43 in
36 H (z S26)'-55 H' z S26 is

    b z (36*26-55*18)=-54 b z,

which is nonzero. This would give J a nonzero weight91 component,
contrary to J being constant. Hence z=0.

Q now has weight54 with

    in_w(Q)=f^54 K(T), K=S^26(c S+d), d=[f^2]c26.

No hidden weight54 term survives from c26 of f-degree3, because z=0;
the terms of L below weight2 cannot produce a competing weight54 term
once that coefficient is zero. Again j<=25 has weight<=53.

The weight90 bracket must vanish, so 2 H K'-3 H' K=0.
In C(T), this says (K^2/H^3)'=0. Characteristic zero implies
K^2=C H^3 for a nonzero constant C. If a is nonzero, H has order17
at S=0 (b is nonzero); the right side then has odd order51, whereas
K^2 has even order. This is impossible. Hence a=0. Now H=b S18,
so K^2 is a nonzero scalar times S54, and K is a scalar times S27.
The displayed form for K forces d=0. This proves the claim.

## Cheapest control for the algebraic lemma

For any beta4 in C*, take beta=beta4 f4 and

    P0=f36(fu+beta4)^18=L18,
    Q0=f54(fu+beta4)^27=L27.

These are polynomials with exactly the stated u-degrees and ordinary
degrees, both chart coefficient upper bounds, a=z=d=0, and beta4 nonzero.
Their bracket is identically zero. They do not have the exact E1 poles
2,3 or the nonzero Keller bracket, and are NOT a counterexample to G3
on actual sources. They show only that the proved leading-form identity
K^2=C H^3 does not itself force beta4=0. Any next step must use further
terms, the exact poles or other actual-source information.

Nothing here claims the full upper polygon of GGHV22 Proposition 4.1,
its per-pair transfer, source admission for arbitrary row8c, or JC2.
The plane-specific step is the two-variable Jacobian/one-variable
rational-function reduction; it makes no dimension-free claim.

## Full G3 via the slope-one theorem

Guccione, Guccione, Valqui, arXiv:1605.09430v2, Corollary 1.6, printed
page 5, states that a polynomial Keller P has no Newton-polygon edge of
slope 1. Its L is K[x,y] (introduction, page 1), K has characteristic zero,
and its bracket is in K*. No minimality, standardness, degree reduction,
or table-completeness assumption occurs in Corollary 1.6. I read its
statement and short proof on page 5, and the defining convention on
page 1. The theorem is imported as QUOTED-CHECKED, not reproved here.
The local PDF is
research/autonomous-20260923/big-picture-after-bl2-max/after-bl3/sources/1605.09430v2.pdf;
primary URL: https://arxiv.org/pdf/1605.09430v2 .

Apply it in the actual polynomial coordinates x=u,y=f; the bracket is
-J, still a nonzero constant. The original weight36 face is f36 H(T),
where H=(T+beta4)^17(b(T+beta4)+a) has degree18. All support lies on or
below the exposed line i-k=36. If H is nonmonomial, this exposed face has
at least two support points and is a genuine Newton edge of slope1,
contrary to Corollary 1.6. The origin, if included in the Newton-polygon
convention, lies strictly below the line and does not change that face.
Therefore H is a monomial, necessarily b T18. If beta4!=0, H has a root
of multiplicity at least17 at the nonzero point T=-beta4, impossible for
b T18. Thus beta4=0, and then H=T17(bT+a) forces a=0. This proves full G3
using only P's chart envelope and a polynomial Keller mate, without Q's
E1 bound or the preceding weighted Jacobian lemma. No assertion about
the constant coefficient of H is needed.
The weighted lemma still adds the explicit Q-coefficient vanishings.

The conclusion is the two equalities comprising G3 in the reviewed chart
criterion. G1', the transfer of the full upper corner set and edge data
needed by GGHV22 Proposition 4.1, remains an independent unsupplied step.
The forbidden-slope theorem must not be silently promoted to that full
polygon conclusion. No exclusion of the degree cell is asserted.

## Source pinning and self-check

Read inputs: bl2-r8c-72-108-leading-form/proof.md; its review-luna/review.md;
bl3-review-thm-d-72-108/review.md; d18-corner-bridge-reconciliation-luna/review.md;
bl1-r8c-b1-valuative-adjacency/proof.md, and the common chart coefficient
contract as explicitly stated above. Paths are under research/coord-20260922
except the reconciliation under research/autonomous-20260923.

Self-check: the weight55 alternative is treated before assuming w(Q)=54;
the f3*c26 beta3 contribution disappears with c26's f3 coefficient;
negative weights do not invalidate top-component differentiation;
ordinary-degree eliminations are sequential; exact q1=3 is retained as
an explicit premise. This is an author check, not an independent review.
No numerical experiment or finite search is used as proof.
