# R7-H9 nonprimitive termination: positive-defect descent

15 September 2026. GPT-6 Astra Pro. Checkpoint 2: **AUTHOR PROOF**, unreviewed,
for finite positive-defect continuation (Theorem 3). This proves a termination
statement, NOT universal H9 collapse or exclusion of the terminal contacts.

## Working packet and provenance

TERMINAL CLAIM: finite exact continuation of a nonabsorbable strict first
edge to a primitive obstruction or a classified source contact, retaining
the SAME complete F,G and all original polynomial-image/endpoint marks.
ESTABLISHED INPUTS: main R3-H9 Theorem 1, complete rational source extraction,
and its three Opus reviews; the complete-pair formal category of Theorem 5.
NEW AT THIS CHECKPOINT: a positive-defect next-choice lemma and a terminating
complete-pair Newton algorithm. The source extraction is recalled, not new.
FIRST GAP: explicit terminal contact profiles and their continuation are the
next checkpoint; their exclusion by the original global marks is not proved.
FALSIFIER: a source-soluble edge with Z>0 and no positive-defect next choice;
a step violating either ranking function; a discarded negative coefficient.
FORBIDDEN: local rational completion = marked pair; gcd(m,n)=1 = primitive
vertex; a formal chart change is a polynomial automorphism; finite = universal.
CHECK: check_r7_h9_nonprimitive.py, with predictions frozen before each run.

Base main=max: 62278980268ee769e6295d32f57037064457132f. Read AGENTS.md,
PLAN.md, docs/target.md, packets/preamble.md, the R3-H9 packet and route-(b)
material. The requested R6 coupled-lattice appendix is a 21-line summary on
worker/r6-h9-coupled-universal-gpt-5-6-sol-20260915, not on main. The full
argument is r6-h9-coupled-atlas-gpt-6-astra-pro-20260915.md on the r3 H9 worker.
No main R6-H9 review was present. This proof does not assume that appendix.
Also read the separate R7 contact-index and contact-divisor-cut notes; their
contact bounds are not presented as new here. Other R7 lanes cover bc,
finite colength and mixed origin rows. Rechecked main at 7d323cdd: changes
since the base concern mixed-moment duality, not H9. Only worker files change.

## 1. Complete-pair states and the physical edge

Work over C in R=C[[delta]]((t^-1)), with finite upper t-degree and no lower
bound. Initially the ACTUAL pair has upper rows A(delta)^m*t^(mW) and
A(delta)^n*t^(nW), with nonzero scalar factors allowed, ord_0 A=E>=1,
W>=1, gcd(m,n)=1, 1<m<n. Its ACTUAL source is

    J(F,G)=c(delta)*t^p + lower t rows,
    p>=0, c(0)!=0; all source coefficients are regular.       (1)

An actual H6 polynomial pair is in this class. Set L=m+n and

    Z=(p+1)E-W.                                             (2)

After a Newton edge we may slide to a lower EXPOSED common vertex without
changing coordinates. Such a vertex is not declared the upper t-row of F.
A sliding state records the complete pair, the current exposed monomials
(delta^(mE)t^(mW), delta^(nE)t^(nW)), and a positive interval of slopes
immediately above the next break on which these monomials are exposed.
The spectral source degree p and the complete support stay unchanged.

At a strict joint edge of primitive normal (-a,b), a,b>=1, the source gap
forces the two full faces to be scalar multiples of Q^m,Q^n, where

    Q=delta^k*t^l*q(delta^b*t^a), q(0)!=0, R0=deg q>=1,
    k>=0, l>=1, W=l+aR0, E=k+bR0,
    D=bW-aE=bl-ak>0, T=(p+1)b-a>0.                         (3)

This follows from BOTH faces: their bracket vanishes, weighted Euler gives
H^n/K^m constant, and unique factorization with gcd(m,n)=1 gives Q.
A positive-weight monomial with nonnegative delta exponent has positive
t-exponent. The physical lattice then gives precisely (3). Zero interior
coefficients, repeated factors and all scalar branches are retained.

Use the complete substitution and, only at gamma!=0, recenter:

    delta=tau^-a, t=tau^b*v, v=gamma+delta_new.             (4)

Then Q=tau^D*v^l*q(v^a). A nonzero root gamma of multiplicity r satisfies
1<=r<=R0. The new normalized vertex and source degree are

    (W',E',p')=(D,r,T-1).                                 (5)

Indeed det d(delta,t)/d(v,tau)=a*tau^(b-a-1), and the new leading source
coefficient at gamma is a*c(0)*gamma^p!=0. Thus p' is updated, not frozen.

## 2. Two ranking functions -- checkpoint 1 extended

Put Z0=(p+1)k-l and Z'=Tr-D. Direct substitution gives

    Z-Z0=T R0,
    Z-Z'=((b-1)D+Tk)/b + T(R0-r).                          (6)

**Lemma 1.** A slide to Z0>0 strictly decreases Z. A lift to Z'>0 strictly
decreases (Z,W) lexicographically. Equality Z'=Z holds exactly for
b=1,k=0,r=R0; then D=l<W. This uses neither primitivity nor squarefreeness.
Proof: all terms on the right of (6) are nonnegative; their simultaneous
vanishing gives exactly the stated equality stratum. All entries are integers.

There is an independent check on well-foundedness: since r<=R0<=E/b,
every root lift strictly decreases (E,p) lexicographically. Equality E'=E
requires b=1,k=0,r=R0=E, and then p'=p-a<p. A slide has k<E. The condition
T>0 ensures p'>=0. This second ranking does not require Z>0.

Neither q, gcd(W,E), nor cont(Q) is asserted to decrease. At an R6-type
fractional edge, q|gcd(W,E) implies q|Z; therefore q<=Z at positive-defect
states. This is a bound by the current defect, NOT q divides the initial
Z at every later step. The ranking, rather than denominator monotonicity,
prevents persistence.

## 3. The missing choice is forced by the full source

Write A(v)=v^l*q(v^a), deg A=W. Complete source extraction gives a nonzero
polynomial V, divisible by rad A, and a nonzero constant C such that

    D V' - T(A'/A)V = C v^p.                              (7)

This is main R3-H9 Theorem 1 applied to the COMPLETE pulled-back F,G,
whose upper tau-rows are A^m*tau^(mD), A^n*tau^(nD). In brief, subtract
complete commuting powers of F^(1/g), g=gcd(mD,div(A^m)), down to degree
T-mD. Upper integer degree strictly decreases. The source coefficient phi
then satisfies the inhomogeneous angular equation. A pole at a root of A^m
of multiplicity e has order at most e-1, since the principal factor for an
order h>=e is mD(e-h)-Te<0. There are no poles elsewhere. Hence V=A^m*phi
is polynomial and divisible by rad A; division of the equation by m gives
(7), absorbing a nonzero scalar into C. All constant and negative commuting
powers remain in the recorded finite subtraction. V is NOT a new marked G.

**Lemma 2 (positive-defect next choice).** Assume Z>0. At a strict edge,
either the lower vertex has Z0>0, or there is a NONZERO root of A of
multiplicity r with Tr-D>0. In fact Z0=0 is impossible.

Proof. The first alternative needs no argument. Suppose Z0<=0 and use
(7). At every nonzero root of A of multiplicity r, V has a simple zero,
and D-Tr!=0: a higher zero or the resonant equality would make the source
vanish there. Every extra nonzero root of V is also simple. Let v0=ord_0 V.
Then v0>=1 and either v0<=p with Dv0=Tl, or v0=p+1 with D(p+1)-Tl!=0.
Larger order cannot supply the source. The residue at zero of

    D V'/V - T A'/A

is consequently zero or D(p+1)-Tl=-aZ0>=0. If Z0=0, neither allowed order
can supply the source, proving its impossibility.

Let N=deg V. Necessarily N>=p+1. If N=p+1, the sum of all finite residues
is DN-TW=-aZ<0. If N>p+1, the leading coefficient of (7) must cancel,
so DN=TW and the sum is zero. If every nonzero root had Tr<D, however,
every residue there would be strictly positive, including extra V roots;
there is at least one nonzero A root. Together with the nonnegative residue
at zero this contradicts either possible total. Thus some Tr>D. This uses
real integer multiplicities, not an ordering of the complex root positions.
It retains all roots and zero-coefficient strata. QED.

## 4. Finite continuation theorem

**Theorem 3 (positive-defect contact termination).** For every complete pair
(1) with Z>0 there is a finite sequence of exact joint Newton slides and
nonzero-root lifts (4) ending at a positive-pole source-contact face

    wt H=mD, wt K=nD, D>0,
    (m+n)D=(p+1)b-a, J(H,K)=C*t^p, C!=0.                  (8)

Every positive-defect common continuation constructed by the rule below is
finite. At any earlier primitive strict edge in the scope of the R6 cut,
that cut may instead be used as an obstruction; it is not needed here.

Proof. Put B0=LW-p-1. At the initial spectral vertex the highest possible
Jacobian row LW-1 cancels, so B0>=1. At a later sliding vertex, positivity
of the existing gap and E>=1 also imply B0>0. The contact slope is

    w_c=(LE-1)/B0, W*w_c-E=Z/B0>0.                       (9)

Thus it is positive and has positive pole and source degrees. Decrease the
slope from its current exposing interval towards w_c. If neither face
breaks at or above w_c, both faces at w_c are proportional monomials;
their bracket is zero, although only their bracket could supply the leading
nonzero source. This is impossible. Hence a joint first break occurs at
w>=w_c. Only finitely many t indices can occur in this range: a positive
pole face has positive t-exponents, and the complete pair has a finite
upper bound. Formal negative tails cause no hidden accumulation of breaks.

At w=w_c, (8) holds. At w>w_c, D,T>0 and (m+n)D>T; both faces therefore
have the common-power form (3). If Z0>0, slide below this edge to the lower
common vertex (l,k), retaining the same entire pair and decreasing Z.
The new contact slope is below this edge because the gap there is still
strict; higher t vertices cannot reappear while the slope decreases.
If Z0<=0, Lemma 2 supplies a nonzero root with Z'>0. Apply (4), retaining
the entire pair, obtaining (5) with the original hypotheses again. Lemma 1
strictly decreases (Z,W). All states have positive integer Z and W, so an
infinite sequence is impossible. Every nonterminal state has a next step;
therefore a terminal contact is reached. No unproved generic minor, endpoint
assumption, or finite-degree extrapolation enters the argument. QED.

**Entry of the assigned fractional edge.** For the R6 first edge with b>a,
D,T>0 and strict gap, (7) forces ord_0 V=p+1: if v0<=p the needed equality
v0=Tl/D contradicts Tl/D>=T/b=p+1-a/b>p. A nonzero A root then implies
N>=p+2. At infinity DN=TW, so

    aZ=TW-(p+1)D >= D>0.                                (10)

Thus the assigned nonabsorbable fractional-index case is inside Theorem 3,
without assuming the unreviewed R6 primitive proof. Its fraction need not
be absorbed locally; it cannot persist along an infinite positive-defect
common continuation. The theorem is a finite contact reduction, not contact
exclusion and not an equality of literal and adapted polynomial degrees.

## 5. Exactness, marks and scope

A term delta^k*t^i, k>=0, i<=S, pulls back to tau^(bi-ak)*v^i. For each
fixed tau-degree only finitely many old (i,k) contribute; the coefficient
is a Laurent polynomial in v, regular at every selected gamma!=0. The
exponent map is injective. Recentring and repeating therefore preserve the
formal category with ALL negative rows, not just a finite jet.

Record the composite map Phi from the current chart to the original H6
chart. At every stage the two series are exactly F_original o Phi and
G_original o Phi. Transport the original allowed polynomial-image span by
this same injective Phi, including every rectangle/face condition and both
leading-root branches. Keep E_-=(ell,A_-,div A_-,allowed bottom of G,negative
marks) as ORIGINAL data. Its coefficient conditions are transported through
Phi; they are never reassigned to V or inferred from the new leading face.
Separate local solutions are never glued or substituted for this one pair.
These are exact ramified/formal adapters, NOT asserted polynomial coordinate
changes in the original plane. Consequently this proves finite marked-pair
continuation, not polynomial descent of a formal inverse or full H9 collapse.

## Controls, checkpoints and next gap

Checkpoint 1 was pushed as 5e6e287: Lemma 1 and 56,767 checks. Checkpoint 2
adds Lemma 2 and Theorem 3. COMPUTATIONAL EVIDENCE: 58,174 exact checks PASS
in 1.007 seconds. There are 24 soluble and 59 insoluble independently solved
source-image systems, both H5 quadratic branches and types I/III/IV, and
1,360 checks of the independent (E,p) ranking. These are regression evidence;
all universal quantifiers are in the proofs above. No rational Groebner bases.
R6 rational companions with their actual nonzero-root poles remain controls,
not counterexamples to a theorem on regular complete pairs. No global gate
or independent review has been run. No main/max/PLAN/graph status changes.

FIRST GAP: express every terminal (8), including b=1 and zero strata, in
exact contact normal forms, and continue through its nonzero roots. Excluding
the resulting local normal forms using the original global marks is a separate
obligation; Theorem 3 does not claim that exclusion or universal collapse.
