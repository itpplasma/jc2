# G44: the reciprocal polynomial chart returns to the actual E1

23 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Owner/mechanism: connector continuation; match the upper-edge root against
the original E1 residue, then use polynomiality in its valuation ring.
Initial live source: cb36594ac3072733fdc4c99dcf1dc2437077f20e.
Refreshes: 0766d95ceba2b92cc454e097318697bc0f9642ba, then
9a819df5cca5a43340eb42017bfde9927c0ebc24. The incoming bracket-x column
reduction is preserved; it does not change either input to this argument.
No authoritative proof status is changed. This is not unrestricted JC2.

## 0. Exact result

Assume a noninvertible plane Keller pair already satisfies the EXACT
original-plane common TD/T d=22, G=44 contract of the reviewed original-edge
and polynomial-reduction packets. Then that source cannot exist.

The new step is not another classification of arbitrary polynomial pairs
with bracket x. It identifies the reciprocal polynomial presentation with
functions regular at the ORIGINAL E1 valuation. Its positive pole orders
there give an immediate contradiction.

Consequences, conditional on independent acceptance of this composition:

* The common TD/T chart has even d>=24, using its reviewed d>=22 theorem.
* On the exact same-morphism NQ carrier, h_N>=80. In particular both d22
  twigs h_N=77, (10,1,0), and h_N=209, (10,34,0), are excluded.
* Neither common-chart nor NQ admission for an arbitrary row-8c source is
  supplied. Larger d, general R6/R7 and JC2 remain open.

## 1. Frozen inputs and notation

At the initial source revision above, read the following actual proof and
independent review pairs. Git blob IDs pin the versions independently of
later changes to main.

1. research/autonomous-20260923/row8c-g44-original-frame-low/proof.md
   blob de0d7b991c32c06e0745780c1303768f16c96ebd;
   review-luna/review.md blob 17bc508bb4a24014397e316d1a7c901238a657f3.
   Sections 1, 3 and 4 give the original polynomial frame (U,V)=(u,f+lambda),
   vanishing of the f^4 coefficient of the E1 correction, and the two upper
   faces with the SAME nonzero root. This statement is imported at exactly
   its recorded common-chart/source scope, not inferred from a table alone.
2. research/autonomous-20260923/row8c-g44-polynomial-consumer-low/proof.md
   blob 3a99f16faf72d4d99b93dbed3fa8fe881336dc23;
   review-luna/review.md blob c45f424e3f2e74633ac643129658e8fbee1fc482.
   Its sections 1--3 prove polynomiality after the upper-root shear and
   reciprocal substitution. Its authors correctly do NOT call the new
   pair Keller. We use its polynomiality, not such a claim.
3. research/autonomous-20260923/common-chart-first-d22-low/proof.md and
   review-luna/review.md: common-chart even d>=22, with sole d22 cell G44.
4. research/connector-20260923/nq-e1-chart-transport/proof.md
   blob 18e4126968f00fca906ac0a1ffc12ccec9bd4cd8, and its scoped reviews:
   exact NQ-to-common-chart transport and h_N=3+7m1+4m2+m3,
   d=2+2m1, mi>=0. Used only for the NQ corollary.

R=C[P,Q] stays inside S=C[f,u]. Let nu=ord_E1 be the normalized integer
valuation on Frac(S). In the actual E1 chart, before the harmless f
translation, the reviewed input is

    f=z^-1,
    u=z^3 L-z^5 b(z^-1),
    b(f)=b0+b1 f+b2 f^2+b3 f^3,                       (1.1)
    nu(P)=-2, nu(Q)=-3.

The f^4 coefficient is zero by the original-edge packet's G3 calculation.
L has transcendental residue. Write X=f+lambda, Y=u, and write Pbar,Qbar
for P,Q expressed in these polynomial coordinates. This is the same
original plane, not a Laurent or formal replacement. In particular

    nu(X)=-1, nu(Y)>=2, res_E1(X^2Y)=-b3.            (1.2)

The translation lambda is arbitrary; it is NOT set to zero.
Denote the upper-edge root by r, to avoid confusing it with b(f). Input 1
says r!=0 and, for nonzero c,c',

    ell_(1,-2)(Pbar)=c [X(X^2Y-r)]^22,
    ell_(1,-2)(Qbar)=c'[X(X^2Y-r)]^33.               (1.3)

Here ell means the terms of MAXIMUM weight, so all other monomials have
strictly smaller integer weight. Input 2 supplies actual polynomials

    A(x,y)=Pbar(x^-1,x^3 y+r x^2),
    B(x,y)=Qbar(x^-1,x^3 y+r x^2) in C[x,y].         (1.4)

No statement that J(A,B) is constant is used (it is proportional to x).

## 2. Elementary pole-return lemma

Let nu be a normalized discrete valuation, trivial on C, on C(X,Y).
Let s>=0 and D>=1 be integers, and suppose

    nu(X)=-1, nu(Y)>=s,
    ell_(1,-s)(H)=c[X(X^sY-r)]^D,
    0<p=-nu(H)<D,
    H(x^-1,x^(s+1)y+r x^s) in C[x,y],               (2.1)

where H in C[X,Y], c!=0, and r in C. Then these assumptions are
inconsistent.

Proof. Every monomial X^iY^j of H has weight i-sj<=D. For every term
strictly below the maximum, its contribution to X^-D H has valuation

    nu(X^(i-D)Y^j)>=D-i+sj>=1.                      (2.2)

Thus, in the residue field of nu,

    res(X^-D H)=c(res(X^sY)-r)^D.                   (2.3)

The left side is zero, since nu(X^-D H)=D-p>0. A residue field is a
field, so res(X^sY)=r. In particular

    nu(X^sY-r)>=1,
    nu(Y-rX^-s)>=s+1.                              (2.4)

The integer value group is important at precisely this step.
Consequently the rational functions

    x=X^-1,
    y=X^(s+1)(Y-rX^-s)

both lie in the valuation ring O_nu. Substitution into the polynomial
in (2.1) gives H itself, so H also belongs to O_nu. This contradicts
nu(H)=-p<0. QED.

The lemma does not require that x,y be polynomial coordinates of the
original plane or that their Jacobian be constant. It uses them only as
two elements of O_nu and uses the supplied polynomial identity in (2.1).
It also does not require an inference from a finite jet to polynomiality;
polynomiality of the entire transformed H is an explicit input.

## 3. Applying the lemma to G44

Take H=Pbar, s=2, D=22, p=2. Equations (1.2)--(1.4) supply every
hypothesis. Thus G44 is impossible on this exact common-chart carrier.
The same proof separately works for Qbar with D=33,p=3.

Explicitly, (2.3) forces

    r=-b3.                                         (3.1)

If b3=0, the nonzero root r gives a contradiction already here. Otherwise
(3.1) identifies the upper shear with the actual E1 centre. With X=f+lambda,

    x=1/(f+lambda),
    y=(f+lambda)^3 u-r(f+lambda).

Direct substitution of (1.1) gives

    nu(x)=1,
    res_E1(y)=L-b2-2b3 lambda.                      (3.2)

In particular y is E1-regular and its residue is transcendental. Thus the
reciprocal x=0 divisor is indeed the original E1 at its generic valuation,
not an unrelated new affine divisor, after the forced root identification.

Since A,B in (1.4) are polynomial, they cannot have negative order there.
But (1.1) gives the original orders -2,-3. This is the contradiction.
It does not classify all polynomial bracket-x pairs; it uses the extra
original-source pole data that those pairs do not generally possess.

## 4. Exact common-chart and NQ consequences

The reviewed common-chart theorem gives even d>=22 and identifies its
entire d22 cell with the hypotheses of inputs 1--2. Section 3 excludes
that cell, hence d>=24 in the same exact chart.

On the separately admitted same-morphism NQ carrier, input 4 gives

    d=2+2m1, h_N=3+7m1+4m2+m3, mi>=0.

Therefore m1>=11 and h_N>=80. This is a necessary lower bound, not an
assertion that h_N=80 can occur. The earlier two d22 twigs both have
m1=10, so BOTH are excluded even though one has h_N=209.
No fact about sources outside the NQ/common-chart contract follows.

## 5. Controls, non-claims and review gate

The following controls locate the essential hypotheses. For s=2,
0<p<D and r!=0, put

    H=X^D(X^2Y-r)^D+X^p.

On the actual valuation X=z^-1,Y=r z^2+L z^3, H=L^D+z^-p has the
required positive pole and upper face, but its reciprocal transform is
L^D+x^-p, NOT a polynomial. Thus the edge identity alone is insufficient.
Replacing X^p by 1 makes the transform polynomial but removes the pole.
Taking the wrong root in the reciprocal substitution introduces an x^-D
pole, so root matching cannot be omitted. An f^4 term in b(f) would give
nu(Y)=1 and invalidate (1.2); G3 is essential and explicitly imported.

Formal/truncated controls do not supply the entire polynomial A in (1.4).
The three-dimensional control supplies neither this surface valuation and
upper-edge contract nor (1.4). The new valuation lemma itself is more
general, but its application uses these precise plane-specific inputs.

Fresh independent review must check: (i) X=f+lambda,Y=u is the SAME frame
in both imported packets; (ii) the sign of the +rX^-2 shear and therefore
r=-b3; (iii) maximum-weight versus minimum-order conventions; (iv) that
polynomiality in input 2 is a proved consequence, not the unproved later
four-corner consumer; (v) the normalized integer E1 order; and (vi) the
same-carrier NQ composition. No independent review is claimed by this
author. Keep author status until that reconstruction is completed.

The source enumeration and the two imported G44 edge/propagation arguments
remain upstream trust points; this note does not claim a fresh audit of
their entire literature dependency chain. It uses no new H108, H5-std,
minimal-counterexample hypothesis, or arbitrary-pair degree bound.
