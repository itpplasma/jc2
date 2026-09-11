# Linearized zero-end Jacobian forces a discrete composition defect

11 September 2026. AUTHOR PROOF under the signed-strip chart and full original
Jacobian equation; independent review pending. This is an endpoint rigidity
lemma, not a full p=6,q=9 sector exclusion or unrestricted JC2 proof.

## 1. Setup

Keep p=6,q=9,beta=9 and Delta=beta-alpha, gcd(alpha,beta)=1. In the
signed-strip variables the full original Jacobian equation is

    x(Ahat_x Bhat_w-Ahat_w Bhat_x)
      +Delta(9 Ahat_w Bhat-6 Ahat Bhat_w)
       =c x^(15Delta).                                    (1)

At x=0 the current small-remainder argument gives an exact common root H:

    Ahat(0,w)=H(w)^6,
    Bhat(0,w)=H(w)^9,
    deg H=9.                                              (2)

Let Dhat be the monic approximate sixth root, so Dhat(0,w)=H. Define the
composition remainders

    R=Ahat-Dhat^6,
    C=Bhat-Dhat^9.                                       (3)

Suppose, for some r>=1, that all x-slices of R and C below r vanish and write

    R=x^r a(w)+O(x^(r+1)),
    C=x^r b(w)+O(x^(r+1)).                               (4)

Either a or b may be zero. Assume r<15Delta, so the x^r coefficient of the
right side of (1) is zero.

## 2. Exact linearized equation

Set

    Phi(w)=2b(w)-3H(w)^3 a(w).                            (5)

Then the x^r coefficient of (1) is

    -3 H^5 [ Delta H Phi' +(r-9Delta)H' Phi ].           (6)

Consequently

    Delta H Phi' +(r-9Delta)H' Phi=0.                    (7)

Proof. Pure Dhat^6,Dhat^9 terms cancel identically because both are functions
of the same Dhat. In the first, x-multiplied Jacobian term, factors containing
Dhat_x times a or b begin at x^(r+1); the only x^r contributions come from
r x^(r-1)a and r x^(r-1)b. They give

    -3r H^5 H' Phi.

The linear part of Delta(9A_wB-6AB_w) equals

    Delta(54H^5H'b+9H^9a'-54H^8H'a-6H^6b')
      =-3Delta H^5(H Phi'-9H'Phi).

Quadratic terms in a,b start at x^(2r). Adding the two expressions proves
(6)-(7).

## 3. Discrete possible orders

If Phi=0, the first correction is tangent to the composition locus:

    2b=3H^3 a.                                           (8)

Assume Phi is nonzero and let d=deg_w Phi. Comparing the highest powers of w
in (7), using deg H=9, gives

    Delta*d+9(r-9Delta)=0,

hence

    d=81-9r/Delta.                                       (9)

Because d is a nonnegative integer and

    gcd(Delta,9)=gcd(beta-alpha,beta)=1,                  (10)

equation (9) implies

    Delta divides r,                                     (11)

and necessarily

    r<=9Delta.                                           (12)

Thus before order 15Delta every first non-compositional endpoint correction
can occur only at the discrete x-orders

    r=Delta,2Delta,...,9Delta.                            (13)

At every other r<15Delta the correction must satisfy the exact tangent relation
(8).

## 4. Degree bound in the current Magnus sector

In the p=6,q=9 normalized Magnus expansion,

    Bhat-Dhat^9

has w-degree at most 72. Indeed the largest lower positive Magnus column is
A^(8/6), of t-degree 8beta=72, while

    (A^(3/2))_+ -D^9

starts with (3/2)D^3 R and has degree at most 3beta+16=43 at the current
remainder degree. Also deg(H^3 a)<=27+16=43. Therefore

    deg Phi<=72.                                         (14)

For a nonzero Phi, (9) and (14) force

    r>=Delta.                                            (15)

This recovers the first discrete threshold directly from the full Jacobian
rather than from a tail-rank calculation.

## 5. Interaction with the zero-end remainder divisibility

The separate marked-multiplicity theorem gives explicit lower x-divisibility
for R=Ahat-Dhat^6. For the beta=9 admissible Delta values it starts no earlier
than

    Delta : 1 2 4 5 7 8
    ord_x R >= 1 1 2 3 4 4.

When r<Delta and R_r=0, equation (8) also forces C_r=0. More generally, at any
first correction order r not divisible by Delta, the B correction is uniquely
forced by the A correction through (8); it is not an independent endpoint
parameter.

This gives a discrete endpoint skeleton complementary to the tail quotient
chain: original descent bounds where R can first occur, while the full Jacobian
restricts the first non-compositional departure to multiples of Delta.

## 6. Scope and next target

Equation (7) is a leading-x statement. It does not claim that all later
corrections remain tangent after a nonzero earlier correction; at subsequent
orders nonlinear terms from earlier slices enter and must be retained.

The immediate current target is to combine (7) with the shallow root-correction
case from `zero-end-root-correction.md`. If the first low-w-degree Lhat slice
occurs before a multiple of Delta, its companion Bhat correction is forced to
be compositional. The next nontrivial order can then be tested against the
marked factor

    H=(w-kappa)^Delta J(w),      deg J=alpha,

and the fixed-Magnus first-five equations. No terminal contradiction is claimed
here.