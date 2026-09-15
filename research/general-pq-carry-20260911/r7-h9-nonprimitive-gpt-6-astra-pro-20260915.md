# R7-H9 nonprimitive termination: positive-defect descent

15 September 2026. GPT-6 Astra Pro. Checkpoint 3: **AUTHOR PROOF**, unreviewed,
for finite positive-defect termination, a finite bounded contact catalogue,
and exact continuation through contacts. Universal H9 collapse is NOT claimed.

## Working packet and provenance

TERMINAL CLAIM: finite exact continuation of a nonabsorbable strict first
edge to a primitive obstruction or a classified source contact, retaining
the SAME complete F,G and all original polynomial-image/endpoint marks.
ESTABLISHED INPUTS: main R3-H9 Theorem 1, complete rational source extraction,
and its three Opus reviews; the complete-pair formal category of Theorem 5.
NEW: source-forced positive-defect descent, its bounded Belyi contact catalogue,
and exact regular continuation through every finite contact root, including zero.
FIRST GAP FOR STRONGER COLLAPSE: global marked exclusion of these contact lifts;
finite termination to classified contacts is proved, not asserted as a premise.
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

    Q=delta^k*t^l*psi(delta^b*t^a), psi(0)!=0, R0=deg psi>=1,
    k>=0, l>=1, W=l+aR0, E=k+bR0,
    D=bW-aE=bl-ak>0, T=(p+1)b-a>0.                         (3)

This follows from BOTH faces: their bracket vanishes, weighted Euler gives
H^n/K^m constant, and unique factorization with gcd(m,n)=1 gives Q.
A positive-weight monomial with nonnegative delta exponent has positive
t-exponent. The physical lattice then gives precisely (3). Zero interior
coefficients, repeated factors and all scalar branches are retained.

Use the complete substitution and, only at gamma!=0, recenter:

    delta=tau^-a, t=tau^b*v, v=gamma+delta_new.             (4)

Then Q=tau^D*v^l*psi(v^a). A nonzero root gamma of multiplicity r satisfies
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

Write A(v)=v^l*psi(v^a), deg A=W. Complete source extraction gives a nonzero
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

    w_c=(LE-1)/B0,  W*w_c-E=Z/B0>0.                      (9)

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


## 6. Complete terminal contacts and a finite bounded catalogue

**Theorem 4 (classified contact exits).** At a contact (8), put L=m+n.
For b>=2 there is epsilon in {0,1} and i,j>=1, i+j=p+1, such that

    X=delta^b*t^a, H=delta^epsilon*t^i*f(X),
    K=delta^(1-epsilon)*t^j*g(X), f(0)g(0)!=0,
    bi-a*epsilon=mD, bj-a*(1-epsilon)=nD,
    u=deg f=(mE-epsilon)/b, v=deg g=(nE-1+epsilon)/b,
    nD X f'g-mD X fg'+c0 fg=C,
    c0=epsilon*j-(1-epsilon)*i, C=c0*f(0)g(0)!=0.          (11)

Here f,g are squarefree and coprime. For b=1 the ENTIRE alternative is

    X=delta*t^a, H=t^(mD)*f(X), K=t^(nD)*g(X),
    deg f=mE, deg g=nE, W=D+aE, p=LD+a-1,
    D(n f'g-m fg')=C!=0.                                 (12)

Again f,g are squarefree and coprime, but NO f(0)g(0)!=0 assumption is made.
Conversely (11) or (12), with the displayed exact degrees and arithmetic,
constructs the whole contact, not a selected set of its source rows.

Proof. For b>=2 the minimum delta orders of H,K sum to one: a sum >=2
makes the bracket divisible by delta; if both are zero every first nonzero
delta derivative has order >=b-1, with the same contradiction. The weight
lattice and lowest bracket monomial now give (11); direct differentiation
is the displayed ODE. For b=1 all monomials have the form in (12), and direct
differentiation proves its ODE. A multiple root of f or g, or a common root,
would make the source vanish. These are the R7 contact-index/divisor results
recalled at scope; the b=1 zero stratum is kept. No generic coefficient is
inverted. In all cases their elementary arithmetic gives

    gcd(b,D)=1, b|m or b|n, 1<=D<=p,
    bZ=D(LE-1), D|Z, E<=(nZ+1)/L.                       (13)

For b>=2, epsilon=1 gives b|n and j=nD/b; epsilon=0 gives b|m and i=mD/b.
For b=1, p=LD+a-1 proves the bound. Elimination of a gives (13).

**New finite classification.** Let Z_in be the entering positive defect.
Every terminal contact of Theorem 3 is, up to the scalar/coordinate freedoms
specified below and its recorded monomial twist, in the following FINITE
catalogue. Choose Z<=Z_in, D|Z, and b among the positive divisors of m or n,
with gcd(b,D)=1, E=(bZ/D+1)/L a positive integer. Put s=Z/D. For b>=2 choose
an orientation with the integral degrees u,v of (11), and let N=mnE/b.
For b=1 set N=mnE. Enumerate the transitive permutation triples in S_N,
modulo simultaneous conjugacy, with product sigma_0 sigma_1 sigma_inf=1
and these cycle lengths (c^r means r cycles of length c):

    b>=2, epsilon=1: sigma_0: (n/b), n^u; sigma_inf: m^v;
    b>=2, epsilon=0: sigma_0: (m/b), m^v; sigma_inf: n^u;
    b=1:            sigma_0: n^(mE);     sigma_inf: m^(nE);
    every case:     sigma_1: (s), 1^(N-s).                (14)

All are genus zero, since their three cycle counts sum to N+2. Moreover

    2<=s<=Z_in, N<=floor(mn*Z_in/(m+n-1)).                 (15)

A passport with s>N is empty, not a discarded coefficient stratum.
For the actual current p impose a=(p+1)b-LD>0, gcd(a,b)=1,
W=(p+1)E-Z>0 and all positive i,j/integral degree conditions in (11)-(12).
Thus p is an explicit monomial-twist parameter, NOT asserted bounded or
silently left unchanged by the continuation. All twists of each profile
are retained. The bound on the profile list is independent of p and W.

Proof of the catalogue and its converse. Normalize f(0)=g(0)=1 in (11),
using only proved nonzero constants. Its rational functions and derivatives are

    epsilon=1: S=X^(n/b)*f^n/g^m, S'/S=(n/b)/(Xfg);
    epsilon=0: S=X^(m/b)*g^m/f^n, S'/S=(m/b)/(Xfg);
    b=1:       S=f^n/g^m,        S'/S=C/(Dfg).            (16)

Each S has degree N, a finite nonzero value at infinity, and no critical
values except 0, infinity, S(infinity). Its infinity ramification order is
s: in the first two cases deg(fg)=s, in the last deg(fg)=s+1, so (16) gives
S-S(infinity) a nonzero leading term of order X^-s. Divide by S(infinity).
The zero/pole multiplicities are exactly (14); all other points over 1 are
unramified. Riemann existence gives the bijection with the stated transitive
triples, and the cycle counts prove genus zero. For this classical step use
Sijsling--Voight, *On computing Belyi maps*, arXiv:1311.2529v3, Propositions
1.2 and 1.4 and equation (1.5), pp. 5--7 (journal DOI 10.5802/pmb.5).

Conversely a triple in (14) supplies a rational map. For b>=2 put its unique
short-cycle zero at X=0 and its unique ramified point over 1 at X=infinity;
these are distinct, leaving only X scaling. Factoring its zeros/poles yields
(16)'s S. Its logarithmic derivative has the stated denominator and has no
finite zero, so its numerator is constant; the residue at X=0 fixes that
constant and gives (11). For b=1 put the ramified point over 1 at infinity;
factor to f^n/g^m and use the same no-zero argument to get (12). The remaining
coordinate freedom is affine in X. Fixing one f root at 0 and one g root at
1 uses proved coprimality, and retaining every such choice loses no stratum.
The scalar factors of H,K are carried explicitly, with their product fixed
by C; all algebraic choices are retained. This is a finite combinatorial
classification with exact algebraic reconstruction, not a claim to have run
an unbounded coefficient search. Finally N/s=mnE/(LE-1)<=mn/(L-1), proving
(15). This supplies the uniform bound missing from a bare contact ODE. QED.

## 7. Continue THROUGH contact, including the zero angular point

**Theorem 5 (complete regular contact continuation).** For a terminal contact
of an actual pair, use the exact t-normalized chart

    delta=u*tau^-a, t=tau^b, s=tau^-1.

Every old term becomes u^k*tau^(bi-ak); each new coefficient is a finite
polynomial in u, including contributions from every negative old row.
The determinant is b*tau^(b-a-1), so the complete normalized pair has

    F=tau^(mD)(h(u)+lower), G=tau^(nD)(k(u)+lower),
    D(n h'k-m hk')=bC!=0.                                (17)

Consequently h,k are squarefree and coprime at ALL finite u, including u=0.
At a root u0 of h, h'(u0) and k(u0) are PROVED units. The exact formal
coordinate xi=s^(mD)F therefore gives, by coefficientwise formal inversion,

    F=s^(-mD)*xi, G=s^(-nD)*U(xi,s), U(0,0)!=0.           (18)

At a root of k interchange the two. At every other finite point both
normalized functions are units. Thus no common positive-multiplicity
fractional-index state persists at or through these contacts. This is an
actual continuation of the same pair, not a substituted local solution.
Proof: (17) follows by the displayed determinant; a common or multiple root
contradicts its nonzero constant. Formal inversion in C[[u-u0,s]] divides
only h'(u0)!=0, proving (18) recursively at all orders. QED.

The incoming angular infinity and the ORIGINAL opposite endpoint remain
recorded in the composite map Phi of section 5. They are not identified or
erased by (18). These local normal forms do NOT assert that the original
polynomial-image marks can be satisfied, nor construct a polynomial inverse.
Together Theorems 3--5 prove the requested finite termination-to-classified-
contacts alternative, with exact continuation past its finite angular roots.
They do not prove the stronger universal H9 collapse/exclusion of all contacts.

## 8. Controls, execution and precise frontier

Checkpoints 1 and 2 were pushed as 5e6e287 and faf1415. Checkpoint 3 is
**AUTHOR PROOF**, unreviewed, for Theorems 4--5 and the bounded catalogue.
**COMPUTATIONAL EVIDENCE:** 64,880 exact checks PASS in 1.480 seconds: the
previous 58,174 checks plus 827 contact arithmetic slots, all three contact
strata, 8 complete rational/polynomial contact controls, and permutation
witnesses of degrees 3 and 6. Both H5 type-II algebraic roots and types I,
III, IV remain. The pre-existing THREE H5 families n=4m-1, 2n=5m-1,
n=3m-1 are not reduced to two. Finite checks prove no universal quantifier.

**FAILED ROUTE / explicit local COUNTEREXAMPLE to deleting Z>0:**
F=delta^2*t^6+t^-1, G=delta^3*t^9+(3/2)*delta*t^2 has J=3/2,
(W,E,p)=(3,1,0), Z=-2. Its first break (-a,b)=(-7,2) has D=-1,
not a positive-pole contact. Thus an unrestricted local theorem is false;
this is not a counterexample to the marked theorem. The R6 rational
companions retain their actual nonzero-root poles. The b=1 control
H=t^2*((delta*t^2+1)^2+1), K=t^3*((delta*t^2+1)^3+3*(delta*t^2+1)/2)
has J=-3t^6 and both minimum delta orders zero; it is correctly retained.
For n=m+1 the regular local pair F=delta^m*t^(mW)+t,
G=delta^(m+1)*t^((m+1)W)+(m+1)*delta*t^(W+1)/m has J=-(m+1)*t^(W+1)/m;
Z=2 contacts really exist locally and are not falsely excluded globally.

FIRST GAP FOR THE STRONGER COLLAPSE CLAIM: exclude globally descended lifts
of the finite contact catalogue (14), with their actual monomial twists and
original E_-, or supply a polynomial target/source descent that removes them.
The finite-termination statement itself has no conditional adapter-existence
premise left: every step is explicit and Lemma 2 produces its next choice.
No independent review or repository-wide gate has been run; main/max/PLAN/
proof-graph remain untouched. The only external theorem is the classical
covering correspondence in section 6; no literature status claim is needed.
