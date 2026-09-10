# Joint critical factors: one cokernel and signed critical-value contacts

AUTHOR PROOF; independent review pending. This continues route A1 rather
than opening another degree squeeze. There are three exact conclusions:
the two critical presentations have the same cokernel; their finite-source
and off-root resultant contributions fit one explicit pairing matrix; and
each normalized critical branch has a strict valuation threshold detecting
whether its corresponding component value is finite or a pole.

An important correction to the earlier symmetric-interval suggestion is
recorded below. No previous file was changed. Neither these identities nor
their exact controls establish residual exclusion or JC2.

## 1. Setup and the exact common cokernel

Let P,Q in C[x,y] satisfy [P,Q]=c in C*, and assume

    A=x^a P(x,(w-kappa)/x),
    B=x^b Q(x,(w-kappa)/x)

are monic polynomials in w of degrees n<m, with a,b>=1. Work over
R=C[[x]], K=C((x)). Put f=A_w/n, g=B_w/m; these are monic.
The full logarithmic identity is

    V B_w-W A_w=c*x^(a+b),
    V=x A_x-a A, W=x B_x-b B.                            (1)

Let C_P be multiplication by B_w on R[w]/(f), and C_Q multiplication
by A_w on R[w]/(g). Then there are canonical R-module isomorphisms

    coker C_P = R[w]/(A_w,B_w) = coker C_Q.               (2)

This follows by taking the quotient by the multiplier in each presentation;
n,m are units. Both cokernels are torsion by (1).

Thus the symmetric full critical calculation is NOT a new independent
Smith constraint. Its nonunit invariant factors are exactly the same.
If A0' divides B0', C_P is zero modulo x, so all n-1 of its Smith
valuations are positive. C_Q then has exactly m-n additional zero Smith
valuations and those same n-1 positive valuations.

### Correction to the earlier symmetric sentence

The finite-source norm formula in route-audit/new-lemmas.md is valid with
P and Q exchanged. But its phrase about obtaining a second symmetric
interval must not be used to transfer the P-side lower bound of one for
EVERY Smith valuation. That bound used B_w in x E_P, which follows from
A0'|B0'. The reverse divisibility is unavailable when m>n.

On the Q-root order, A_w generally reduces to a nonzero nilpotent
multiplication operator. Equation (2) shows exactly m-n unit Smith factors,
even though all its branchwise multiplier values can have positive
valuation. The upper annihilator bound from W in x E_Q,root remains valid.
A remaining-factor lower bound must be justified separately, for example
by its actual special-fiber corank; it is not its rank automatically.

The failure is concrete on an actual plane automorphism in Section 5.
Its remaining-factor rank happens to be zero, so that control refutes
the swapped Smith-divisibility inference, not every possible separately
proved numerical remaining-factor inequality.

### The endpoint facts used below, with proofs

For clarity this packet does not depend on an uncommitted module-attack
file. Suppose A0=D^ell,B0=D^j with j>ell>=2, and let s be the number of
distinct roots of D. Hensel factorization of the monic f=A_w/n over the
complete ring R splits it into root and off-root factors according as
their special-fiber roots belong to D or not. At a root of A0 of
multiplicity m_rho, A0' has multiplicity m_rho-1. The root rank is thus
n-s and the off-root rank is s-1. The same argument gives ranks m-s
and s-1 for g. These integral direct-product splittings separate disjoint
special-fiber support only.

On the P off-root algebra, V0=-a A0 is a unit. Equation (1) therefore
makes multiplication by B_w equal to x^H times an invertible operator,
where H=a+b, proving off-root determinant order H(s-1). On its root
algebra, A0 is zero as an element: the root factor product
(w-rho)^(m_rho-1) divides A0. Hence V belongs to x times that algebra.
Also B0' is divisible by A0', so B_w belongs to x times the root algebra.
Dividing (1) by x there shows x^(H-1) annihilates its critical cokernel.
These facts give all root/off claims used later, including the branch
bounds leading to (11). On the Q root algebra the analogous assertion
W in x E_Q,root holds, but A_w in x E_Q,root generally does not.

## 2. One matrix accounts for both finite-source factors

Assume P_y(0,y),Q_y(0,y) are nonzero and put

    rP=deg_y P(0,y)-1, rQ=deg_y Q(0,y)-1.

Their monic finite-source critical factors in original y have degrees
rP,rQ. As in the audited lemma, their corresponding monic w factors
f_F,g_F are integral over R. First ignore the off/root subdivision and
write f=f_F*f_E, g=g_F*g_E, where E means the complementary critical
roots whose original y coordinate escapes. These factorizations need
not induce integral direct-product decompositions.

The original Jacobian modulo x implies P_y(0,y),Q_y(0,y) are coprime.
Consequently their finite monic factors have unit y-resultant. Changing
to w=kappa+xy multiplies that resultant by x^(rP*rQ). Therefore

    v_x Res(f_F,g_F)=rP*rQ.                               (3)

For completeness the finite-source norm formula follows directly as
well. Weierstrass/Hensel factorization of P_y at all its finite
special-fiber roots gives a monic factor h_P in R[y] of degree rP.
It divides P_y; the complementary factor is a unit at those roots.
In the finite free y-order R[y]/(h_P), the Jacobian becomes P_x Q_y=c,
so Q_y is a unit. Therefore the multiplication determinant of
x^(b-1)Q_y has order (b-1)rP, including repeated factors. The associated
factor f_F=x^rP h_P(x,(w-kappa)/x) is monic integral in w and divides f.
Its monic complement is integral by polynomial division. Over K the
y and w presentations are isomorphic; their determinant agrees even
though their R-lattices differ. Exchanging P,Q proves the second formula:

    v_x Res(f_F,g)=(b-1)rP,
    v_x Res(f,g_F)=(a-1)rQ.

Resultant multiplicativity now determines BOTH mixed contributions:

    v_x Res(f_F,g_E)=rP*(b-1-rQ),
    v_x Res(f_E,g_F)=rQ*(a-1-rP).                         (4)

All factors here are monic integral polynomials. In particular these
are nonnegative intersection multiplicities, not cancellations between
formal terms. Original polynomial descent also gives rP<=a-1 and
rQ<=b-1 directly by evaluating the integral scaled polynomials at x=0.

Now retain the common-power endpoint hypothesis used in hensel-split.md:
A0=D^ell, B0=D^j with j>ell and ell>=2. Let s be the number of distinct
roots of D, and H=a+b. Both off-root critical factors f_O,g_O have rank
s-1. Their reductions are supported at roots of D' outside D. The
finite-source factors reduce to w=kappa, which is a root of D because
A(x,kappa)=x^a P(x,0) and likewise for B.

Write f=f_F*f_O*f_R and g=g_F*g_O*g_R, where the remaining root factors
have ranks n-s-rP and m-s-rQ. The complete table of resultant valuations is

                       g_F                g_O                 g_R
    f_F                rP*rQ              0          rP*(b-1-rQ)
    f_O                  0             H*(s-1)                0
    f_R          rQ*(a-1-rP)              0                   J

Here

    J=v_x Res(f_R,g_R)
      =length_R R[w]/(f_R,g_R) >=0.                      (5)

Zero entries follow from disjoint special-fiber supports. The off/off
entry is the already proved off-root contribution; all other factors
are units on that block. Formula (4) gives the two remaining mixed entries.
The last equality in (5) follows by presenting the quotient as the cokernel
of multiplication by g_R on the finite free monic f_R order. It also
handles a rank-zero remaining factor.

Thus the exact joint decomposition is

    N=H*(s-1)+(b-1)rP+(a-1)rQ-rP*rQ+J.                  (6)

More specifically, the previous remaining contribution on the P side is

    N_RP=rQ*(a-1-rP)+J,

whereas that on the Q side is

    N_RQ=rP*(b-1-rQ)+J.                                  (7)

The two remainder calculations are coupled by ONE actual intersection
module. They cannot be varied independently, and neither is already the
finite normalization of the inverse-sheet extension.

## 3. Exact threshold on each normalized critical branch

Take a reduced normalized branch of A_w=0 over x=0. Choose its parameter
so x=t^e, e>=1, and w is integral. Then y=(w-kappa)/x is a Laurent series.
Evaluate the original polynomials on this branch. Since P_y=0,

    dP/dt=P_x*e*t^(e-1),   P_x*Q_y=c.                    (8)

In particular P cannot be constant on the branch. If P is finite, let
P0 be its constant term and put k=ord_t(P-P0)>0. If P has a pole, put
k=ord_t P<0. Characteristic zero gives the exact identity

    ord_t B_w=b*e-k.                                     (9)

Indeed differentiation has order k-1, so ord P_x=k-e,
ord Q_y=e-k, and B_w=x^(b-1)Q_y. This proves:

    P finite on this branch  iff ord_t B_w < b*e,
    P has a pole             iff ord_t B_w > b*e.

Equality to b*e is impossible. These are branchwise valuations in the
normalization, not Smith valuations of a possibly nonnormal order.

Symmetrically, on a reduced normalized Q_y-critical branch,

    ord_t A_w=a*e-k_Q,                                   (10)

with the same positive-contact/negative-pole convention for Q.
If a derivative factor is repeated, its reduced branch is used and its
multiplicity is retained in all determinant sums.

Finite ORIGINAL source branches have k=e: the Jacobian makes P_x a unit
on the finite P-critical order. Off-root branches have k=-a*e since
A is a unit there. On a remaining P-root branch, the existing divisibilities
B_w in x E_root and V in x E_root give the sharper local range

    (1-a)e <= k <= (b-1)e,    k !=0.                     (11)

This bounds possible finite-value contact and pole orders separately.
On the Q side one may use (10) and the actual branch orders, but must
not insert the false swapped Smith lower bound from Section 1.

At the original x=infinity end, parametrized x=t^(-e), the same chain
rule instead gives ord_t B_w=-b*e-k. This formula concerns the original
scaling and must be converted explicitly if a different endpoint order
or rescaled variable is introduced.

## 4. Signed critical-value contact balance

For every reduced critical branch retain its polynomial-factor multiplicity
mu and ramification e. Since the residue field is C, the norm valuation
is its t-valuation, and sum mu*e is the critical order's rank. Summing
(9) and (10) over ALL their respective critical branches gives

    N=b*(n-1)-sum_(P_y branches) mu*k_P
     =a*(m-1)-sum_(Q_y branches) mu*k_Q.                  (12)

This uses determinant multiplicativity over generic factors; it does not
require their integral orders to split or be reduced. In the signed strip,
bn=am, so the difference of the two full contact sums is a-b.

Remove the finite-source sums rP,rQ and the off-root sums
-a*(s-1),-b*(s-1). For the remaining branches this yields

    sum_R mu*k_P - sum_R mu*k_Q
       =bn-am+(a-b)s+rQ-rP
       =(a-b)s+rQ-rP  in the signed strip.               (13)

Together (5), (7), and (13) identify which genuine critical intersection
and which signed critical-value contacts remain unknown. This is more
information than two unrelated total intervals, but is not a contradiction.

## 5. Exact plane controls and a compatibility check

Let H0=x+y^2, P=H0^2+y, Q=H0+P^2. Its Jacobian is -1 and it is an
automorphism: recover H0=Q-P^2, then y=P-H0^2, then x=H0-y^2.
With a=n=4,b=m=8,kappa=0,
the P-critical Smith valuations are (6,6,9). The Q-critical valuations are

    (0,0,0,0,6,6,9).

All original critical roots at x=0 are finite: rP=3,rQ=7. Their special
fibers are disjoint. Thus N=21=rP*rQ, the whole table is its finite/finite
entry, and J=0. The special derivatives are 4y^3+1 and
2y(4y^6+5y^3+2), both squarefree. Thus both original critical special fibers are reduced, so
their normalized branches have e=k=1. The P-branch multiplier orders
are ALL 7 and the Q-branch multiplier orders are ALL 3, despite the
different Smith lists. This directly checks the necessary distinction
between (9) and order-lattice invariant factors.

A nonreduced control is P=x+y^3,Q=y+P^2, of Jacobian 1. For a=n=3,b=m=6,
the Smith lists are (5,5) and (0,0,0,5,5). The factor P_y=3y^2 has one
reduced finite branch with multiplicity two. Its contact is k=e=1 and
N=10=2*5, exactly as in (12). Again J=0. The checker differentiates these
original controls, constructs both multiplication matrices, computes
their Smith forms independently, and verifies the norm identities.

The resulting arithmetic has not forced a residual contradiction. For
example beta=5,L=1,p=8,q=12 gives a=8,b=12,n=40,m=60. With s=1 and
rP=rQ=1, assign 38 remaining P contacts +1 and 58 remaining Q contacts
consisting of 50 copies of +1 and 8 copies of -1, all with e=1. These
integers satisfy (9)--(13), give N=429 and J=412, and respect (11).
This is ONLY an arithmetic compatibility assignment, not a constructed
critical algebra, Laurent branch or polynomial Keller map. It demonstrates
that these identities alone have not yielded an integer contradiction.

`check.py` and `evidence.json` record the exact plane checks and this
separately labeled compatibility assignment. They are self-checks, not
independent review of the general proof.

## 6. First unresolved inference

The strict threshold (9) detects whether P is finite on a P-critical
branch. Finite TARGET coordinates require Q finite on that SAME branch,
plus the original-source escape condition. Formula (10) instead evaluates
Q on its own different critical branches. Neither the common cokernel
nor a shared special-fiber center identifies those branches or supplies
the missing same-branch valuation of Q.

Likewise J is an intersection of remaining critical factors; calling it a
removed-boundary invariant would require a new comparison with the actual
finite normalization of C[P,Q] in C(x,y). No such comparison is proved.
The next required input is a genuine constraint on those remaining
same-branch target values or on their coupled critical intersection, beyond
the exact accounting established here.

The valid new local threshold and joint identities survive; the automatic
swap of the P-side Smith lower bound does not. No external proof prose,
code or formalization was imported, and no historical novelty is asserted.
