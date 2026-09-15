# R8-8 lemma 1: fixed-K labels without the determinant-one gap

AUTHOR PROOF, awaiting independent review. Assume the reviewed R4-6 section 5 arithmetic envelope: b>=3, a,c>=1, a+c=b-1, e in {0,1}, P,K,L positive integers, PK=ba-e, PL=bc-1+e; orient c>a or c=a,e=1. Take Q>=1 with gcd(P,Q)=gcd(KQ+a,LQ+c)=1. This note proves arithmetic statements only, not completion emptiness, and uses no assumption that the determinant has absolute value one.

Reference: r4-alpha1-residual-emptiness-gpt-6-astra-pro-20260914.md, section 5. The current r7-6-fixed-k-labels-gpt-6-astra-pro-20260915.md invokes an unsupported determinant-one assertion during its proof. Its two K=3 labels can instead be proved as follows.

## 1. Exact determinant and Q filter

Put C=b(b-1)-1. Adding the central equations gives P(K+L)=C; hence gcd(P,b)=1.

For e=0, P divides a. Write a=Pt, t>=1. Then K=bt and

    Kc-La=t,   m=t(bQ+P),   b*n-L*(m/t)=1.

Consequently gcd(m,n)=gcd(t,n). For e=1, P divides c. Write c=Pt, t>=1. Then L=bt and

    Kc-La=-t,   n=t(bQ+P),   b*m-K*(n/t)=1.

Consequently gcd(m,n)=gcd(t,m). Both assertions follow because the displayed Bezout identity makes the divided coordinate coprime to the other coordinate. In particular the determinant is not generally +/-1: the b=4,K=3 label has t=2.

## 2. Uniform reverse finiteness, retaining all t

For e=0, K=bt, so b<=K.

For e=1, substitute c=Pt and a+Pt=b-1 into PK=ba-1. Directly,

    K-at = (ba-1-atP)/P = (a(a+1)-1)/P > 0.

Thus h=K-at is a positive integer, at<=K-1, and a,t are each at most K-1. Rearranging the same equations gives the exact formula

    b = [K(a+1)-t]/[K-at].                         (A)

Since h>=1, a+1<=K and t>=1,

    b <= K(a+1)-t <= K^2-1.                       (B)

This proves the all-K reverse bound without removing t>1. Equality in (B) forces a=K-1,t=1,h=1 and then b=K^2-1, P=c=K^2-K-1, L=b. For K>=3 these satisfy the required strict orientation and all central equations; admissible Q must still satisfy gcd(P,Q)=1.

For fixed K, (A) is a finite exact producer: enumerate a,t>=1 with at<K; require b in (A) to be an integer >=3; set P=(ba-1)/K and require it to be a positive integer; set c=Pt,L=bt and retain the orientation. These are precisely the e=1 labels. Indeed the rearranged equation yields a+Pt=b-1, and both central equations then hold. For e=0 enumerate b>=3 dividing K, put t=K/b, and enumerate positive divisors P of C with a=Pt,c=b-1-a satisfying the orientation; set L=(bc-1)/P. This is also an exact producer. No condition on an intermediate profile coefficient is introduced.

## 3. The two K=3 types

For e=0, b=3,t=1 would be necessary, but a=Pt>=1 and c>a with a+c=2 is impossible.

For e=1, the pairs (a,t) with at<3 are exactly (1,1),(1,2),(2,1). Formula (A) gives respectively 5/2,4,8. The first is not integral; the other two give

    (b,a,c,e,P,K,L)=(4,1,2,1,1,3,8),
    (b,a,c,e,P,K,L)=(8,2,5,1,5,3,8).

There is no omitted orientation: both follow from the same central equations. The first has m=3Q+1,n=8Q+2 and gcd(m,n)=gcd(3Q+1,2), so Q is even. The second has m=3Q+2,n=8Q+5 and determinant -1, so the coordinate gcd is always one; gcd(P,Q)=1 says 5 does not divide Q. This includes b>m at Q=1 in the second type.

## Scope and downstream use

The R7 numerical conclusion survives, but its determinant-one step must not be cited. Use the proof above instead. Neither type is excluded as a completion by this arithmetic argument. No leading-profile, polynomial-descent or Jacobian assumption has been replaced by an arithmetic label.
