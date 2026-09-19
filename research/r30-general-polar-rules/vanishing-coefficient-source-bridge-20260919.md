# All-coefficient source bridge and a necessary scope correction

19 September 2026. **AUTHOR-PROOF; independent review pending.**
Read with `superelliptic-dual-torsion-20260919.md`. The results here solve a
larger explicitly specified source ansatz and audit its relevance. They do not
put arbitrary RNS sources into that ansatz or settle unrestricted JC2.

## 1. Do not overinterpret the new superelliptic family

Its exact rational-time classification, canonical dual, and time annihilator
are useful constructions. Its absence of a polynomial mate, however, already
follows from a simpler signed-face obstruction. Thus that family is a strong
CONTROL and a constructor model, not evidence that the hardest surviving RNS
stratum has now been excluded. This correction does not invalidate its exact
rational/torsion calculations.

Here is the more general direct statement. Give x weight k and y weight -1,
where k>=2. Suppose P has maximal signed weight zero and

    in(P)=F(x*y^k),  F nonconstant.

Then P has no polynomial mate with constant nonzero Jacobian. This includes
all lower signed-weight perturbations, with no submersion or genericity premise.

Proof. If Q has maximal signed weight m<=0, the Jacobian has weight at most
m-(k-1)<0, so cannot be a nonzero constant. If m>0 and Q_m is its leading part,
put u=x*y^k. Weighted homogeneity gives

    J(F(u),Q_m)=-m*y^(k-1)*F'(u)*Q_m != 0.             (1)

Therefore the highest bracket term cannot cancel. A constant Jacobian would
force m=k-1 and require the expression in (1) to be a nonzero constant. It is
divisible by y^(k-1), a contradiction. This proof is valid with negative weights
because every polynomial has finite support; no power-series ordering is used.

This provides an all-degree original-source exclusion and explains why the
particular superelliptic control is easier than arbitrary surviving sources.

## 2. A raw source ansatz with every coefficient retained

Fix r>=2, b>=1, d!=0, arbitrary q(y), and arbitrary A(y) with A(0)=0, INCLUDING
A=0. Put

    W=x*y^(b+1)+q(y),       P=A(y)*W^r+r*d*W.          (2)

For k=b+1, its maximal signed-weight part is exactly

    r*d*(x*y^k+q(0)).

Section 1 excludes polynomial mates for EVERY member of (2), regardless of
which A or q coefficients vanish. No partition enumeration or assumed monomial
coefficient is needed. Invalid submersion members are included in this no-mate
statement rather than silently discarded.

There is also a useful source-faithful classification of the smooth members,
which turns the arbitrary coefficient A into a tractable field model.

### Coefficient rigidity forced by submersion

Assume A!=0 and P has no affine critical point. At any xi!=0 with
A'(xi)=0 and A(xi)!=0, choose omega with

    A(xi)*omega^(r-1)=-d,
    x=(omega-q(xi))/xi^(b+1),   y=xi.

Then P_x=P_y=0, a contradiction. Hence every nonzero root of A' is a root of A.
Since A(0)=0, EVERY root of A' lies among the roots of A. If A has l distinct
roots with multiplicities m_i, its derivative has exactly m_i-1 multiplicity
at each of them. These account for deg(A)-l roots of a degree deg(A)-1
polynomial. Thus l=1, and its unique root is zero:

    A=alpha*y^a,        alpha!=0, a>=1.                (3)

This is derived from the original submersion condition, not inserted as a new
hypothesis. Equivalently A'/gcd(A,A') has a nonzero root away from A whenever
A is not monomial. The checker constructs exact affine critical points on
nonmonomial controls and verifies the coprimality certificate.

For (3), submersion is equivalent to the nonzero scalar

    s = rd*q'(0)                              if a>=2,
    s = alpha*q(0)^r+rd*q'(0)                 if a=1.  (4)

At y=0, P_y=s and P_x=0. At y!=0, P_x=0 forces
alpha*y^a*W^(r-1)=-d and hence P_y=alpha*a*y^(a-1)*W^r!=0.
This proves both necessity and sufficiency. In particular a=1 must NOT be
restricted unnecessarily to q'(0)!=0; q(0)!=0 can supply submersion there.

For A=0, submersion is equivalent to q'(0)!=0. This coefficient-degenerate
stratum is handled separately below rather than assumed absent.

## 3. Rational-time and torsion classification for arbitrary exponent a

The previous note covered a=rn. For any smooth monomial member (3), put
T=alpha*y^a*W^(r-1). Over K=C(p), the actual source field is

    y^a=T*(T+rd)^(r-1)/(alpha*p^(r-1)),
    W=p/(T+rd),
    x=(p/(T+rd)-q(y))/y^(b+1).                         (5)

The binomial is Eisenstein at T=0 even after extending K to its algebraic
closure, so the cyclic degree is a, including the trivial a=1 case. The source
constant field is K. Direct original-plane differentiation gives

    delta y = r*y^(b+1)*(T+d),
    delta T = a*y^b*T*(T+rd).                          (6)

Projecting a rational time to its cyclic character -b reduces it to y^-b H(T),
and the exact scalar equation becomes

    T*(T+rd)*H'-(br/a)*(T+d)*H=1/a.                    (7)

As in the previous proof, an ordinary finite pole gives an unmatched derivative
pole. At 0 and -rd, the pole coefficients are respectively
-d*(rm+br/a) and d*(rm+(br/a)*(r-1)), both nonzero. Thus H is polynomial.
Its degree is k=br/a, which must be a positive integer. The coefficients satisfy

    H(0)=-1/(brd),
    d*(r*j-k)*a_j=(k-j+1)*a_(j-1).                    (8)

Exactly as before, the chain succeeds if r does not divide k and fails at
j=k/r otherwise. Therefore the COMPLETE rational-time criterion is

    a divides b*r AND a does not divide b.             (9)

No guessed mate-degree bound occurs. The canonical moment dual of the preceding
note extends by replacing rho=b/n with rho=br/a, cyclic order rn with a, and
scale rn with a. Its two-pole reduction and target pairing remain unchanged.

In the rationally exact sector, a>=2 automatically, so (4) gives q'(0)!=0.
Let c=rdq(0), w=P-c=yS. Then S(x,0)=rdq'(0), and the time R=H(T)/y^b has
leading w-pole coefficient

    -(rdq'(0))^b/(brd) != 0                            (10)

on y=0, while it is regular on every other component of P=c. There is at least
one such component because S is nonconstant and S(x,0)!=0. Thus the exact
annihilator of the distinguished time class is ((p-c)^b). The polynomial
clearing witness is U=S^b H(T), with J(P,U)=(P-c)^b. Necessity follows from the
non-diagonal pole vector and the rational constant field K, as in the prior note.

In nonexact sectors the annihilator is the zero ideal. In particular a=1 has
no rational time; the special submersion possibility in (4) is not a hidden
polynomial-positive exceptional stratum.

When A=0 and q'(0)!=0, the generic field is simply K(y). The explicit time is

    R=-1/(brd*y^b),     J(P,R)=1.

Again P-c=yS, S(x,0)=rdq'(0)!=0, and S is nonconstant. The same pole mismatch
gives exact annihilator ((p-c)^b). Thus even the A=0 degeneration is completely
accounted for. If (4) or its A=0 analogue fails, the displayed affine critical
line already excludes a Keller mate.

## 4. Independent classical scope check

Every smooth source in (2) has a fiber containing the line y=0 and at least
one other component. For a hypothetical Keller mate, restriction of
J(P,Q)=kappa to this line would force

    Q(x,0)=-kappa*x/s+constant,

so the pair is injective on that line. Gwozdziewicz's Theorem 1.1 then forces a
polynomial automorphism, contradicting the reducible fiber. The primary HTML
statement and proof were read at
https://arxiv.org/html/alg-geom/9305008v1 .
Its proof uses Abhyankar-Moh and the Newton-polygon theorem quoted there.
The HTML has an inverse-composition typo in its final paragraph; the theorem
statement and intended use of the inverse target automorphism are unambiguous.

This literature check is NOT needed for the independent elementary signed-
weight proof in section 1. It confirms that the family should not be advertised
as solving previously unexcluded minimal Keller cases. Its exact rational-time,
cyclic-dual and annihilator data remain useful stronger mechanism controls.

## 5. What Luna should use, and what still needs invention

Use the source coefficient-rigidity argument as a model for deriving a normal
form from actual smoothness. Use (1) as a fast relevance filter before proposing
another source-family campaign. Use (5)--(10) to check native annihilator and
rational-versus-polynomial implementations, including all parameter boundaries.

Do not reduce the remaining JC2 problem to this family without a proved source
map. In particular the general minimal RNS source need not have this signed
face, a cyclic scalar reduction, or an affine-line fiber component. A uniform
proof must establish a target obstruction beyond these already excluded shapes,
or derive a genuine source reduction into them using allowed moves.

The fixed-cell q3 inventory 102/103 was preserved concurrently. It already
accounts for all eleven partitions under its FULL H1--H3 package. Repeating
[6]/[4,2] at that same scope is not the task; deriving the source hypotheses or
constructing a genuinely source-uniform invariant remains necessary.

## 6. Exact checks and limits

Run `python3 research/r30-general-polar-rules/check_vanishing_coefficient_bridge.py`.
The receipt records 30 raw signed-face sources, 252 graded Jacobian identities,
9 coefficient-rigidity certificates and original affine critical points,
75 generalized scalar systems, 6 rational times with source Jacobian one,
4 A=0 descent controls, and 3 a=1 axis-boundary controls.

A first draft with unnecessarily expanded large clearing witnesses hit the
45-second cap and yielded no classification. The final replay keeps those
witnesses factored, checks direct Jacobians on modest controls and uses the
already verified product rule on the larger ones; it passed in the recorded
10.48 seconds. The all-parameter arguments are proofs above, not extrapolations
from these controls. Python compilation passed. Full repository gate was not
available in the partial connector checkout; independent review is pending.
