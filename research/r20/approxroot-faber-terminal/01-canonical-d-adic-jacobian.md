# Complete canonical D-adic Jacobian, including the next channel

17 September 2026. AUTHOR-PROOF; independent mathematical review pending. Exact finite regression: verify_canonical_channels.py. OPEN for JC2.

## 0. Live-main reconciliation and a load-bearing correction

During this derivation main advanced from f7eb389826e0e90a63b99591a9d11ba092e39035 to bc985f5fe7ce820725976dd6cb14651def2a93c5. The new PLAN and research/r20-compositeness/00-top-equation.md were read before publication. That packet already obtains the quotient equation at restricted scope. Its claimed obstruction for r>=3 and n>=4 is caused by an EXTRA coefficient in its displayed product rule: j A_j E_i J(D,E_i) must be j A_j J(D,E_i). The extraneous E_i produces its degree 4n-4 and fictitious third carry. The correct degree bound is 3n-3; only two carries are possible. Thus the present result extends the newly integrated theorem to ALL r,s,n, rather than counting its restricted part as new.

A second qualification: a one-step identity digit(raw_k)+carry(raw_(k-1)) is not the general canonical algorithm if coefficients admit two carries. The formula below reduces every coefficient completely.

## 1. Frame and canonical maps

Let B=C[X], let D in B[Y] be monic of degree n>=2, and let r>=2, s>r, beta!=0. Coprimality is not needed for this algebra. Put

    P = sum_(i=0)^r a_i D^i,  a_r=1, a_(r-1)=0,
    Q = sum_(j=0)^s e_j D^j,  e_s=beta,
    deg_Y a_i, deg_Y e_j < n.

Thus P=D^r+R and deg_Y R<(r-1)n: D is the actual r-th approximate root, not an unreduced formal power. Let pi_l(F) be the lth digit in the UNIQUE expansion F=sum_l pi_l(F)D^l, deg_Y pi_l(F)<n. Set pi_l=0 for l<0. These are B-linear maps defined by repeated monic Euclidean division. For a polynomial of degree <=dn-1, pi_l=0 for l>=d.

For actual RNS use x=X+Y,y=Y, n=u+v. The inverse is X=x-y,Y=y and determinant is one. Impose the original support restrictions after this inverse substitution. No native x/y rectangle is silently retained in the new variables.

## 2. All-index identity

For every i,j, direct application of the two derivations gives

    J(a_i D^i,e_j D^j)
      = D^(i+j) J(a_i,e_j)
        + D^(i+j-1) B_ij,
    B_ij = j e_j J(a_i,D) + i a_i J(D,e_j).             (1)

The i*j term contains J(D,D)=0. In particular the second summand has NO additional e_j multiplying i a_i J(D,e_j).

Therefore, for every k>=0, the exact canonical coefficient of J(P,Q) is

    C_k = sum_(i,j) pi_(k-i-j) J(a_i,e_j)
          + sum_(i,j) pi_(k-i-j+1) B_ij.                (2)

At i=j=0 the second summand is zero and is simply omitted; there is no negative power of D. Proof: expand (1), reduce each coefficient by monic division, shift each digit by its displayed power, and use uniqueness. This proves (2) at all indices, including zero coefficients, cancellations and arbitrarily many absent channels. The Keller equation is exactly C_0=kappa and C_k=0 for k>0.

## 3. Degree table: every possible source

For i<=r-2 and j<=s-1:

    deg_Y J(D,e_j), deg_Y J(a_i,D) <= 2n-2;
    deg_Y J(a_i,e_j) <= 2n-3;
    deg_Y B_ij <= 3n-3.

Monicity is used in the first line: deg_Y D_X<=n-1 and deg_Y D_Y=n-1. The first two kinds have at most one carry; B_ij has at most two. At j=s the only contribution from a lower a_i is beta*s*D^(i+s-1) J(a_i,D), again with at most one carry. At i=r, only r*D^(r+j-1)J(D,e_j) survives.

Consequently the largest POSSIBLE canonical index is r+s-1. The only source at that index is i=r,j=s-1, carry one. Every low-low source has index at most (r-2)+(s-1)-1+2=r+s-2; the low-beta source has index at most (r-2)+s-1+1=r+s-2. Hence

    C_(r+s-1) = r*pi_1 J(D,e_(s-1)).                  (3)

There are no unlisted higher sources. Since deg_Y J(D,e_(s-1))<2n, pi_1 here is the ordinary quotient on division by D. Thus for every actual Keller pair in this frame,

    deg_Y J(D,e_(s-1)) < n.                           (4)

This holds without the rank/degree restriction in the concurrent main packet. It is NOT J(D,e_(s-1))=0.

There is no single fixed highest NONZERO index valid for all coefficient choices: exact cancellations can lower it, as main's witness demonstrates. Formula (2), together with (3), specifies the highest possible channel and every subsequent channel without genericity. For a Keller pair all nonconstant channels disappear; calling one of them the highest surviving nonzero channel would be contradictory terminology.

## 4. The next equation, with every carry retained

Write E=e_(s-1), F=e_(s-2), A=a_(r-2), and L=r+s-2. Exactly five sources can reach L:

    C_L = r*pi_0 J(D,E)
          + r*pi_1 J(D,F)
          + beta*s*pi_1 J(A,D)
          + pi_1 J(A,E)
          + pi_2((s-1)E J(A,D)+(r-2)A J(D,E)).        (5)

They are respectively the top bracket's zero carry; the next e bracket's one carry; the highest a bracket with beta; the low-low direct bracket; and the low-low product term's two carries. Reducing an index i or j in any remaining source lowers its maximum reach below L. This proves exhaustiveness for arbitrary r,s,n. In particular neither J(R,D) nor J(R,S) has been discarded. For an actual Keller pair C_L=0.

Even after (4), the last term of (5) must be retained until its own degree bound warrants deletion. No centralizer or scalar-vanishing conclusion has been inserted.

## 5. Exact controls

The preregistered checker reconstructs every digit by independent direct division and by (2), and compares symbolic differentiation with independent sparse monomial convolution. It reconstructs D as the polynomial part of P^(1/r), rather than trusting its name.

Main's witness D=Y^2+X, P=D^2+XY, Q=D^3-3YD^2 has J(D,-3Y)=-3, C_4=0, C_3=0 and actual highest index 2. This is preserved, not argued away.

The new erroneous-family control is

    D=Y^4, P=Y^12+Y^7, Q=Y^16+XY^15.

Here a_1=Y^3, e_3=XY^3, r=3,s=4,n=4, and D really is the cube approximate root. Directly

    J(P,Q)=-12Y^26-7Y^21,
    C_6=-12Y^2=3*pi_1 J(D,e_3).

The extra factor in the concurrent product rule would add -4X to C_6. Its supposed contaminating channel is therefore an artifact of an incorrect product rule, not an unresolved high-rank phenomenon. This example is not Keller and is used only to refute that algebraic formula.

The executable checks include zero strata, beta=2/3 and multiple r,s,n. They support the implementation; the proof of all-index scope is (1)-(5), not extrapolation from these tests. No whole-repository gate or independent review is claimed.

OPEN
