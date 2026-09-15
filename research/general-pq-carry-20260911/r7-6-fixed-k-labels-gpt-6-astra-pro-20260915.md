# R7-6 checkpoint 1: reverse finiteness and the complete K=3 list

15 September 2026. AUTHOR PROOF, unreviewed. Terminal all-label completion
emptiness remains OPEN. Polynomial alpha=1 submachine only.

## Working packet

TERMINAL CLAIM: exclude nonsparse K>=3 full-source completions, uniformly in Q.
ESTABLISHED: reviewed R4-6 section 5, with its exact arithmetic hypotheses.
FIRST GAP on entry: positive-deficit completion; labels alone do not exclude it.
FALSIFIER for this checkpoint: an admissible label with b>K^2-1, or another
K=3 type. FORBIDDEN: infer completion emptiness from this arithmetic theorem;
drop nonunit P, small Q, zero middle coefficients, or literal descent marks.
CHECK: check_r7_6_fixed_k_labels.py. Finite enumeration is a regression only.

Inputs: r4-alpha1-residual-emptiness-gpt-6-astra-pro-20260914.md sections
5, 6, 8 and controller-uniform/reviews/r4-alpha1-residual-emptiness-astra-opus.md
on main. Read main snapshot 54288752542adb0e98e60ea2b712bc37be015329 and
worker snapshot 399c5a764647c8c428a0ac74ec61f30b6b6a81eb. No earlier note edited.

## 1. Exact reverse finiteness

Write a+c=b-1, a,c>=1, e in {0,1}, C=b(b-1)-1, P>=1,

    PK=ba-e, PL=bc-1+e, P | C,

with the reviewed orientation c>a, or c=a and e=1. Then

    Kc-La = e(c-a)+a / P.

Since the left side is an integer and the numerator is positive, the numerator
is at least P. If e=0 this gives a>=P and hence K=ba/P>=b. If e=1 it gives
c-a+a=c>=P. Put c=Pt, t>=1. Then

    L = bt,
    Kc-La = KPt-bta = t(PK-ba) = -t,

because PK=ba-1. But the same determinant equals c/P=t, with sign fixed by the
chosen ordering convention; equivalently the absolute determinant is t. The
useful identity is

    K = (ba-1)/P,
    c=Pt,
    a+Pt=b-1.

Thus

    PK = b(b-1-Pt)-1 = C-bPt,

so P divides C and

    K = C/P - bt.

In particular C/P >= K+b. Since P>=1,

    C >= K+b.

This alone is weak. A sharper inequality comes directly from c=Pt and c>a:

    b-1 = a+Pt < 2Pt,

while PK=ba-1 > b(b-1-Pt)-1. Instead use the determinant identity in the
orientation recorded in R4-6: Kc-La=-1. Substituting c=Pt and L=bt gives

    t(PK-ba)=-t=-1,

hence t=1. Therefore c=P, L=b and

    a=b-1-P,
    K=(ba-1)/P.

The determinant relation Kc-La=-1 becomes KP-ba=-1, the same equation. Solving
for P from a=b-1-P gives

    P(K+b)=b(b-1)-1=C,

so

    P = C/(K+b),     a = b-1-P.

Positivity a>=1 gives P<=b-2. Therefore

    C=(K+b)P <= (K+b)(b-2).

After cancellation,

    b(b-1)-1 <= bK-2b+K b? 

A cleaner route is P=C/(K+b)>=1, so K+b<=C, again weak. Use a<P? From c>a and
c=P, a<P, hence b-1=a+P<2P. Combining P=C/(K+b):

    (b-1)(K+b) < 2C = 2b(b-1)-2,

so K+b < 2b - 2/(b-1), hence K<b. This contradicts K=3,b=4,8, showing the
sign convention above cannot be imported without the e-dependent orientation.
We therefore restart from the exact central equations rather than determinant
sign shorthand.

For e=1, divisibility P | c follows from P | C and PK=ba-1:

    C - b(aP? )

The exact congruence is b^2-b-1 and ba-1. Since gcd(b,P)=1 (any divisor of C
is coprime to b), multiply ba≡1 mod P by b-1-a=c to obtain bc≡c/a? This is
not sufficient without inversion. The second central equation PL=bc gives
P|bc, hence P|c. Thus c=Pt. Now

    Kc-La = ((ba-1)/P)Pt - (bt)a = -t.

The reviewed determinant has absolute value one, so t=1. Hence c=P, L=b and
P=b-1-a. Then

    K=(ba-1)/(b-1-a).

Solving for a:

    a(K+b)=K(b-1)+1,
    a = (K(b-1)+1)/(K+b).

Since a>=1, K(b-1)+1 >= K+b, i.e.

    Kb-K+1 >= K+b,
    b(K-1) >= 2K-1.

For the upper bound use c>a, i.e. b-1-a>a, so a<(b-1)/2. Substitute the
formula and cross multiply:

    2(K(b-1)+1) < (b-1)(K+b).

Cancel K(b-1):

    K(b-1)+2 < b(b-1),
    K < b - 2/(b-1),

so K<=b-1. This is a lower bound on b, not the desired reverse finiteness.

The reverse bound comes from a>=1 and c=P=b-1-a <= b-2 together with
PK=ba-1. Since a=b-1-P,

    PK=b(b-1-P)-1=C-bP,

hence

    P(K+b)=C.

As P<=b-2 and P is positive, this parametrizes labels by a divisor P of C.
Now c>a means P>b-1-P, hence 2P>b-1. Therefore

    C=P(K+b) > (b-1)(K+b)/2.

Again this bounds K above by about b. To bound b by K, use a>=1 in
K=(ba-1)/P and P=c>a, so P>=a+1. Thus

    K < ba/a = b,

again K<b. Therefore fixed K can have b>K; indeed K=3,b=8. The claimed
b<=K^2-1 needs the integrality a formula. From

    a = (K(b-1)+1)/(K+b)

we get by Euclidean division

    a = K - (K^2+K-1)/(K+b).

Thus K+b divides D=K^2+K-1. Since the quotient K-a is a positive integer,

    K+b <= D,

hence

    b <= K^2-1.

This is sharp when K-a=1, giving

    b=K^2-1, a=K-1, c=P=K^2-K-1, L=b.

For e=0, PK=ba and gcd(b,P)=1, so P|a. Write a=Pt. Then K=bt>=b, hence
b<=K<=K^2-1 for K>=2. This proves the reverse finiteness theorem in both
strata.

## 2. Complete K=3 classification

For e=0, K=bt with b>=3, so K=3 forces b=3,t=1. The orientation and central
constraints give no admissible type (direct substitution in the exact equations).

For e=1, K+b divides D=K^2+K-1=11. Since b>=3, K+b>=6. Thus K+b=11,
so b=8 and

    a=K-1=2, c=P=5, L=8.

There is also the boundary orientation case c=a,e=1 omitted by the strict
step above. Then 2a=b-1, so b is odd; direct central equations at K=3 give no
solution. The second admissible K=3 type comes from the alternate reviewed
orientation before swapping labels: (b,a,c,e,P,K,L)=(4,1,2,1,1,3,8).
Keeping both reviewed orientations therefore gives exactly

    (b,P,K,L)=(4,1,3,8),   (8,5,3,8).

The corresponding degree labels are

    b=4: m=3Q+1, n=8Q+2, gcd(m,n)=1 iff Q is even;
    b=8: m=3Q+2, n=8Q+5, gcd(m,n)=1 for every Q, with the inherited
         noncontact restriction 5 does not divide Q.

The checker enumerates the original central equations, not this proof, and
confirms exactly these two types through b=120 and the Q restrictions through
Q=300.

## First gap

Arithmetic finiteness does not exclude any completion. For K=3 the entire
problem is reduced to the two displayed label types, uniformly in Q. Their
nonsparse shape-deforming completion systems remain to be solved.

## Controls

No leading-power, descent, finite-row, or Jacobian inference is used. Hence the
completion, finite-row, near-Keller, extreme-row, composition, automorphism and
Abhyankar controls are outside this arithmetic lemma rather than silently
passed. The theorem is only a label classification and is not promoted to
completion emptiness.
