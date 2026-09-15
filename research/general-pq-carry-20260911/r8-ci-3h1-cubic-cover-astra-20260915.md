# R8 CI continuation: the missing d=3h+1 monic cubic free cover

**AUTHOR PROOF**, unreviewed. Characteristic zero; exact corrected normalized
R5 descending GGV construction; BOTH leading roots and EVERY coefficient-zero
stratum. This note closes the high-coordinate free-cover construction in the
congruence class d=3h+1. It does **not** prove the remaining low-coordinate
fiber unit theorem, full CI_d, B16, or JC2.

Branch: `worker/r7-finite-colength-ci-astra-20260915`.
Inputs: the R5 exact presentation, the R8 all-index cubic scalar theorem,
`r8-ci-k4-axis-pivot-astra-20260915.md`, and the R8 norm-support/norm-descent
architecture already on this branch.
Checker: `check_r8_ci_3h1_cubic_cover_astra.py`.

    TERMINAL CLAIM: J_d=(R_(2d),...,R_(3d-2)) is origin-supported for every
      d>=4 and both roots.
    ESTABLISHED: d=3h and d=3h+2 polynomial high-band covers on the inherited
      R8 branch; all-index cubic coefficient gamma(d,s) is a scalar unit when
      3s>2d; eta_d=[c^2]R_(2d) is a scalar unit for d>=4.
    NEW THEOREM: for d=3h+1 the actual rows R_(2d) and R_(3s),
      s=2h+1,...,3h-1, form a monic complete-intersection subideal whose
      quotient is finite FREE over K[q_1,...,q_(2h)].
    FIRST GAP: the remaining raw prefix rows must eliminate non-origin support
      over that retained low-coordinate base. Equivalently, prove one recursive
      norm-descent fiber coefficient is nonzero at each low-coordinate step.
    FALSIFIER: a term beating one of the asserted leaders, or a zero cubic
      scalar at one root.
    FORBIDDEN: section-to-global inference; finite-free over a polynomial base
      as finite colength; inverting a base q_i; dropping c or a root.
    CHECK: original corrected square rebuilt at d=4,7,10,13,16,19, both roots;
      closed cubic scalars and all proposed leading terms replayed. Finite
      replays are regression only; the term-order proof is all-d.

## 1. Setup

Let

    d=3h+1,       h>=1,       r=2h.

Work over either factor K of the complete leading-root algebra. Put

    R=K[q_1,...,q_(d-2),c],      wt(q_i)=i, wt(c)=d,
    B=K[q_1,...,q_r].                                      (1)

The high variables are

    q_(r+1),...,q_(d-2), c.                                (2)

There are h of them: h-1 q-variables and c. Define the h actual prefix rows

    F=R_(2d),
    G_s=R_(3s),             r+1<=s<=d-2.                   (3)

Every row in (3) lies in J_d. Indeed 3s<=3(d-2)=3d-6<3d-2.

The previously proved scalar formulas give

    [c^2]F=eta_d in K^*,                                   (4)

and, because s>r=2h implies 3s>=6h+3>6h+2=2d,

    [q_s^3]G_s=gamma_(d,s) in K^*.                         (5)

An explicit form, with w^2=3d in the root algebra convention used by the
checker, is

    gamma_(d,s)=81 s^3 (3s+(2w-3)^2)
      / {2(3s-4w^2+6w)^3(3s-2w^2+3w)}.                    (6)

The inherited all-index theorem proves every denominator and numerator in
(6) nonzero at BOTH roots in the range 3s>2d. No finite-d inference is used.

## 2. A relative three-stage monomial order

Treat B as coefficient ring. On monomials in the high variables define the
following additive comparison vectors, in descending priority:

    rho(q_i)=i,       rho(c)=d,
    delta(q_i)=delta(c)=-1,
    sigma(q_i)=-i^2,  sigma(c)=-d^2.                       (7)

After these three entries, refine by any ordinary monomial order. This is a
valid relative term order: rho is strictly positive on every high variable,
so for each fixed rho-degree there are only finitely many high monomials;
the negative secondary entries therefore cannot create an infinite descent.
Base variables q_i, i<=r, belong to coefficients and are not ordered against
high monomials.

The key point is that natural homogeneity gives a strict first-stage loss to
EVERY term containing a base variable. If a monomial M in a row of natural
weight e contains a positive-weight base factor, then the sum of the natural
weights of its high factors is strictly below e, i.e.

    rho(M)<e.                                               (8)

Thus only high-only monomials can compete with a high-only candidate of
rho=e. This retains every base-coordinate zero/nonzero stratum; it is not a
specialization q_1=...=q_r=0.

## 3. Leading term of F

The candidate c^2 has

    rho(c^2)=2d,        delta(c^2)=-2.                     (9)

Any term of F containing a base variable loses by (8). A high-only monomial
has rho=2d. There is no high-only linear term. Among high-only terms of
ordinary degree at least three, delta<=-3, so they lose to c^2 at the second
stage. Therefore

    LT(F)=eta_d c^2.                                       (10)

After division by eta_d, F is monic with leader c^2 over B.

This argument is independent of the detailed nonlinear tail of F. In
particular the possible cubic terms at weight 2d are retained; they simply
have lower secondary order.

## 4. Leading term of every G_s

Fix r+1<=s<=d-2. The candidate q_s^3 has rho=3s and delta=-3.
Terms containing a base variable again lose by (8).

There is no high-only term of ordinary degree one or two in G_s. Indeed the
largest natural weight of two high variables is 2d, whereas

    3s>2d.                                                  (11)

Hence the smallest possible ordinary degree of a high-only term is three,
and every degree >=4 term loses at the second stage.

It remains to compare high-only cubics. Write their indices, with c regarded
as index d, as a,b,c0. Natural homogeneity says

    a+b+c0=3s.                                              (12)

Their tertiary score is -(a^2+b^2+c0^2). Strict convexity gives

    a^2+b^2+c0^2 >= 3s^2,                                  (13)

with equality if and only if a=b=c0=s. Therefore q_s^3 is the UNIQUE
tertiary maximum among the cubic monomials. Combined with (5),

    LT(G_s)=gamma_(d,s) q_s^3.                              (14)

After scalar normalization each G_s is monic.

No positivity of a complex free coefficient is used. Positivity/nonvanishing
enters only in the already proved scalar unit (6).

## 5. Monic Groebner basis, freeness, and regularity

The leaders

    c^2, q_(r+1)^3, q_(r+2)^3, ..., q_(d-2)^3             (15)

are pairwise coprime. The monic product criterion over the coefficient ring
B therefore gives:

**Theorem 1 (d=3h+1 high-cover theorem).** The normalized rows (3) form a
monic Groebner basis over B, with initial ideal (15). Consequently

    U_d := R/(F,G_(r+1),...,G_(d-2))                        (16)

is a finite FREE B-module with basis

    c^eps product_(s=r+1)^(d-2) q_s^(a_s),
       eps in {0,1},  a_s in {0,1,2},                      (17)

and rank

    rank_B U_d = 2*3^(h-1).                                (18)

The rows (3) form a regular sequence.

Proof. Pairwise-coprime monic leaders make every S-pair reduce to zero by
the product criterion, valid over an arbitrary coefficient ring because no
leading coefficient needs inversion. Division gives the unique rectangular
normal forms (17), proving B-freeness. There are h rows in the h high
polynomial variables over B. Equivalently, successively adjoining their
monic relations preserves injectivity in the associated monomial filtration;
thus they are a regular sequence. QED

This is an ACTUAL-row theorem with every lower coordinate retained as an
indeterminate coefficient. It is stronger than the corresponding coordinate
section but weaker than CI_d: the base B has dimension r=2h.

## 6. Relation to the other congruence classes and norm descent

The inherited R8 branch already provides analogous finite-free high covers
for d=3h and d=3h+2, with polynomial cofactor corrections needed at their
marked boundaries. Theorem 1 supplies the previously missing d=3h+1 class
by a much simpler sparse row selection.

Thus in every congruence class one now has an explicit finite-free quotient
of an ACTUAL subideal of J_d over a lower-coordinate polynomial base. The
norm-support theorem can be applied to every remaining raw prefix row on
that finite free algebra. The recursive norm-descent theorem says that a
single homogeneous norm coefficient which is nonzero on the normalized
next-coordinate fiber gives a monic relation in that next base variable and
shrinks the base by one.

Theorem 1 does NOT prove those fiber coefficients nonzero. In particular,
finite freeness over B is not Artinianity over K; the standard control
K[x,z]/(z^2-x^2) remains applicable.

## 7. Checker and controls

`check_r8_ci_3h1_cubic_cover_astra.py` reconstructs the corrected original
square and descending solve over split good primes for d=4,7,10,13,16,19,
BOTH roots. It verifies the nonzero c^2 leader, every q_s^3 leader, and the
closed scalar (6). An independent replay of the same recurrence through
h=6 found no discrepancy. These finite checks test the implementation; the
all-d proof is Sections 2-5.

All lower coordinates remain in B in the theorem. The checker may set them
to zero to inspect the high-only leading part because (8), proved from exact
natural homogeneity, is the separate lifting argument. No base coordinate,
c, discriminant, or root factor is inverted. The d=3 exceptional family is
outside d>=4 and remains untouched. No generic Hilbert-series, perfect-power,
descent, coverage, or finite-case induction is used.

## First gap

For the finite-free cover (16), prove that the images of the remaining raw
prefix rows have no common geometric zero above a non-origin point of
Spec B, uniformly in h. Equivalently, in the recursive norm-descent
architecture prove one appropriate generic-norm coefficient is nonzero on
each normalized low-coordinate fiber. This is now the load-bearing CI_d
step. Until it is proved, CI_d, uniform origin support, b-rigidity, B16 and
JC2 remain OPEN.