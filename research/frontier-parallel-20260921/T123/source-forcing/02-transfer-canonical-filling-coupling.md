# Transfer couples the actual filling determinant to ramification

21 September 2026. Independent T123 AUTHOR-PROOF; independent review pending.
Source refresh 6574359f1c0789d08c91a542dfc6e8eced9b7503. Since d407919d,
only separate uniform/geometry packets changed; this lane's inputs did not.
This is a new simultaneous consumer of actual-gluing/02--05, not a fresh
review of their geometric source adapters.

## 1. Source scope

Assume the actual coprime-infinity setup of actual-gluing/05: the COMPLETE
nonproper divisor is irreducible with normalization A1, coordinate degrees
2<=p<q coprime, and arbitrary finite singularities. Let s=p+q.
Use the ACTUAL whole target (p,q)-torus-knot exterior E and its connected
finite cover M of degree mu. Retained-deck Euler and the specified exterior
surjectivity/peripheral input give trivial regular-fibre monodromy N=1.

Use the actual source cap construction and common marking of
actual-gluing/02--05. If c>=1 is the number of missing caps, their meridians
are

    lambda_j=a_j*m_j-alpha_j*h,
    a_j>0, alpha_j>0, gcd(a_j,alpha_j)=1,
    e_j*a_j=alpha_j*s-1.                                  (1)

Here h is the oriented lifted regular fibre and m_j is the actual lift
of the positive target meridian taken e_j times. The integer alpha_j is
a tail continuant, not an existing cone order. Retained caps have meridian
m_j, and meridian cycle length one. All cap topology and markings remain
explicit inputs from the previous author packets.

The new argument eliminates the arbitrary boundary-section bookkeeping
from their simultaneous determinant. It does not prescribe cap slopes or
infer (1) from a numerical passport.

## 2. The transfer identity fixes the relative coefficient

Let m be the positive meridian of the target knot and h_base its oriented
regular Seifert fibre. In integral H1(E),

    [h_base]=p*q*[m].

This is the usual linking computation for the positive weighted-circle
fibration: a parallel regular orbit has linking p*q with the knot.

Take the homology transfer for M->E. Since N=1, the fibre has mu closed
lifts, all homologous to the regular fibre h of connected M. Hence its
transfer is mu*h. The meridian cycles index all boundary tori. Following
one cycle gives precisely m_j, so transfer(m)=sum_j m_j, each cycle counted
ONCE, not e_j times. Consequently

    p*q*sum_(all boundary j)[m_j] = mu*[h] in H1(M;Z).    (2)

This is compatible with pushforward: m_j pushes to e_j*m and
sum_j e_j=mu. In rational homology,

    sum_j [m_j] = (mu/(p*q))*[h].                        (3)

Neither a target zero-framing nor a guess of lifted exceptional beta
coefficients enters (2). The chosen actual positive meridians are essential.

## 3. Actual Seifert determinant in the meridian basis

Let A_1,...,A_t be the EXISTING genuine exceptional-fibre orders in M,
and let g be its base genus. When g=0, the determinant of the filled
abelian presentation has absolute value

    abs(D_fill) = (product_l A_l)(product_missing j a_j)
                     * abs(mu/(p*q)-sum_j alpha_j/a_j).  (4)

This formula includes regular missing caps a_j=1. Retained caps contribute
zero to the sum and one to the product.

Here is a section-level derivation checking that no beta or integer twist
has disappeared illegitimately. Choose Seifert sections q_l,d_j with
 A_l*q_l+beta_l*h=0 and sum_l q_l+sum_j d_j=0 in abelianization.
All positive meridians m_j have the form epsilon*d_j+v_j*h, where the
common sign epsilon=+/-1 records base-boundary orientation. After eliminating
the q_l, the coefficient of h in sum_j m_j is
 epsilon*sum_l beta_l/A_l+sum_j v_j, which (3) identifies with mu/(p*q).
The cap relation a_j*m_j-alpha_j*h gives, after its sign is normalized,
 the coefficient epsilon*(v_j-alpha_j/a_j).
The determinant bracket is therefore epsilon times the bracket in (4).
The usual product of cone and cap denominators proves (4). Section changes
alter both beta_l and v_j and leave (3)--(4) invariant.

For g>0 the handle generators survive in first homology and S3 is already
impossible. For g=0, S3 further requires

    t + #{j:a_j>1} <= 2,  abs(D_fill)=1,                 (5)

by actual-gluing/03. The determinant alone is NOT a sphere criterion when
there are three or more genuine cones.

## 4. Eliminate mu from the determinant using the same actual cover

N=1 also makes the induced orbifold-base cover have degree mu. If d is the
number of retained boundary tori, b=d+c and mu=d+sum_j e_j. The orbifold
Euler equation is

    2-2g-b-sum_l(1-1/A_l)=mu*(1/p+1/q-1).

Thus

    mu*s/(p*q)-sum_j e_j
       =2-2g-c-sum_l(1-1/A_l).                           (6)

Equation (1) gives alpha_j/a_j=(e_j+1/a_j)/s. Substitute into (4):

    abs(D_fill) = (product_l A_l)(product_j a_j)/s
       * abs(2-2g-c-sum_l(1-1/A_l)-sum_j 1/a_j).         (7)

This is a simultaneous source constraint. Ramification, existing cones,
number of missing caps and their exceptional orders cannot be selected
independently. The identities are not a substitute for the actual cover
and cap hypotheses in section 1.

## 5. A genuinely excluded two-cone end class

Suppose exactly two existing exceptional fibres survive, with orders A,B.
If the actual end is S3, (5) forces every missing cap to be regular:
a_j=1. Since c>=1, (7) reduces to the exact necessary equality

    p+q = 2*c*A*B-A-B.                                  (8)

In particular, if the two surviving orders are the ORIGINAL p,q, (8)
would imply

    c*p*q=p+q,

impossible for coprime 2<=p<q because 1/p+1/q<1 whereas c>=1.

Therefore no actual source at this coprime-infinity scope can retain
both original exceptional orders in its lifted exterior. Finite target
singularity types and their count are unrestricted in this conclusion.
If p and q are both prime, two existing cones in an S3 candidate would
necessarily have these two orders: two equal nontrivial orders have
nontrivial capped-base quotient. Thus in that prime-prime case the
lifted exterior must have at most ONE existing cone.

This is an exclusion of a specified end class, not of every coprime
nonproper divisor. Proper-divisor cone orders, zero/one existing cones,
non-Seifert whole exteriors and arbitrary reducible infinity remain.

There is also an exact degree restriction in the two-cone case. Put
A_sum=sum_missing alpha_j. From (1), sum_j e_j=s*A_sum-c. Equations
(6) and (8) then give

    mu=p*q*A_sum-p*q/(A*B).                              (9)

This implies the required divisibility of the rational term; it must not
be rounded. If one existing cone comes from p and the other from q, the
cycle counts impose further congruences. Write p=A*u0, q=B*v0. Then
u0=-1 mod B and v0=-1 mod A, and writing u0=B*u-1, v0=A*v-1 gives
u+v=2*c. These are necessary arithmetic consequences, not a realization
of their passports.

## 6. Joint use with the finite branch-capacity theorem

For a complete irreducible D, set m=sum_j e_j. At any multiple-branch
finite point the source equation gives mu>=2*m, even before its Delta
correction is added. Under the two-cone conditions this becomes

    (p*q-2*(p+q))*A_sum+2*c-p*q/(A*B) >= 0.             (10)

Thus the end and the finite source cannot be tested independently.
Violating (10) at a divisor with a finite collision excludes a candidate
that passed the actual Seifert determinant test.

## 7. Sharp controlled residual: the filling test can genuinely pass

Take target (p,q)=(3,4), fibre N=1, and these permutations of 0,...,9
(images listed, left composition):

    x=(1,2,0,4,5,3,7,8,6,9),
    y=(5,9,8,0,3,4,2,6,7,1).

They generate a transitive action, with x of type 3^3*1, y of type 4^2*2,
and xy of type 6*1^4. They define an actual finite cover of the target
Seifert exterior by taking x^3=y^4=h=1 in its permutation image.
Use the target convention x^3=h, y^4=h^-1, for which the positive
meridian is xy. The lifted exterior has g=0, four retained candidate
boundary tori and one missing candidate boundary of cycle length e=6.
Its two existing cone orders are A=3,B=2.

Assign the latter torus the slope m_j-h. Thus a=alpha=1 and
 e*a=6=alpha*(p+q)-1. Formula (4) gives
 6*abs(10/12-1)=1, and (5) has two cones. This IS an S3 filling of this
topological cover. It is NOT a polynomial source realization.
The no-tail local canonical data b0=1, l=2, k=12 also satisfy the previous
corner equations, so the contradiction cannot come from that local data
alone.

For any proposed complete irreducible D with a finite multiple-branch
point, however, m=6 and mu=10 violate mu>=2*m. Such a source application
is therefore excluded by (10). This is a joint end/finite-source control.
It does not assert that every residual passport has this form, or that a
curve without finite collisions is covered by (10).

## Review and handoff

New review targets: homology transfer with boundary-cycle multiplicities,
the common orientation in section 3, orbifold Euler for N=1, the exact
canonical cap input, and the separation of an actual topological filling
from an algebraic source. The pair/primitive conventions of the previous
actual-gluing packets remain load-bearing author inputs. Their pending
status is not promoted by this consumer.

Proposed evidence: T123_TRANSFER_CANONICAL_FILLING and
T123_ORIGINAL_TWO_CONE_EXCLUSION, AUTHOR-PROOF, review pending. The universal
T123 and JC2 nodes in the inspected r35 graph remain OPEN. The C203--213
and parallel uniform-source assignments are untouched. Novelty is unresolved.
No external reviewer, Lean run, or repository gate is claimed here.
